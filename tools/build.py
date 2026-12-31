#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build del sito Studio Legale Pernorio.

Legge le pagine originali da src/, applica le correzioni SEO e tecniche,
genera le pagine nuove e scrive il sito pronto per Netlify in dist/.

Uso:  python3 tools/build.py
"""
import html
import hashlib
from bs4 import BeautifulSoup
import json
import os
import re
import shutil
import sys
from datetime import date
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(__file__))
import contenuti as C  # noqa: E402
import guide_nuove as G  # noqa: E402
import colloquio as CO  # noqa: E402
import agenti as AG  # noqa: E402
import fonti as FO  # noqa: E402
import ricerche as RI
import rifiniture as RF  # noqa: E402
import cerca as CE  # noqa: E402
import territorio as TE  # noqa: E402
import pignoramento as PI  # noqa: E402
import courmayeur as CM  # noqa: E402
import milano as MI  # noqa: E402

# Courmayeur: tre guide in più e il riquadro "Il suo caso" per ciascuna
G.GUIDE.extend(g for g in CM.GUIDE if g["slug"] not in {x["slug"] for x in G.GUIDE})
RI.CTA.update(CM.CTA)
FO.ATTI.update(CM.ATTI)
FO.FONTI.update(CM.FONTI)

# Guide di dicembre 2026 (dalle statistiche): fonti, riquadro "Il suo caso" e collegamenti dalle guide più lette
import guide_dicembre as GD  # noqa: E402
import interessi as IL  # noqa: E402
FO.ATTI.setdefault("urn:nir:stato:decreto.legislativo:2019-01-12;14", "D.Lgs. 12 gennaio 2019, n. 14 (Codice della crisi)")
FO.ATTI.setdefault("urn:nir:stato:regio.decreto:1930-10-19;1398:1", "Codice penale (R.D. 19 ottobre 1930, n. 1398)")
FO.ATTI.setdefault("urn:nir:stato:legge:1969-10-07;742", "Legge 7 ottobre 1969, n. 742")
FO.ATTI.setdefault("urn:nir:stato:decreto.legge:2014-09-12;132", "Decreto-legge 12 settembre 2014, n. 132")
for _g in GD.GUIDE:
    if _g["slug"] not in {x["slug"] for x in G.GUIDE}:
        G.GUIDE.append(_g)
    FO.FONTI[_g["slug"]] = _g["fonti"]
    RI.CTA[_g["slug"]] = _g["cta"]
GD_SLUG = {g["slug"] for g in GD.GUIDE + CM.GUIDE}
_TIT = {g["slug"]: g["titolo"] for g in G.GUIDE}
_TIT.update({"guida-sfratto-per-morosita": "Inquilino che non paga: tempi e passaggi dello sfratto",
             "guida-usucapione-quando-si-diventa-proprietari": "Usucapione di casa o terreno: quando si diventa proprietari",
             "guida-amministrazione-di-sostegno": "Amministrazione di sostegno: chi la può chiedere e come"})
for _g in G.GUIDE:
    _nuove = GD.APPROFONDIMENTI.get(_g["slug"])
    if _nuove and "class='approfondisci'" not in _g["corpo"]:
        _g["corpo"] += "<p class='approfondisci'><strong>Approfondimenti:</strong> " + " · ".join(
            f"<a href='/{x}'>{_TIT[x]}</a>" for x in _nuove) + "</p>"
TE.applica_comuni(C)  # distanze verificate e comuni entro 22 km

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
STATIC = os.path.join(ROOT, "static")
DIST = os.path.join(ROOT, "dist")
FUNZIONI = os.path.join(ROOT, "functions")  # Netlify Functions generate (server MCP)
BASE = "https://studiolegalepernorio.com"
OGGI = date.today().isoformat()
WA = "https://wa.me/393333368757?text=Buongiorno%20Avvocato%2C%20vorrei%20fissare%20un%20appuntamento."

INSTAGRAM = "https://www.instagram.com/studio_legale_pernorio/"
ORARI_TXT = "Lun – Ven 9:00 – 19:00, su appuntamento"
ICO_IG = '<svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1"/></svg>'

FONT_PRELOAD = (
    '<link rel="preload" href="/fonts/inter-56724408-latin.woff2" as="font" type="font/woff2" crossorigin>'
    '<link rel="preload" href="/fonts/cormorant-garamond-2fed1d1b-latin.woff2" as="font" type="font/woff2" crossorigin>'
)

# Parole chiave per le pagine materia: slug -> forma usata in title e H1
MATERIE_KW = {
    "separazione-divorzio": "separazione e divorzio",
    "affidamento-minori": "affidamento dei figli",
    "unioni-civili": "unioni civili e convivenze",
    "successioni": "successioni ed eredità",
    "amministrazione-di-sostegno": "amministrazione di sostegno",
    "locazioni-comodato": "affitti e comodato",
    "sfratti": "sfratti",
    "usucapione-diritti-reali": "usucapione e diritti reali",
    "condominio": "condominio",
    "saldo-e-stralcio": "saldo e stralcio",
    "recupero-crediti": "recupero crediti",
    "crisi-impresa": "sovraindebitamento",
    "contratti": "contratti",
    "sinistri-responsabilita": "incidenti e risarcimenti",
    "codice-della-strada": "ricorsi contro le multe",
    "lavoro": "diritto del lavoro",
    "negoziazione-assistita": "negoziazione assistita",
    "mediazione-civile": "mediazione civile",
}

# Strumenti collegati a guide e materie
STRUMENTI_LINK = {
    "guida-successioni-autoliquidazione-imposta": 3,
    "guida-eredita-con-debiti": 3,
    "guida-testamento-olografo": 0,
    "attivita-successioni": 0,
    "guida-multa-autovelox-2026": 1,
    "attivita-codice-della-strada": 1,
    "guida-separazione-divorzio-unica-domanda": 2,
    "attivita-separazione-divorzio": 2,
    "guida-affidamento-figli-condiviso-esclusivo": 2,
}


def esc(s):
    return html.escape(s, quote=True)


def clean_url(name):
    """'studio.html' -> https://studiolegalepernorio.com/studio ; index -> /"""
    name = name[:-5] if name.endswith(".html") else name
    return BASE + "/" if name in ("", "index") else f"{BASE}/{name}"


def trim(s, n=158):
    if len(s) <= n:
        return s
    return s[: s.rfind(" ", 0, n - 1)].rstrip(",;:") + "…"


# ---------------------------------------------------------------------------
# Template e frammenti estratti dalle pagine esistenti
# ---------------------------------------------------------------------------

TPL = open(os.path.join(SRC, "guida-sfratto-per-morosita.html"), encoding="utf-8").read()
_PRATICA = open(os.path.join(SRC, "attivita-separazione-divorzio.html"), encoding="utf-8").read()

ICO_TEL = re.search(r'<svg class="ico"[^>]*><path d="M5 4h4[^"]*"/></svg>', TPL).group(0)
ICO_ARR = '<svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ICO_WA = '<svg class="ico" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M4 5h16v11H9l-5 4z"/></svg>'
ICO_TEL16 = ICO_TEL.replace('width="15" height="15"', 'width="16" height="16"')
CTA_SECTION = re.search(r'<section style="padding-top:0"><div class="wrap"><div class="cta-card rv">.*?</div></div></section>', _PRATICA, re.S).group(0)


def btn(cls, href, label, ico, ext=False):
    tgt = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn {cls} " href="{href}"{tgt}>{label}<span class="bi">{ico}</span></a>'


BTN_CALL = btn("btn-primary", "tel:+390381386276", "Chiama", ICO_TEL16)
BTN_WA = btn("btn-ghost", WA, "WhatsApp", ICO_WA, True)


def breadcrumb_ld(items):
    el = []
    for i, (name, url) in enumerate(items, 1):
        d = {"@type": "ListItem", "position": i, "name": name}
        if url:
            d["item"] = url
        el.append(d)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": el}


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"


def faq_html(faq):
    det = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
    return f'<div class="card panel faq rv"><h2>Domande frequenti</h2>{det}<p class="note-s">Indicazioni generali, aggiornate a {C.AGGIORNATO}. Ogni caso va valutato sui documenti.</p></div>'


def faq_ld(faq):
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq
        ],
    }


def pagina(slug, title, description, crumbs, label, h1, lead, body, aside, extra_ld=(), extra_after="", script=""):
    """Costruisce una pagina nuova con lo stesso layout delle guide."""
    url = clean_url(slug)
    s = TPL
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(title)}</title>", s, flags=re.S)
    description = trim(description)
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(description)}">', s)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', s)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(title)}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(description)}">', s)
    s = s.replace("aria-current='page' ", "")
    crumb_nav = "".join(f"<a href='{u.replace(BASE, '') or '/'}'>{esc(n)}</a>" for n, u in crumbs[:-1])
    crumb_nav += f'<span class="cur">{esc(crumbs[-1][0])}</span>'
    main = (
        "<main>" + ld(breadcrumb_ld(crumbs))
        + f'<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Percorso">{crumb_nav}</nav>'
        + f'<span class="label">{esc(label)}</span><h1>{esc(h1)}</h1><p class=lead>{esc(lead)}</p>'
        + f'<div class=actions>{BTN_CALL}{BTN_WA}</div></div></section>\n'
        + '<section style="padding-top:0"><div class="wrap area-layout">\n'
        + f"<div>{body}</div>\n"
        + f'<aside style="display:grid;gap:14px;margin-top:14px">{aside}</aside>\n'
        + "</div></section>\n" + extra_after + CTA_SECTION
        + "".join(ld(x) for x in extra_ld) + script + "</main>"
    )
    s = re.sub(r"<main>.*</main>", lambda m: main, s, flags=re.S)
    return s


def wa_link(testo):
    """Indirizzo WhatsApp con il messaggio già scritto."""
    return "https://wa.me/393333368757?text=" + quote(testo, safe="")


def wa_pagina(s, testo):
    """Sostituisce in tutta la pagina il messaggio WhatsApp generico con quello della pagina."""
    return s.replace(WA, wa_link(testo))


# Collegamenti guide <-> materie, calcolati in main() dalle pagine (riquadro "Competenza" di ogni guida)
GUIDA_MATERIA = {}   # guida -> pagina della materia
MATERIA_GUIDE = {}   # pagina della materia -> [(guida, titolo)]


def calcola_materie(pagine):
    for slug, h in pagine.items():
        if not slug.startswith("guida-"):
            continue
        m = (re.search(r"href='/?(attivita-[a-z-]+)'><span class=\"label\">Competenza", h)
             or re.search(r'href="/?(attivita-[a-z-]+)(?:\.html)?"[^>]*>\s*<span class="?label"?>Competenza', h))
        if not m:
            continue
        titolo = re.sub(r"<[^>]+>", "", html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", h, re.S).group(1))).strip()
        GUIDA_MATERIA[slug] = m.group(1)
        for mat in (m.group(1), TE.SECONDA_MATERIA.get(slug)):
            if mat:
                MATERIA_GUIDE.setdefault(mat, []).append((slug, titolo))


def aside_std(materia=None, extra=""):
    out = ""
    if materia:
        out += f"<a class='card panel rv gcard' href='/{materia[0]}'><span class=\"label\">Competenza</span><b>{esc(materia[1])}</b><span class=\"note-s\">Cosa fa lo Studio →</span></a>"
    out += extra
    out += f'<div class="card panel rv"><span class="label">Ne vuole parlare?</span><div class="actions" style="margin-top:14px">{BTN_CALL}{BTN_WA}</div></div>'
    out += zone_card()
    return out


def zone_card():
    chips = "".join(f"<a class='chip' href='/{c['slug']}'>{esc(c['nome'])}</a>" for c in C.COMUNI)
    chips += f"<a class='chip' href='/{C.LOMELLINA['slug']}'>Tutta la Lomellina</a>"
    chips += f"<a class='chip' href='/{CM.SLUG}'>Courmayeur, su appuntamento</a>"
    chips += f"<a class='chip' href='/{MI.SLUG}'>Milano, su appuntamento</a>"
    return f'<div class="card panel rv"><span class="label">Dove riceviamo clienti</span><div class="chips" style="margin-top:14px">{chips}</div></div>'


def strumenti_card(only=None):
    lst = C.STRUMENTI if only is None else [C.STRUMENTI[only]]
    out = ""
    for t in lst:
        out += f"<a class='card panel rv gcard' href='/{t['slug']}'><span class=\"label\">Strumento gratuito</span><b>{esc(t['titolo_breve'])}</b><span class=\"note-s\">{esc(t['intro'])} →</span></a>"
    return out


# ---------------------------------------------------------------------------
# Pagine nuove
# ---------------------------------------------------------------------------

def pagine_comuni():
    out = {}
    for c in C.COMUNI:
        nome = c["nome"]
        title = f"Avvocato per {nome} · Studio Legale Pernorio, Vigevano"
        desc = f"Avvocato civilista per chi vive a {nome}: separazioni, eredità, sfratti, debiti. Studio a Vigevano, a {c['km']}. Tribunale competente e costi."
        temi = "".join(
            f"<li><a href='/{s}'><strong>{esc(n)}</strong></a>: {esc(d)}.</li>" for s, n, d in c["temi"]
        )
        body = (
            '<article class="card panel article rv">'
            f"<p>{c['intro']}</p>"
            f"<h2>Come raggiungere lo Studio da {esc(nome)}</h2>"
            f"<p>{c['percorso']} La distanza è di {c['km']}, {c['min']} in auto. Si riceve dal lunedì al venerdì, su appuntamento: conviene telefonare allo <a href=\"tel:+390381386276\">0381 386276</a> o scrivere su <a href=\"{WA}\" target=\"_blank\" rel=\"noopener\">WhatsApp</a>.</p>"
            f"<h2>Il tribunale competente per {esc(nome)}</h2>"
            f"<p>{c['tribunale']}</p>"
            f"<h2>Le questioni che seguiamo per chi vive a {esc(nome)}</h2>"
            f"<ul>{temi}</ul>"
            "<p>L'elenco completo è nella pagina delle <a href='/attivita'>competenze</a>: diciotto materie del diritto civile, dalla famiglia ai contratti.</p>"
            "<h2>Modalità dell'incarico</h2>"
            "<ol><li><strong>Primo contatto</strong> telefonico, tramite WhatsApp o con il modulo, con una breve indicazione della questione.</li>"
            "<li><strong>Primo colloquio</strong> in Studio, con esame della documentazione: l'avvocato illustra le possibili soluzioni, i tempi e i rischi.</li>"
            "<li><strong>Preventivo scritto</strong>, consegnato prima del conferimento dell'incarico: <a href='/costi-avvocato'>come si determina il compenso</a>.</li></ol>"
            f'<p class="note-s">Studio Legale Pernorio, Avv. Daniela Pernorio, Via Egidio Sacchetti 14, 27029 Vigevano (PV). Aggiornato a {C.AGGIORNATO}.</p>'
            "</article>" + faq_html(c["faq"])
        )
        indicazioni = ("https://www.google.com/maps/dir/?api=1&origin=" + quote(nome + ", Italia")
                       + "&destination=" + quote("Via Egidio Sacchetti 14, 27029 Vigevano PV"))
        body = body.replace("</article>", f'<p><a class="btn btn-ghost" href="{esc(indicazioni)}" target="_blank" rel="noopener">Indicazioni da {esc(nome)} allo Studio<span class="bi">{ICO_ARR}</span></a></p></article>', 1)
        crumbs = [("Home", BASE + "/"), ("Dove operiamo", clean_url(C.LOMELLINA["slug"])), (nome, None)]
        page_ld = {
            "@context": "https://schema.org",
            "@type": "WebPage",
            "@id": clean_url(c["slug"]) + "#pagina",
            "url": clean_url(c["slug"]),
            "name": title,
            "about": {"@id": BASE + "/#studio"},
            "isPartOf": {"@id": BASE + "/#sito"},
            "inLanguage": "it-IT",
            "spatialCoverage": {"@type": "City", "name": nome},
        }
        out[c["slug"]] = pagina(
            c["slug"], title, desc, crumbs, f"Dove operiamo · {nome}", f"Avvocato per chi vive a {nome}",
            f"Lo Studio Legale Pernorio è a Vigevano, {c['km']} da {nome}. Famiglia, eredità, casa, debiti, lavoro: assistenza civile con un unico avvocato dal primo colloquio alla conclusione.",
            body, aside_std(extra=strumenti_card(2 if "separazione" in c["temi"][0][0] else 0)),
            extra_ld=[faq_ld(c["faq"]), page_ld],
        )
    return out


def pagina_courmayeur():
    temi = "".join(f"<li><a href='/{s}'><strong>{esc(n)}</strong></a>: {esc(d)}.</li>" for s, n, d in CM.TEMI)
    guide = "".join(f"<li><a href='/{g['slug']}'>{esc(g['titolo'])}</a></li>" for g in CM.GUIDE)
    body = (
        '<article class="card panel article rv">' + CM.CORPO.replace("__TEMI__", temi)
        + f"<h2>Guide utili per chi vive o ha casa in montagna</h2><ul>{guide}</ul>"
        + f'<p><a class="btn btn-ghost" href="{esc(CM.INDICAZIONI)}" target="_blank" rel="noopener">Courmayeur sulla mappa<span class="bi">{ICO_ARR}</span></a></p>'
        + f'<p class="note-s">Studio Legale Pernorio, Avv. Daniela Pernorio. Sede: Via Egidio Sacchetti 14, 27029 Vigevano (PV). A Courmayeur, in Via Roma, si riceve previo appuntamento telefonico. Aggiornato a {C.AGGIORNATO}.</p>'
        + "</article>" + faq_html(CM.FAQ)
    )
    sede = ('<div class="card panel rv"><span class="label">A Courmayeur</span>'
            "<p style=\"margin-top:10px\"><b>In centro, in Via Roma</b>, previo appuntamento telefonico, in giorni da concordare. "
            "Sede dello Studio: <a href='/contatti'>Vigevano</a>, Via Egidio Sacchetti 14. Colloqui anche su Microsoft Teams.</p></div>")
    crumbs = [("Home", BASE + "/"), ("Contatti", clean_url("contatti")), (CM.NOME, None)]
    page_ld = {
        "@context": "https://schema.org", "@type": "WebPage", "@id": clean_url(CM.SLUG) + "#pagina", "url": clean_url(CM.SLUG),
        "name": CM.TITLE, "about": {"@id": BASE + "/#sede-courmayeur"}, "mainEntity": {"@id": BASE + "/#sede-courmayeur"}, "isPartOf": {"@id": BASE + "/#sito"}, "inLanguage": "it-IT",
        "spatialCoverage": {"@type": "City", "name": CM.NOME, "sameAs": CM.WIKI},
    }
    return pagina(CM.SLUG, CM.TITLE, CM.DESCRIPTION, crumbs, CM.LABEL, CM.H1, CM.LEAD, body,
                  sede + aside_std(extra=card_online()), extra_ld=[faq_ld(CM.FAQ), page_ld, sede_courmayeur_ld(True)])


def pagina_milano():
    temi = "".join(f"<li><a href='/{s}'><strong>{esc(n)}</strong></a>: {esc(d)}.</li>" for s, n, d in MI.TEMI)
    body = ('<article class="card panel article rv">' + MI.CORPO.replace("__TEMI__", temi)
            + f'<p class="note-s">Studio Legale Pernorio, Avv. Daniela Pernorio: Sede: Via Egidio Sacchetti 14, 27029 Vigevano (PV). A Milano si riceve, ove necessario, previo appuntamento telefonico. Aggiornato a {C.AGGIORNATO}.</p>'
            + "</article>" + faq_html(MI.FAQ))
    sede = ('<div class="card panel rv"><span class="label">A Milano</span>'
            "<p style=\"margin-top:10px\"><b>Ove necessario, previo appuntamento telefonico</b>, in giorni da concordare. "
            "Sede dello Studio: <a href='/contatti'>Vigevano</a>, Via Egidio Sacchetti 14. Colloqui anche su Microsoft Teams.</p></div>")
    crumbs = [("Home", BASE + "/"), ("Contatti", clean_url("contatti")), (MI.NOME, None)]
    page_ld = {
        "@context": "https://schema.org", "@type": "WebPage", "@id": clean_url(MI.SLUG) + "#pagina", "url": clean_url(MI.SLUG),
        "name": MI.TITLE, "about": {"@id": BASE + "/#sede-milano"}, "mainEntity": {"@id": BASE + "/#sede-milano"}, "isPartOf": {"@id": BASE + "/#sito"}, "inLanguage": "it-IT",
        "spatialCoverage": {"@type": "City", "name": MI.NOME, "sameAs": MI.WIKI},
    }
    return pagina(MI.SLUG, MI.TITLE, MI.DESCRIPTION, crumbs, MI.LABEL, MI.H1, MI.LEAD, body,
                  sede + aside_std(extra=card_online()), extra_ld=[faq_ld(MI.FAQ), page_ld, sede_milano_ld(True)])


def sede_milano_ld(completo=False):
    """Milano: si riceve su appuntamento, senza indirizzo pubblicato."""
    d = {
        "@type": "LegalService", "@id": BASE + "/#sede-milano",
        "name": "Studio Legale Pernorio · Milano", "url": clean_url(MI.SLUG),
        "telephone": "+39 0381 386276", "priceRange": "€€", "image": BASE + "/img/og.jpg",
        "address": {"@type": "PostalAddress", "addressLocality": "Milano", "addressRegion": "MI", "addressCountry": "IT"},
        "areaServed": [{"@type": "City", "name": "Milano", "sameAs": MI.WIKI},
                       {"@type": "AdministrativeArea", "name": "Città metropolitana di Milano", "sameAs": "https://it.wikipedia.org/wiki/Citt%C3%A0_metropolitana_di_Milano"}],
        "parentOrganization": {"@id": BASE + "/#studio"}, "employee": {"@id": BASE + "/#avvocato"},
        "email": "daniela.pernorio@gmail.com", "knowsLanguage": "it",
        "hasOfferCatalog": catalogo(MI.TEMI, "Milano"),
        "mainEntityOfPage": clean_url(MI.SLUG),
        "description": "Ove necessario, l'Avv. Daniela Pernorio riceve a Milano, previo appuntamento telefonico.",
    }
    if completo:
        d["@context"] = "https://schema.org"
    return d


def catalogo(temi, citta):
    """Servizi offerti in un luogo di ricevimento, collegati alle pagine delle materie."""
    return {"@type": "OfferCatalog", "name": f"Assistenza legale a {citta}",
            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"{n} a {citta}", "url": clean_url(s)}}
                                for s, n, _ in temi]}


def sede_courmayeur_ld(completo=False):
    """Dati strutturati del luogo di ricevimento a Courmayeur: centro del paese, senza via."""
    d = {
        "@type": "LegalService", "@id": BASE + "/#sede-courmayeur",
        "name": "Studio Legale Pernorio · Courmayeur", "url": clean_url(CM.SLUG),
        "telephone": "+39 0381 386276", "priceRange": "€€",
        "image": BASE + "/img/og.jpg",
        "address": {"@type": "PostalAddress", "streetAddress": CM.VIA, "addressLocality": "Courmayeur", "postalCode": CM.CAP, "addressRegion": "AO", "addressCountry": "IT"},
        "geo": {"@type": "GeoCoordinates", "latitude": CM.CENTRO[0], "longitude": CM.CENTRO[1]},
        "hasMap": "https://www.google.com/maps/search/?api=1&query=Via+Roma%2C+11013+Courmayeur+AO",
        "areaServed": {"@type": "City", "name": "Courmayeur", "sameAs": CM.WIKI,
                       "containedInPlace": {"@type": "AdministrativeArea", "name": "Valle d'Aosta", "sameAs": "https://it.wikipedia.org/wiki/Valle_d%27Aosta"}},
        "parentOrganization": {"@id": BASE + "/#studio"},
        "employee": {"@id": BASE + "/#avvocato"},
        "email": "daniela.pernorio@gmail.com",
        "knowsLanguage": "it",
        "description": "L'Avv. Daniela Pernorio riceve a Courmayeur, in centro, in Via Roma, previo appuntamento telefonico.",
        "hasOfferCatalog": catalogo(CM.TEMI, "Courmayeur"),
        "mainEntityOfPage": clean_url(CM.SLUG),
    }
    if completo:
        d["@context"] = "https://schema.org"
    return d


def pagina_lomellina():
    L = C.LOMELLINA
    cards = "".join(
        f"<a class='card panel rv gcard' href='/{c['slug']}'><span class=\"label\">{esc(c['km'])} · {esc(c['min'])}</span><b>{esc(c['nome'])}</b><span class=\"note-s\">Tribunale, percorso, materie →</span></a>"
        for c in C.COMUNI
    )
    body = (
        '<article class="card panel article rv">'
        "<p>Lo Studio Legale Pernorio ha sede a Vigevano, in Via Egidio Sacchetti 14. Assiste clienti di tutta la Lomellina, da Mortara a Mede, da Garlasco a Robbio, e dell'Abbiatense, nelle questioni di diritto civile: famiglia, eredità, casa, debiti, contratti e lavoro.</p>"
        "<h2>Un solo tribunale per la Lomellina: Pavia</h2>"
        "<p>Dal 2013 il Tribunale di Vigevano è stato soppresso e il suo territorio accorpato al <strong>Tribunale di Pavia</strong>. Per chi vive a Vigevano, Mortara, Gambolò, Garlasco, Cassolnovo, Cilavegna, Robbio, Mede e negli altri comuni lomellini, le cause civili si svolgono quindi a Pavia. Lo Studio vi segue abitualmente le udienze, così il cliente si sposta solo quando la sua presenza è richiesta dal giudice.</p>"
        "<h2>Comuni in cui assistiamo clienti</h2>"
        "<p>Vigevano, Mortara, Gambolò, Garlasco, Cassolnovo, Cilavegna, Gravellona Lomellina, Parona, Robbio, Tromello, Dorno, Sannazzaro de' Burgondi, Mede, Sartirana Lomellina, e nell'Abbiatense Abbiategrasso, Ozzero, Morimondo e Cassinetta di Lugagnano.</p>"
        "<h2>Le materie</h2>"
        "<ul><li><a href='/diritto-di-famiglia'>Famiglia</a>: <a href='/attivita-separazione-divorzio'>separazione e divorzio</a>, <a href='/attivita-affidamento-minori'>affidamento dei figli</a>, <a href='/attivita-unioni-civili'>unioni civili e convivenze</a>.</li>"
        "<li>Eredità e persone fragili: <a href='/attivita-successioni'>successioni</a>, <a href='/attivita-amministrazione-di-sostegno'>amministrazione di sostegno</a>.</li>"
        "<li>Casa: <a href='/attivita-locazioni-comodato'>affitti e comodato</a>, <a href='/attivita-sfratti'>sfratti</a>, <a href='/attivita-usucapione-diritti-reali'>usucapione e diritti reali</a>, <a href='/attivita-condominio'>condominio</a>.</li>"
        "<li>Debiti e crediti: <a href='/attivita-saldo-e-stralcio'>saldo e stralcio</a>, <a href='/attivita-recupero-crediti'>recupero crediti</a>, <a href='/attivita-crisi-impresa'>sovraindebitamento</a>.</li>"
        "<li>Contratti, danni e lavoro: <a href='/attivita-contratti'>contratti</a>, <a href='/attivita-sinistri-responsabilita'>incidenti e risarcimenti</a>, <a href='/attivita-codice-della-strada'>multe</a>, <a href='/attivita-lavoro'>lavoro</a>.</li></ul>"
        "</article>"
        f'<div style="display:grid;gap:14px;margin-top:14px">{cards}</div>'
    )
    crumbs = [("Home", BASE + "/"), ("Dove operiamo", None)]
    return pagina(L["slug"], L["title"], L["description"], crumbs, "Dove operiamo", L["h1"], L["lead"], body, aside_std(extra=strumenti_card()))


def pagina_info(P, materia_aside=None):
    body = '<article class="card panel article rv">' + P["body"] + f'<p class="note-s">A cura dello Studio Legale Pernorio, Avv. Daniela Pernorio, Vigevano. Aggiornato a {C.AGGIORNATO}. Informazioni generali: non sostituiscono un parere sul caso concreto.</p></article>' + faq_html(P["faq"])
    crumbs = [("Home", BASE + "/"), (P["label"], None)]
    art = {
        "@context": "https://schema.org", "@type": "Article", "headline": P["h1"], "description": P["description"],
        "author": {"@id": BASE + "/#avvocato"}, "publisher": {"@id": BASE + "/#studio"},
        "datePublished": OGGI, "dateModified": OGGI, "inLanguage": "it-IT",
        "mainEntityOfPage": clean_url(P["slug"]), "image": BASE + "/img/og.jpg",
    }
    return pagina(P["slug"], P["title"], P["description"], crumbs, P["label"], P["h1"], P["lead"], body,
                  aside_std(materia_aside, extra=strumenti_card()), extra_ld=[faq_ld(P["faq"]), art])


# --- Strumenti ---------------------------------------------------------------

JS_EREDITA = r"""
<script>
(function(){
function g(a,b){while(b){var t=b;b=a%b;a=t}return a}
function F(n,d){var k=g(n,d)||1;return{n:n/k,d:d/k}}
function mul(a,b){return F(a.n*b.n,a.d*b.d)}function sub(a,b){return F(a.n*b.d-b.n*a.d,a.d*b.d)}
function div(a,k){return F(a.n,a.d*k)}function ge(a,b){return a.n*b.d>=b.n*a.d}
function quote(c,f,p,s){var r=[],rest,pt,gt;
 if(f>0){ if(c){ if(f===1){r.push(['Coniuge',F(1,2),1]);r.push(['Figlio',F(1,2),1]);} else {r.push(['Coniuge',F(1,3),1]);r.push(['Ciascun figlio',div(F(2,3),f),f]);} }
   else r.push([f===1?'Figlio':'Ciascun figlio',F(1,f),f]); return r;}
 if(c){ if(p+s===0){r.push(['Coniuge',F(1,1),1]);return r;}
   r.push(['Coniuge',F(2,3),1]); rest=F(1,3);
   if(s===0) r.push([p===1?'Genitore':'Ciascun genitore',div(rest,p),p]);
   else if(p===0) r.push([s===1?'Fratello o sorella':'Ciascun fratello o sorella',div(rest,s),s]);
   else { pt=mul(div(rest,p+s),F(p,1)); gt=ge(pt,F(1,4))?pt:F(1,4);
     r.push([p===1?'Genitore':'Ciascun genitore',div(gt,p),p]); r.push([s===1?'Fratello o sorella':'Ciascun fratello o sorella',div(sub(rest,gt),s),s]); }
   return r;}
 if(p+s===0) return r;
 if(s===0){r.push([p===1?'Genitore':'Ciascun genitore',F(1,p),p]);return r;}
 if(p===0){r.push([s===1?'Fratello o sorella':'Ciascun fratello o sorella',F(1,s),s]);return r;}
 pt=F(p,p+s); gt=ge(pt,F(1,2))?pt:F(1,2);
 r.push([p===1?'Genitore':'Ciascun genitore',div(gt,p),p]); r.push([s===1?'Fratello o sorella':'Ciascun fratello o sorella',div(sub(F(1,1),gt),s),s]); return r;}
window.__quote=quote;
var f=document.getElementById('qe');if(!f)return;
function eur(x){return x.toLocaleString('it-IT',{style:'currency',currency:'EUR',maximumFractionDigits:0,useGrouping:'always'})}
function run(){var c=f.coniuge.checked,fi=+f.figli.value||0,p=+f.genitori.value||0,s=+f.fratelli.value||0,v=parseFloat((f.valore.value||'').replace(/\./g,'').replace(',','.'))||0;
 var r=quote(c,fi,p,s),o=document.getElementById('qe-out');
 if(!r.length){o.innerHTML='<p>Senza coniuge, figli, genitori o fratelli l\'eredità va agli altri parenti fino al sesto grado e, in mancanza, allo Stato (artt. 572 e 586 c.c.). È un caso da valutare con un avvocato.</p>';return}
 var h='<table class="qt"><thead><tr><th>Erede</th><th>Quota</th><th>%</th>'+(v?'<th>Valore</th>':'')+'</tr></thead><tbody>';
 r.forEach(function(x){var q=x[1],pc=q.n/q.d;h+='<tr><td>'+x[0]+(x[2]>1?' ('+x[2]+')':'')+'</td><td>'+q.n+'/'+q.d+'</td><td>'+(pc*100).toLocaleString('it-IT',{maximumFractionDigits:2})+'%</td>'+(v?'<td>'+eur(v*pc)+'</td>':'')+'</tr>'});
 o.innerHTML=h+'</tbody></table>'}
f.addEventListener('input',run);f.addEventListener('change',run);run();
})();
</script>"""

JS_MULTA = r"""
<script>
(function(){
var f=document.getElementById('sm');if(!f)return;
function add(d,n){var x=new Date(d.getTime());x.setDate(x.getDate()+n);return x}
function fmt(d){return d.toLocaleDateString('it-IT',{weekday:'long',day:'numeric',month:'long',year:'numeric'})}
function run(){var o=document.getElementById('sm-out'),v=f.data.value;if(!v){o.innerHTML='';return}
 var p=v.split('-'),d=new Date(+p[0],+p[1]-1,+p[2]),oggi=new Date();oggi.setHours(0,0,0,0);
 var rows=[['Pagamento con lo sconto del 30%',5,'Solo se il verbale lo prevede (non per le violazioni con confisca o sospensione della patente). Pagare significa rinunciare al ricorso.'],
 ['Ricorso al Giudice di Pace',30,'Si deposita presso il Giudice di Pace del luogo della violazione. Serve il contributo unificato.'],
 ['Pagamento in misura ridotta (minimo edittale)',60,'Dopo questa data l\'importo può salire fino alla metà del massimo previsto.'],
 ['Ricorso al Prefetto',60,'Gratuito. Se respinto, la sanzione può essere raddoppiata: valutare bene la scelta.']];
 var h='<table class="qt"><thead><tr><th>Cosa</th><th>Entro</th><th></th></tr></thead><tbody>';
 rows.forEach(function(r){var s=add(d,r[1]),late=s<oggi;h+='<tr'+(late&&r[1]!==30?' class="late"':'')+'><td><b>'+r[0]+'</b><br><small>'+r[2]+'</small></td><td>'+fmt(s)+'</td><td>'+(late?(r[1]===30?'Da verificare':'Scaduto'):Math.round((s-oggi)/864e5)+' giorni')+'</td></tr>'});
 o.innerHTML=h+'</tbody></table>'}
f.addEventListener('input',run);run();
})();
</script>"""

JS_CHECK = r"""
<script>
(function(){
var K='slp-checklist-sep',st={};try{st=JSON.parse(localStorage.getItem(K)||'{}')}catch(e){}
var boxes=document.querySelectorAll('#ck input[type=checkbox]'),cnt=document.getElementById('ck-n');
function upd(){var n=0;boxes.forEach(function(b){if(b.checked)n++});if(cnt)cnt.textContent=n+' su '+boxes.length}
boxes.forEach(function(b){b.checked=!!st[b.id];b.addEventListener('change',function(){st[b.id]=b.checked;try{localStorage.setItem(K,JSON.stringify(st))}catch(e){}upd()})});upd();
var p=document.getElementById('ck-print');if(p)p.addEventListener('click',function(){window.print()});
var r=document.getElementById('ck-reset');if(r)r.addEventListener('click',function(){st={};try{localStorage.removeItem(K)}catch(e){}boxes.forEach(function(b){b.checked=false});upd()});
})();
</script>"""


JS_IMPOSTA = """
<script>
(function(){
""" + AG.CALC_IMPOSTA_JS + r"""
var f=document.getElementById('is');if(!f)return;
function num(v){return parseFloat(String(v||'').replace(/\./g,'').replace(',','.'))||0}
function eur(x){return x.toLocaleString('it-IT',{style:'currency',currency:'EUR',maximumFractionDigits:0,useGrouping:'always'})}
function run(){var r=impostaSuccessione({quota:num(f.quota.value),rapporto:f.rapporto.value,disabile:f.disabile.checked,immobili:num(f.immobili.value),primaCasa:f.primaCasa.checked});
 var h='<table class="qt"><tbody><tr><td>Franchigia</td><td>'+eur(r.franchigia_euro)+'</td></tr><tr><td>Base imponibile</td><td>'+eur(r.base_imponibile_euro)+'</td></tr><tr><td>Aliquota</td><td>'+r.aliquota_percento+'%</td></tr><tr><td><b>Imposta di successione</b></td><td><b>'+eur(r.imposta_successione_euro)+'</b></td></tr>';
 if(r.imposte_ipotecaria_catastale){h+='<tr><td>Imposta ipotecaria (per l\'intera eredità)</td><td>'+eur(r.imposte_ipotecaria_catastale.ipotecaria_euro)+'</td></tr><tr><td>Imposta catastale (per l\'intera eredità)</td><td>'+eur(r.imposte_ipotecaria_catastale.catastale_euro)+'</td></tr>'}
 document.getElementById('is-out').innerHTML=h+'</tbody></table>'}
f.addEventListener('input',run);f.addEventListener('change',run);run();
})();
</script>"""


def pagine_strumenti():
    out = {}
    T = C.STRUMENTI
    crumbs_base = [("Home", BASE + "/"), ("Strumenti", clean_url("strumenti"))]

    # 1. Quote eredita
    t = T[0]
    body = (
        '<div class="card panel rv tool"><form id="qe" onsubmit="return false">'
        '<label class="tchk"><input type="checkbox" name="coniuge" checked> Il coniuge (o unito civilmente) è in vita</label>'
        '<div class="tgrid"><label>Figli<input type="number" name="figli" min="0" max="20" value="2" inputmode="numeric"></label>'
        '<label>Genitori in vita<select name="genitori"><option>0</option><option>1</option><option>2</option></select></label>'
        '<label>Fratelli e sorelle<input type="number" name="fratelli" min="0" max="20" value="0" inputmode="numeric"></label>'
        '<label>Valore dell\'eredità in € (facoltativo)<input type="text" name="valore" inputmode="decimal" placeholder="es. 200.000"></label></div>'
        '</form><div id="qe-out" aria-live="polite"></div></div>'
        '<article class="card panel article rv">'
        "<h2>Come funziona la successione senza testamento</h2>"
        "<p>Quando una persona muore senza testamento, la legge stabilisce chi eredita e in che misura (successione legittima, artt. 565 e seguenti del codice civile):</p>"
        "<ul><li><strong>Coniuge e un figlio</strong>: metà ciascuno.</li>"
        "<li><strong>Coniuge e due o più figli</strong>: un terzo al coniuge, due terzi divisi in parti uguali tra i figli.</li>"
        "<li><strong>Solo figli</strong>: tutto ai figli, in parti uguali.</li>"
        "<li><strong>Coniuge senza figli, con genitori e/o fratelli</strong>: due terzi al coniuge; il terzo restante a genitori e fratelli, con ai genitori almeno un quarto dell'intera eredità.</li>"
        "<li><strong>Solo genitori e fratelli</strong>: in parti uguali, ma ai genitori spetta almeno la metà.</li>"
        "<li><strong>Solo il coniuge</strong>: tutta l'eredità.</li></ul>"
        "<h2>Limiti del calcolo</h2>"
        "<p>Lo strumento non considera: figli premorti con discendenti (rappresentazione), fratelli unilaterali (ricevono metà della quota dei germani), ascendenti oltre i genitori, donazioni fatte in vita da imputare alla quota, debiti ereditari, separazione con addebito. Se c'è un <strong>testamento</strong> valgono altre regole: ai figli, al coniuge e in certi casi ai genitori spetta comunque una <strong>quota di legittima</strong> che il testamento non può ledere.</p>"
        "<p>Per una verifica sul caso concreto, o per la <a href='/guida-successioni-autoliquidazione-imposta'>dichiarazione di successione e l'imposta</a>, lo Studio è a disposizione.</p>"
        f'<p class="note-s">Strumento a scopo informativo, aggiornato a {C.AGGIORNATO}. Non sostituisce un parere legale.</p></article>'
    )
    out[t["slug"]] = pagina(t["slug"], t["title"], t["description"], crumbs_base + [(t["titolo_breve"], None)],
                            "Strumento gratuito · Successioni", "Calcolo delle quote di eredità senza testamento", t["lead"],
                            body, aside_std(t["materia"]), extra_ld=[tool_ld(t)], script=JS_EREDITA)

    # 2. Scadenze multa
    t = T[1]
    body = (
        '<div class="card panel rv tool"><form id="sm" onsubmit="return false">'
        '<label>Data di notifica o di contestazione del verbale<input type="date" name="data" required></label>'
        '</form><div id="sm-out" aria-live="polite"></div></div>'
        '<article class="card panel article rv">'
        "<h2>Le scadenze da ricordare</h2>"
        "<ul><li><strong>5 giorni</strong>: pagamento scontato del 30% sulla sanzione minima, quando previsto.</li>"
        "<li><strong>30 giorni</strong>: ricorso al Giudice di Pace del luogo in cui è stata commessa la violazione.</li>"
        "<li><strong>60 giorni</strong>: pagamento in misura ridotta oppure ricorso al Prefetto.</li></ul>"
        "<p>I termini decorrono dalla contestazione immediata o dalla notifica del verbale. Per la notifica a mezzo posta conta il giorno del ritiro o, in caso di compiuta giacenza, la data in cui la notifica si considera perfezionata. Se l'ultimo giorno è festivo, per il ricorso al Giudice di Pace la scadenza slitta al primo giorno non festivo. Lo strumento somma soltanto i giorni: se un termine cade di sabato, in un festivo o comprende il mese di agosto, la data va verificata prima di considerarlo scaduto.</p>"
        "<h2>Prefetto o Giudice di Pace?</h2>"
        "<p>Il ricorso al Prefetto è gratuito, ma se viene respinto la sanzione può arrivare al doppio del minimo. Quello al Giudice di Pace richiede il contributo unificato e consente una vera difesa in udienza. Le due strade sono alternative. Per gli autovelox, si veda la <a href='/guida-multa-autovelox-2026'>guida sulle multe da autovelox</a>.</p>"
        f'<p class="note-s">Strumento a scopo informativo, aggiornato a {C.AGGIORNATO}. Verificare sempre le indicazioni riportate sul verbale.</p></article>'
    )
    out[t["slug"]] = pagina(t["slug"], t["title"], t["description"], crumbs_base + [(t["titolo_breve"], None)],
                            "Strumento gratuito · Codice della strada", "Multa: entro quando pagare o fare ricorso", t["lead"],
                            body, aside_std(t["materia"]), extra_ld=[tool_ld(t)], script=JS_MULTA)

    # 3. Checklist separazione
    t = T[2]
    groups = ""
    k = 0
    for titolo, voci in C.CHECKLIST:
        items = ""
        for v in voci:
            k += 1
            items += f'<li><label><input type="checkbox" id="ck{k}"> <span>{esc(v)}</span></label></li>'
        groups += f"<h2>{esc(titolo)}</h2><ul class=\"cklist\">{items}</ul>"
    body = (
        f'<div class="card panel rv tool" id="ck"><p><b>Documenti raccolti: <span id="ck-n"></span></b></p>{groups}'
        '<div class="actions" style="margin-top:18px"><button class="btn btn-primary" type="button" id="ck-print">Stampa o salva PDF</button>'
        '<button class="btn btn-ghost" type="button" id="ck-reset">Azzera</button></div></div>'
        '<article class="card panel article rv"><h2>Perché preparare i documenti prima</h2>'
        "<p>Arrivare al primo colloquio con i documenti giusti permette all'avvocato di dare subito indicazioni concrete su mantenimento, casa familiare e tempi, e di stimare i costi con precisione. Non serve avere tutto: si parte da quello che c'è.</p>"
        "<p>Per capire le differenze tra separazione consensuale, giudiziale e con negoziazione assistita, e la possibilità di chiedere insieme separazione e divorzio, legga la <a href='/guida-separazione-divorzio-unica-domanda'>guida pratica</a>.</p>"
        f'<p class="note-s">Lo stato delle caselle resta salvato solo su questo dispositivo. Aggiornato a {C.AGGIORNATO}.</p></article>'
    )
    out[t["slug"]] = pagina(t["slug"], t["title"], t["description"], crumbs_base + [(t["titolo_breve"], None)],
                            "Strumento gratuito · Famiglia", "Checklist dei documenti per la separazione", t["lead"],
                            body, aside_std(t["materia"]), extra_ld=[tool_ld(t)], script=JS_CHECK)

    # 4. Imposta di successione
    t = T[3]
    body = (
        '<div class="card panel rv tool"><form id="is" onsubmit="return false">'
        '<div class="tgrid"><label>Valore della quota ricevuta (€)<input type="text" name="quota" inputmode="decimal" value="1.200.000"></label>'
        '<label>Chi riceve<select name="rapporto"><option value="coniuge">Coniuge, unito civilmente, figlio, genitore o altro parente in linea retta</option>'
        '<option value="fratello">Fratello o sorella</option><option value="parente">Altro parente fino al 4° grado o affine</option><option value="altri">Altra persona</option></select></label>'
        '<label>Valore catastale degli immobili dell\'eredità (€, facoltativo)<input type="text" name="immobili" inputmode="decimal" placeholder="es. 150.000"></label></div>'
        '<label class="tchk"><input type="checkbox" name="disabile"> L\'erede ha una disabilità grave (legge 104/1992)</label>'
        '<label class="tchk"><input type="checkbox" name="primaCasa"> Si chiede l\'agevolazione prima casa</label>'
        '</form><div id="is-out" aria-live="polite"></div></div>'
        '<article class="card panel article rv">'
        "<h2>Franchigie e aliquote</h2>"
        "<p>L'imposta si calcola <strong>per ciascun erede</strong>, sul valore della quota ricevuta che supera la franchigia (art. 93 del D.Lgs. 123/2025 dal 1° gennaio 2027, prima art. 7 del D.Lgs. 346/1990, con gli stessi importi):</p>"
        "<ul><li><strong>Coniuge, unito civilmente e parenti in linea retta</strong> (figli, genitori, nipoti in linea retta): 4% oltre 1.000.000 € a testa.</li>"
        "<li><strong>Fratelli e sorelle</strong>: 6% oltre 100.000 € a testa.</li>"
        "<li><strong>Altri parenti fino al quarto grado e affini</strong>: 6% senza franchigia.</li>"
        "<li><strong>Tutti gli altri</strong>: 8% senza franchigia.</li>"
        "<li><strong>Erede con disabilità grave</strong>: franchigia di 1.500.000 €.</li></ul>"
        "<h2>Le imposte sugli immobili</h2>"
        "<p>Se nell'eredità ci sono immobili si pagano anche l'<strong>imposta ipotecaria</strong> (2%) e quella <strong>catastale</strong> (1%) sul valore catastale, con un minimo di 200 € ciascuna, una sola volta per immobile. Con l'agevolazione <strong>prima casa</strong>, se almeno un erede ne ha i requisiti, sono fisse: 200 € ciascuna. Per questo, anche quando l'imposta di successione è zero, con una casa nell'eredità qualcosa si paga quasi sempre.</p>"
        "<h2>Cosa il calcolo non considera</h2>"
        "<p>Debiti e spese deducibili, donazioni fatte in vita (che si sommano alla quota ai fini della franchigia), beni esenti come i titoli di Stato, imposta di bollo, tributi speciali e tassa ipotecaria. Dal 2025 l'imposta si autoliquida: lo spiega la <a href='/guida-successioni-autoliquidazione-imposta'>guida sulla dichiarazione di successione</a>. Per sapere chi eredita, c'è il <a href='/strumento-calcolo-quote-eredita'>calcolo delle quote</a>.</p>"
        f'<p class="note-s">Strumento a scopo informativo, aggiornato a {C.AGGIORNATO}. Fonte: <a href="https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-08-01;123" target="_blank" rel="noopener">D.Lgs. 123/2025 su Normattiva</a>.</p></article>'
    )
    out[t["slug"]] = pagina(t["slug"], t["title"], t["description"], crumbs_base + [(t["titolo_breve"], None)],
                            "Strumento gratuito · Successioni", "Calcolo dell'imposta di successione", t["lead"],
                            body, aside_std(t["materia"]), extra_ld=[tool_ld(t)], script=JS_IMPOSTA)

    # Indice strumenti
    cards = strumenti_card()
    body = ('<article class="card panel article rv"><p>Strumenti gratuiti preparati dallo Studio per orientarsi prima di parlare con un avvocato. Funzionano direttamente nel browser: i dati inseriti non vengono inviati né salvati dallo Studio.</p></article>'
            f'<div style="display:grid;gap:14px;margin-top:14px">{cards}'
            "<a class='card panel rv gcard' href='/guida-pignoramento-stipendio-pensione#calcolo'><span class=\"label\">Strumento gratuito</span><b>Quanto possono pignorare</b><span class=\"note-s\">Limiti di legge su stipendio, pensione e conto corrente →</span></a></div>")
    out["strumenti"] = pagina("strumenti", "Strumenti legali gratuiti · Studio Legale Pernorio, Vigevano",
                              "Calcolo delle quote di eredità e dell'imposta di successione, scadenze di una multa, checklist per la separazione. Strumenti gratuiti dello Studio Legale Pernorio.",
                              [("Home", BASE + "/"), ("Strumenti", None)], "Strumenti gratuiti", "Strumenti legali gratuiti",
                              "Calcoli e checklist per orientarsi su eredità, imposte di successione, multe e separazione.", body, aside_std())
    return out


def tool_ld(t):
    return {
        "@context": "https://schema.org", "@type": "WebApplication", "name": t["titolo_breve"],
        "url": clean_url(t["slug"]), "description": t["description"], "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "Web", "inLanguage": "it-IT", "isAccessibleForFree": True,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
        "provider": {"@id": BASE + "/#studio"},
    }


def pagine_guide():
    out = {}
    for i, g in enumerate(G.GUIDE):
        url = clean_url(g["slug"])
        corpo = g["corpo"].replace("__CALCOLO__", PI.HTML).replace("__INT_PRESTITO__", IL.PRESTITO).replace("__LETTERA__", IL.LETTERA).replace("__INT_DEPOSITO__", IL.DEPOSITO) + f'<p class="note-s">A cura dello Studio Legale Pernorio, Avv. Daniela Pernorio, Vigevano. Aggiornato a {'dicembre 2026' if g['slug'] in GD_SLUG else C.AGGIORNATO}. Informazioni generali: non sostituiscono un parere sul caso concreto.</p>'
        body = '<article class="card panel article rv">' + corpo + "</article>" + faq_html(g["faq"])
        altre = [x for x in G.GUIDE if x["slug"] != g["slug"] and x["cat"] == g["cat"]]
        chips = "".join(f"<a class='chip' href='/{x['slug']}'>{esc(x['titolo'])}</a>" for x in altre[:5])
        extra = ""
        tool = {"guida-costo-separazione-consensuale": 2, "guida-casa-familiare-separazione": 2, "guida-divorzio-tempi": 2,
                "guida-eredita-con-debiti": 0, "guida-testamento-olografo": 0}.get(g["slug"])
        if tool is not None:
            extra += strumenti_card(tool)
        if chips:
            extra += f'<div class="card panel rv"><span class="label">Altre guide</span><div class="chips" style="margin-top:14px">{chips}</div></div>'
        art = {
            "@context": "https://schema.org", "@type": "Article", "headline": g["titolo"], "description": g["sommario"],
            "inLanguage": "it-IT", "datePublished": OGGI, "dateModified": OGGI, "mainEntityOfPage": url,
            "image": BASE + "/img/og.jpg", "author": {"@id": BASE + "/#avvocato"}, "publisher": {"@id": BASE + "/#studio"},
            "articleSection": g["cat"],
        }
        crumbs = [("Home", BASE + "/"), ("Guide", clean_url("guide")), (g["cat"], None)]
        title = g["titolo"] + " · Avv. Daniela Pernorio, Vigevano"
        if len(title) > 70:
            title = g["titolo"] + " · Studio Pernorio"
        out[g["slug"]] = pagina(g["slug"], title, g["sommario"], crumbs, f"Guida · {g['cat']} · {g['min']} min di lettura",
                                g["titolo"], g["sommario"], body, aside_std(g["materia"], extra=extra), extra_ld=[faq_ld(g["faq"]), art],
                                script=PI.JS if "__CALCOLO__" in g["corpo"] else IL.JS if "__INT_" in g["corpo"] else "")
    return out


def pagina_colloquio():
    body = CO.COME + CO.form_html(esc)
    aside = CO.TEST_AV + f'<div class="card panel rv"><span class="label">Preferisce parlarne subito?</span><div class="actions" style="margin-top:14px">{BTN_CALL}{BTN_WA}</div></div>' + zone_card()
    svc = {
        "@context": "https://schema.org", "@type": "Service", "name": "Colloquio legale online",
        "serviceType": "Consulenza legale a distanza in videochiamata", "provider": {"@id": BASE + "/#studio"},
        "areaServed": {"@type": "Country", "name": "Italia"}, "url": clean_url(CO.SLUG),
        "availableChannel": {"@type": "ServiceChannel", "serviceUrl": clean_url(CO.SLUG), "name": "Videochiamata, WhatsApp video, telefono"},
    }
    faq = [
        ("Serve installare un programma per la videochiamata?", "No. Il link personale si apre nel browser, da computer o telefono. In alternativa si può usare WhatsApp video o il telefono."),
        ("Come invio i documenti?", "Con il modulo di richiesta, fino a 8 MB in totale, e successivamente via email o PEC. L'avvocato li studia prima del colloquio."),
        ("Il colloquio online costa come quello in Studio?", "Sì, le condizioni sono le stesse e vengono comunicate al momento della conferma. Prima di iniziare qualsiasi attività si riceve un preventivo scritto."),
        ("Posso farmi assistere a distanza per tutta la pratica?", "In molti casi sì: documenti, firme, aggiornamenti e incontri si possono gestire online. Alcuni passaggi, come certe udienze, richiedono la presenza personale."),
    ]
    return pagina(CO.SLUG, CO.TITLE, CO.DESCRIPTION, [("Home", BASE + "/"), ("Contatti", clean_url("contatti")), ("Colloquio online", None)],
                  CO.LABEL, CO.H1, CO.LEAD, body + faq_html(faq), aside, extra_ld=[svc, faq_ld(faq)], script=CO.JS)


def card_online():
    return ("<a class='card panel rv gcard' href='/colloquio-online'><span class=\"label\">Novità · Da casa</span>"
            "<b>Colloquio online con l'avvocato</b><span class=\"note-s\">Videochiamata, documenti inviati prima, riepilogo scritto →</span></a>")


def fix_indice_guide(s):
    cards = "".join(
        f"<a class='card glink' href='/{g['slug']}'><span class=\"label\">{esc(g['cat'])}</span><b>{esc(g['titolo'])}</b><span>{esc(g['sommario'])}</span></a>"
        for g in G.GUIDE
    )
    s = s.replace('<div class="glist rv">', '<div class="glist rv">' + cards, 1)
    s = s.replace("Informazioni generali, aggiornate a ottobre 2026.", f"Informazioni generali, aggiornate a {C.AGGIORNATO}.")
    return s


def fix_studio(s):
    s = re.sub(r"(ha sede a Vigevano in Via Egidio Sacchetti 14[^<]*?</p>)",
               lambda m: m.group(1)[:-4] + f" Previo appuntamento telefonico, l'Avv. Pernorio riceve inoltre a <a href='/{CM.SLUG}'>Courmayeur</a>, in Via Roma, e, ove necessario, a <a href='/{MI.SLUG}'>Milano</a>. Lo Studio è disponibile per <a href='/domiciliazioni'>domiciliazioni</a> e per colloqui in videoconferenza su Microsoft Teams.</p>", s, count=1)
    s = s.replace("L'Avv. Daniela Pernorio è avvocato civilista, iscritta all'Ordine degli Avvocati di Pavia.",
                  "L'Avv. Daniela Pernorio è avvocato civilista, iscritta all'Ordine degli Avvocati di Pavia dal gennaio 2014.", 1)
    return s


def fix_orari_social(s):
    s = s.replace("Lun – Ven, su appuntamento", ORARI_TXT)
    s = s.replace("Via Egidio Sacchetti 14, Vigevano · Su appuntamento", "Via Egidio Sacchetti 14, Vigevano · Lun – Ven 9 – 19, su appuntamento")
    s = s.replace("Lo Studio riceve su appuntamento, dal lunedì al venerdì.", "Lo Studio riceve su appuntamento, dal lunedì al venerdì dalle 9:00 alle 19:00.")
    s = s.replace("Primo colloquio in Studio, dal lunedì al venerdì.", "Primo colloquio in Studio, dal lunedì al venerdì dalle 9 alle 19.")
    s = s.replace("<p style=\"margin-top:22px\">Avv. Daniela Pernorio<br>Ordine degli Avvocati di Pavia</p>",
                  "<p style=\"margin-top:22px\">Avv. Daniela Pernorio<br>Ordine degli Avvocati di Pavia dal 2014</p>")
    ig = f'<li><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram · @studio_legale_pernorio</a></li>'
    if INSTAGRAM not in s:
        s = s.replace('<li style="overflow-wrap:anywhere"><a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a></li></ul>',
                      '<li style="overflow-wrap:anywhere"><a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a></li>' + ig + "</ul>", 1)
    return s


# ---------------------------------------------------------------------------
# Correzioni applicate a tutte le pagine
# ---------------------------------------------------------------------------

def fix_urls(s):
    s = re.sub(r"https://www\.studiolegalepernorio\.com/([\w-]*)\.html", lambda m: clean_url(m.group(1)), s)
    s = s.replace("https://www.studiolegalepernorio.com", BASE)
    return s


DATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "date_pagine.json")
DATE = json.load(open(DATE_FILE, encoding="utf-8")) if os.path.exists(DATE_FILE) else {}


MESI = ["", "gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]


def nucleo(s):
    """Il testo proprio della pagina: paragrafi, elenchi, titoli, tabelle e domande frequenti.
    Fuori moduli, pulsanti, riquadri, collegamenti di servizio e colonna laterale."""
    soup = BeautifulSoup(s, "lxml")
    main = soup.find("main")
    if not main:
        return ""
    for t in main.select("script, style, form, aside, nav, .scrivi, .caso, .cta-card, .materia-l, .approfondisci, .azioni, .actions, "
                         ".chips, .note-s, .fonti, .dove, .hero-dove, .orari, .gcard, .label"):
        t.decompose()
    for h in main.find_all("h2"):
        if h.get_text().strip().startswith(("Guide correlate", "Guide dello Studio", "Fonti", "Altre guide")):
            h.parent.decompose()
    t = re.sub(r"(?i)aggiornat[oaei] a (?:" + "|".join(MESI[1:]) + r") 20\d\d", " ", main.get_text(" "))
    return re.sub(r"\W+", " ", t).strip().lower()


def date_vere(s, slug):
    """Una sola data per pagina, uguale nel testo, nei dati strutturati, nella sitemap e nel Markdown.
    Cambia solo quando cambia il testo proprio della pagina, non per pulsanti, moduli o collegamenti."""
    h = hashlib.sha256(nucleo(s).encode("utf-8")).hexdigest()[:16]
    d = DATE.setdefault(slug, {"pub": OGGI})
    if d.get("hash") != h:
        d["hash"], d["mod"] = h, OGGI
    a, m, _ = d["mod"].split("-")
    s = re.sub(r"([Aa]ggiornat[oaei] a )(?:" + "|".join(MESI[1:]) + r") 20\d\d", lambda x: f"{x.group(1)}{MESI[int(m)]} {a}", s)
    s = re.sub(r'("datePublished": *")[^"]*"', lambda x: x.group(1) + d["pub"] + '"', s)
    return re.sub(r'("dateModified": *")[^"]*"', lambda x: x.group(1) + d["mod"] + '"', s)


def link_testo(s, slug):
    """Collegamenti dentro frasi già esistenti (tools/territorio.py, LINK_TESTO): il testo non cambia."""
    for frase, dest in TE.LINK_TESTO.get(slug, []):
        fatto = False
        for m in re.finditer(re.escape(frase), s[s.find("<main"):]):
            i = s.find("<main") + m.start()
            prima = s[:i]
            if prima.rfind("<a ") > prima.rfind("</a>") or prima.rfind("<") > prima.rfind(">"):
                continue
            tag = re.findall(r"<(/?)(h1|h2|h3|p|li|td|script|summary|details|label)\b", prima)
            if not tag or tag[-1][0] or tag[-1][1] not in ("p", "li", "td") or prima.rfind("<details") > prima.rfind("</details>"):
                continue
            if prima.rfind("<p class=lead") > prima.rfind("</p>"):
                continue
            s = prima + f"<a href='/{dest}'>{frase}</a>" + s[i + len(frase):]
            fatto = True
            break
        if not fatto:
            raise SystemExit(f"Collegamento non inserito in {slug}: «{frase}»")
    return s


def alleggerisci(s, slug):
    """Guide: nella colonna laterale niente riquadro dei pulsanti e dei comuni (già in testa, nel modulo e nel piè di pagina)."""
    if not slug.startswith("guida-"):
        return s
    s = re.sub(r'<div class="card panel rv"><span class="label">Ne vuole parlare\?</span>.*?</div></div>', "", s, flags=re.S)
    return re.sub(r'<div class="card panel rv"><span class="label">Dove riceviamo clienti</span>.*?</div></div>', "", s, flags=re.S)


def fix_ld(s):
    def repl(m):
        try:
            data = json.loads(m.group(1))
        except ValueError:
            return m.group(0)
        items = data if isinstance(data, list) else [data]
        for it in items:
            t = it.get("@type")
            if t == "LegalService" and "#sede-" not in str(it.get("@id", "")):
                it["@id"] = BASE + "/#studio"
                it["url"] = BASE + "/"
                it.setdefault("logo", BASE + "/img/icon-512.png")
                it["image"] = [BASE + "/img/og.jpg", BASE + "/img/ingresso.webp", BASE + "/img/studio-vetrata.webp"]
                it["openingHoursSpecification"] = [{
                    "@type": "OpeningHoursSpecification",
                    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                    "opens": "09:00", "closes": "19:00",
                }]
                it["sameAs"] = list(dict.fromkeys((it.get("sameAs") or []) + [INSTAGRAM]))
                # Area servita: cerchio di 17 km in linea d'aria (circa 22 km di strada) e i comuni con una pagina
                it["areaServed"] = [
                    {"@type": "GeoCircle", "geoMidpoint": {"@type": "GeoCoordinates", "latitude": 45.3141, "longitude": 8.8486}, "geoRadius": "17000"},
                    {"@type": "City", "name": "Vigevano", "sameAs": "https://it.wikipedia.org/wiki/Vigevano"},
                ] + [{"@type": "City", "name": c["nome"], "url": clean_url(c["slug"])} for c in C.COMUNI] + [
                    {"@type": "City", "name": MI.NOME, "url": clean_url(MI.SLUG), "sameAs": MI.WIKI},
                    {"@type": "City", "name": CM.NOME, "url": clean_url(CM.SLUG), "sameAs": CM.WIKI}]
                it["department"] = [sede_milano_ld(), sede_courmayeur_ld()]
                it.setdefault("hasOfferCatalog", {
                    "@type": "OfferCatalog", "name": "Aree di attività",
                    "itemListElement": [
                        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": n, "url": clean_url("attivita-" + k)}}
                        for k, n in [(k, v[0].upper() + v[1:]) for k, v in MATERIE_KW.items()]
                    ],
                })
                f = it.get("founder")
                if isinstance(f, dict):
                    f["@id"] = BASE + "/#avvocato"
                    f.setdefault("url", clean_url("studio"))
                    f.setdefault("image", BASE + "/img/ritratto-viso.webp")
                    f.setdefault("worksFor", {"@id": BASE + "/#studio"})
                    f["hasCredential"] = {"@type": "EducationalOccupationalCredential", "credentialCategory": "Iscrizione all'Albo degli Avvocati",
                                          "recognizedBy": {"@type": "Organization", "name": "Ordine degli Avvocati di Pavia"}, "dateCreated": "2014-01"}
            elif t == "ProfilePage" and isinstance(it.get("mainEntity"), dict):
                pe = it["mainEntity"]
                pe["@id"] = BASE + "/#avvocato"
                pe["sameAs"] = [INSTAGRAM]
                pe["hasCredential"] = {"@type": "EducationalOccupationalCredential", "credentialCategory": "Iscrizione all'Albo degli Avvocati",
                                       "recognizedBy": {"@type": "Organization", "name": "Ordine degli Avvocati di Pavia"}, "dateCreated": "2014-01"}
                pe["worksFor"] = {"@id": BASE + "/#studio"}
            elif t == "WebSite":
                it["@id"] = BASE + "/#sito"
                it["publisher"] = {"@id": BASE + "/#studio"}
                it["potentialAction"] = {"@type": "SearchAction",
                                         "target": {"@type": "EntryPoint", "urlTemplate": BASE + "/cerca?q={search_term_string}"},
                                         "query-input": "required name=search_term_string"}
            elif t == "Article":
                it["author"] = {"@type": "Organization", "@id": BASE + "/#studio", "name": "Studio Legale Pernorio", "url": BASE + "/"}
                img = str(it.get("mainEntityOfPage", "")).rsplit("/", 1)[-1] + ".jpg"
                if os.path.exists(os.path.join(STATIC, "og", img)):
                    it["image"] = BASE + "/og/" + img
                it["publisher"] = {"@id": BASE + "/#studio"}
        return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"

    return re.sub(r'<script type="application/ld\+json">(.*?)</script>', repl, s, flags=re.S)


GEO_META = {
    CM.SLUG: f'<meta name="geo.region" content="IT-23"><meta name="geo.placename" content="Courmayeur"><meta name="geo.position" content="{CM.CENTRO[0]};{CM.CENTRO[1]}"><meta name="ICBM" content="{CM.CENTRO[0]}, {CM.CENTRO[1]}">',
    MI.SLUG: '<meta name="geo.region" content="IT-MI"><meta name="geo.placename" content="Milano">',
    "index": '<meta name="geo.region" content="IT-PV"><meta name="geo.placename" content="Vigevano"><meta name="geo.position" content="45.3141;8.8486"><meta name="ICBM" content="45.3141, 8.8486">',
    "contatti": '<meta name="geo.region" content="IT-PV"><meta name="geo.placename" content="Vigevano"><meta name="geo.position" content="45.3141;8.8486"><meta name="ICBM" content="45.3141, 8.8486">',
}


def fix_head(s, slug, noindex=False):
    if slug in GEO_META and 'name="geo.region"' not in s:
        s = s.replace('<link rel="icon"', GEO_META[slug] + '\n<link rel="icon"', 1)
    s = s.replace('<meta name="claude:viewport-fit-sides" content="cover">\n', "")
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">', "", s)
    s = re.sub(r'<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>', "", s)
    s = re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/css2[^"]*">', FONT_PRELOAD, s)
    s = s.replace('href="style.css"', 'href="/style.css"').replace('href="favicon.svg"', 'href="/favicon.svg"')
    s = s.replace('href="img/apple-touch-icon.png"', 'href="/img/apple-touch-icon.png"').replace('href="site.webmanifest"', 'href="/site.webmanifest"')
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    url = clean_url(slug)
    extra = ""
    if 'property="og:url"' not in s:
        extra += f'<meta property="og:url" content="{url}">'
    if 'property="og:type"' not in s:
        extra += f'<meta property="og:type" content="{"article" if slug.startswith("guida-") else "website"}">'
    if 'property="og:site_name"' not in s:
        extra += '<meta property="og:site_name" content="Studio Legale Pernorio">'
    if 'name="twitter:card"' not in s:
        extra += '<meta name="twitter:card" content="summary_large_image">'
    if noindex and 'name="robots"' not in s:
        extra += '<meta name="robots" content="noindex, follow">'
    elif 'name="robots"' not in s:
        # anteprime grandi e testo completo nei risultati di Google
        extra += '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">'
    s = s.replace("<link rel=\"icon\"", extra + "\n<link rel=\"icon\"", 1)
    del title
    return s


def fix_nav(s):
    # Aggiunge "Guide" al menu principale e a quello mobile
    if "href='/guide'>Guide</a><a href='/contatti'>" not in s:
        s = s.replace("<a href='/contatti'>Contatti</a></nav>", "<a href='/guide'>Guide</a><a href='/contatti'>Contatti</a></nav>", 1)
        s = s.replace("<a aria-current='page' href='/contatti'>Contatti</a></nav>", "<a href='/guide'>Guide</a><a aria-current='page' href='/contatti'>Contatti</a></nav>", 1)
        arr = re.search(r'<span class="arr">.*?</span>', s, re.S)
        if arr:
            s = re.sub(r"(<nav aria-label=\"Menu\">.*?)(<a (?:aria-current='page' )?href='/contatti'>Contatti)",
                       lambda m: m.group(1) + f"<a href='/guide'>Guide{arr.group(0)}</a>" + m.group(2), s, count=1, flags=re.S)
    return s


LENTE_NAV = f'<a class="icon-btn" href="/cerca" aria-label="Cerca nel sito" title="Cerca nel sito">{CE.ICO_LENTE}</a>'


def fix_cerca_nav(s, slug):
    """Lente di ricerca nell'intestazione, voce "Cerca" nel menu mobile, caselle di ricerca nelle pagine indice."""
    if slug != "cerca":
        s = s.replace('<button class="burger"', LENTE_NAV + '\n<button class="burger"', 1)
    arr = re.search(r'<span class="arr">.*?</span>', s, re.S)
    if arr:
        s = re.sub(r"(<nav aria-label=\"Menu\">.*?)(</nav>)",
                   lambda m: m.group(1) + f"<a href='/cerca'>Cerca{arr.group(0)}</a>" + m.group(2), s, count=1, flags=re.S)
    if slug in ("guide", "domande", "404"):
        # casella sotto il titolo della pagina
        s = re.sub(r'(<section class="phero">.*?)(</div></section>)',
                   lambda m: m.group(1) + CE.modulo(ident="cerca-q") + m.group(2), s, count=1, flags=re.S)
    s = s.replace('<link rel="manifest"', '<link rel="search" type="application/opensearchdescription+xml" title="Studio Legale Pernorio" href="/opensearch.xml"><link rel="manifest"', 1)
    return s


def ancore_h2(s):
    """Dà un id a ogni h2 del contenuto: i risultati della ricerca (e le IA) possono puntare al paragrafo esatto."""
    i, j = s.find("<main"), s.find("</main>")
    if i < 0 or j < 0:
        return s
    visti = set(re.findall(r'\bid=["\']([^"\']+)', s))

    def repl(m):
        if " id=" in m.group(1):
            return m.group(0)
        a = CE.ancora(html.unescape(re.sub(r"<[^>]+>", "", m.group(2))))
        if not a or a in visti:
            return m.group(0)
        visti.add(a)
        return f'<h2{m.group(1)} id="{a}">{m.group(2)}</h2>'
    return s[:i] + re.sub(r"<h2([^>]*)>(.*?)</h2>", repl, s[i:j], flags=re.S) + s[j:]


def pagina_cerca():
    s = pagina("cerca", "Cerca nel sito · Studio Legale Pernorio, Vigevano",
               "Cerchi tra le guide, le domande frequenti e le competenze dello Studio Legale Pernorio di Vigevano: separazione, eredità, affitti, debiti, multe.",
               [("Home", BASE + "/"), ("Cerca", clean_url("cerca"))], "Ricerca", "Cerca nel sito",
               "Scriva la domanda con parole sue. La ricerca legge tutte le guide, le domande frequenti e le pagine dello Studio.",
               CE.corpo_pagina(), aside_std(), script='<script src="/cerca.js" defer></script>')
    # la casella sta nel corpo: via i pulsanti Chiama/WhatsApp dal titolo, restano nel riquadro in fondo
    return re.sub(r"<div class=actions>.*?</div>(</div></section>)", r"\1", s, count=1, flags=re.S)


def fix_footer(s):
    extra = "<li><a href='/strumenti'>Strumenti gratuiti</a></li><li><a href='/costi-avvocato'>Costi e preventivo</a></li><li><a href='/colloquio-online'>Colloquio online</a></li><li><a href='/cerca'>Cerca nel sito</a></li>"
    s = s.replace("<li><a href='/domande'>Domande frequenti</a></li>", "<li><a href='/domande'>Domande frequenti</a></li>" + extra, 1)
    zone = " · ".join(f"<a href='/{c['slug']}'>{esc(c['nome'])}</a>" for c in C.COMUNI)
    blocco = f'<div class="fzones"><span>Dove operiamo:</span> <a href=\'/\'>Vigevano</a> · {zone} · <a href=\'/{C.LOMELLINA["slug"]}\'>Lomellina</a> · <a href=\'/{CM.SLUG}\'>Courmayeur</a> e <a href=\'/{MI.SLUG}\'>Milano</a> (previo appuntamento)</div>\n'
    s = s.replace('<div class="legal">', blocco + '<div class="legal">', 1)
    s = s.replace(f"<li>{ORARI_TXT}</li></ul>", f"<li>{ORARI_TXT}</li><li>Previo appuntamento: <a href='/{CM.SLUG}'>Courmayeur</a> e <a href='/{MI.SLUG}'>Milano</a></li></ul>", 1)
    # menu del telefono: sotto l'indirizzo di Vigevano
    if f'<link rel="canonical" href="{BASE}/">' not in s:  # in home solo le note in fondo
        s = re.sub(r'(<p class="sheet-addr">[^<]*</p>)', lambda m: m.group(1) + f'<p class="sheet-addr">Previo appuntamento: <a href=\'/{CM.SLUG}\'>Courmayeur</a> e <a href=\'/{MI.SLUG}\'>Milano</a></p>', s, count=1)
    return s


def fix_pratica(s, key):
    kw = MATERIE_KW[key]
    h1_orig = re.search(r"<h1>(.*?)</h1>", s).group(1)
    titolo = f"Avvocato per {kw} a Vigevano · Avv. Daniela Pernorio"
    if len(titolo) > 66:
        titolo = f"Avvocato per {kw} a Vigevano · Studio Pernorio"
    s = re.sub(r"<title>.*?</title>", f"<title>{esc(titolo)}</title>", s)
    s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(titolo)}">', s)
    desc_orig = html.unescape(re.search(r'<meta name="description" content="([^"]*)">', s).group(1))
    desc_orig = desc_orig.split(" Studio Legale Pernorio")[0].strip()
    desc = trim(f"Avvocato a Vigevano per {kw}. {desc_orig} Avv. Daniela Pernorio, Tribunale di Pavia: primo colloquio su appuntamento, preventivo scritto.")
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc(desc)}">', s)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc(desc)}">', s)
    s = s.replace(f"<h1>{h1_orig}</h1>", f"<h1>{h1_orig}<span class=\"h1s\">Avvocato a Vigevano e in Lomellina</span></h1>", 1)

    chips = "".join(f"<a class='chip' href='/{c['slug']}'>{esc(c['nome'])}</a>" for c in C.COMUNI)
    pannello = (
        '<div class="card panel rv"><h2>Come lavora lo Studio</h2>'
        '<ul class="ticks"><li><span><b>Primo colloquio</b> in Studio a Vigevano, con i documenti: le strade possibili, i tempi, i rischi.</span></li>'
        '<li><span><b>Preventivo scritto</b> prima di iniziare. <a href="/costi-avvocato">Come si forma il costo</a>.</span></li>'
        '<li><span><b>Anche a distanza</b>: <a href="/colloquio-online">colloquio online</a> in videochiamata, con i documenti inviati prima.</span></li>'
        "<li><span><b>Un solo avvocato</b> segue la pratica dall'inizio alla fine, con aggiornamenti scritti a ogni passaggio.</span></li>"
        '<li><span><b>Accordo prima della causa</b>, quando è possibile: <a href="/attivita-negoziazione-assistita">negoziazione assistita</a> e <a href="/attivita-mediazione-civile">mediazione</a>.</span></li></ul>'
        f'<h3 style="margin-top:22px">Per chi vive in Lomellina e nell\'Abbiatense</h3><div class="chips" style="margin-top:12px">{chips}</div></div>\n'
    )
    if key == "separazione-divorzio":
        pannello = (
            '<div class="card panel article rv">'
            "<h2>Separazione consensuale o giudiziale?</h2>"
            "<p>La <strong>separazione consensuale</strong> presuppone un accordo tra i coniugi su figli, mantenimento e casa. Si può ottenere in tre modi: con ricorso congiunto al Tribunale di Pavia, con la <a href='/attivita-negoziazione-assistita'>negoziazione assistita</a> (un avvocato per ciascun coniuge, senza udienze) oppure, se non ci sono figli minori, non autosufficienti o con disabilità grave e non ci sono trasferimenti di beni, davanti all'ufficiale di stato civile del Comune.</p>"
            "<p>La <strong>separazione giudiziale</strong> si chiede quando l'accordo non c'è. Il giudice decide su affidamento, mantenimento e assegnazione della casa familiare, se necessario dopo un'istruttoria. Dura di più e costa di più: per questo lo Studio cerca sempre prima un accordo, senza rinunciare a tutelare il cliente.</p>"
            "<h2>Casa familiare e mantenimento</h2>"
            "<p>La casa familiare viene assegnata di regola al genitore con cui i figli vivono prevalentemente, indipendentemente da chi ne è proprietario. L'assegno per i figli tiene conto delle loro esigenze, del tenore di vita, dei tempi di permanenza presso ciascun genitore e dei redditi di entrambi. L'assegno per il coniuge spetta solo a chi non ha redditi adeguati.</p>"
            "<h2>Da dove partire</h2>"
            "<p>Prima del colloquio è utile raccogliere i documenti principali con la <a href='/strumento-checklist-separazione'>checklist per la separazione</a>, da spuntare o stampare. Per i costi, vedere <a href='/costi-avvocato'>quanto costa una separazione</a>.</p>"
            "</div>\n" + pannello
        )
    # Sezione locale e guide collegate (tools/territorio.py): danno alla pagina un contenuto che le altre non hanno
    locale = ""
    if key in TE.LOCALE:
        locale = (f'<div class="card panel article rv"><h2>{esc(TE.TITOLO_LOCALE[key])}</h2>{TE.LOCALE[key]}'
                  f'<p class="note-s">Indicazioni generali, aggiornate a {TE_AGGIORNATO}.{TE.VERIFICA}</p></div>\n')
    guide = sorted(MATERIA_GUIDE.get("attivita-" + key, []), key=lambda x: GUIDA_MATERIA.get(x[0]) != "attivita-" + key)  # prima quelle dedicate
    if guide:
        voci = "".join(f"<li><a href='/{g}'>{esc(t)}</a></li>" for g, t in guide)
        locale += (f'<div class="card panel article rv"><h2>Guide dello Studio su {esc(kw)}</h2>'
                   f"<p>Per orientarsi prima del colloquio, preparate dallo Studio:</p><ul>{voci}</ul></div>\n")
    pannello = locale + pannello
    idx = s.find("</div>\n<aside")
    if idx != -1:
        s = s[:idx] + pannello + s[idx:]
    # WhatsApp anche nell'intestazione, con il messaggio già riferito alla materia
    m = re.search(r'(<section class="phero">.*?<div class=actions>.*?)(</div></div></section>)', s, re.S)
    if m and "wa.me" not in m.group(1):
        # m.group(2) = "</div></div></section>": la prima chiude i pulsanti, il messaggio va subito dopo
        s = s.replace(m.group(0), m.group(1) + BTN_WA + '</div><p class="dove" data-dove hidden></p>' + m.group(2)[len("</div>"):], 1)
    s = wa_pagina(s, TE.WA_MATERIA.format(kw=kw))
    tool = STRUMENTI_LINK.get("attivita-" + key)
    if tool is not None:
        s = s.replace('<aside style="display:grid;gap:14px;margin-top:14px">\n', '<aside style="display:grid;gap:14px;margin-top:14px">\n' + strumenti_card(tool), 1)
    return s


def fix_guida(s, slug):
    tool = STRUMENTI_LINK.get(slug)
    if tool is not None:
        s = s.replace('<aside style="display:grid;gap:14px;margin-top:14px">\n', '<aside style="display:grid;gap:14px;margin-top:14px">\n' + strumenti_card(tool), 1)
    s = s.replace("<p class=\"note-s\">A cura dello Studio Legale Pernorio, Avv. Daniela Pernorio, Vigevano.",
                  "<p class=\"note-s\">A cura dello Studio Legale Pernorio, <a href='/studio'>Studio</a>, Vigevano.", 1)
    return s


def approfondimenti(s, slug):
    """Guide originali (src/): collegamenti alle guide di dicembre, prima della nota finale dell'articolo."""
    nuove = GD.APPROFONDIMENTI.get(slug)
    if nuove and "class='approfondisci'" not in s:
        riga = "<p class='approfondisci'><strong>Approfondimenti:</strong> " + " · ".join(f"<a href='/{x}'>{esc(_TIT[x])}</a>" for x in nuove) + "</p>"
        pos = s.find('<p class="note-s">A cura')
        if pos == -1:
            pos = s.find("</article>")
        if pos != -1:
            s = s[:pos] + riga + s[pos:]
    return s


TE_AGGIORNATO = RI.AGGIORNATO


HOME_DESC = "Avv. Daniela Pernorio, avvocato civilista a Vigevano (PV): separazioni, figli, eredità, sfratti, debiti. Tribunale di Pavia. Su appuntamento a Courmayeur e Milano."


def fix_home(s):
    s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{HOME_DESC}">', s, count=1)
    s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{HOME_DESC}">', s, count=1)
    s = s.replace('<p class="sub">Avv. Daniela Pernorio</p>', '<p class="sub">Avv. Daniela Pernorio · Ordine degli Avvocati di Pavia</p>', 1)
    s = s.replace('imagesrcset="img/ritratto-daniela-900.webp 900w, img/ritratto-daniela.webp 1600w"',
                  'imagesrcset="img/ritratto-daniela-900.webp 900w, img/ritratto-daniela.webp 793w"')
    chips = "".join(f"<a class='chip' href='/{c['slug']}'>{esc(c['nome'])} <span class='chip-n'>{esc(c['min'].replace('circa ', ''))}</span></a>" for c in C.COMUNI)
    # Titolo: anche chi cerca "avvocato Vigevano" ritrova la domanda nel titolo principale
    s = s.replace('<span class="label">Avvocato civilista · Vigevano</span>', '<span class="label">Vigevano · Lomellina · Abbiatense</span>', 1)
    s = s.replace("<h1>Studio Legale<br><em>Pernorio</em></h1>",
                  '<h1>Studio Legale<br><em>Pernorio</em><span class="h1s">Avvocato civilista a Vigevano</span></h1>', 1)
    # Messaggio sulla distanza, compilato nel browser (conta.js)
    s = re.sub(r'(<section class="hero.*?<div class="actions">.*?</div>)', r'\1<p class="hero-dove">Via Egidio Sacchetti 14, Vigevano · dal lunedì al venerdì, su appuntamento</p><p class="dove" data-dove hidden></p>', s, count=1, flags=re.S)
    voci = "".join(
        f"<a class='card panel rv gcard prob' href='/{u}'><b>{esc(t)}</b><span class=\"note-s\">{esc(d)} →</span></a>"
        for t, d, u in TE.PROBLEMI)
    problemi = ('<section class="probs"><div class="wrap"><div class="sec-head rv"><span class="label">Da dove partire</span>'
                "<h2>Di cosa ha bisogno?</h2><p class=\"lead\" style=\"margin-top:10px\">Scelga la situazione più vicina alla sua: trova cosa si può fare, i tempi e come lavora lo Studio a Vigevano.</p></div>"
                f'<div class="prob-grid">{voci}</div></div></section>\n')
    fine_hero = s.find("</section>", s.find("<main")) + len("</section>")
    s = s[:fine_hero] + "\n" + problemi + s[fine_hero:]
    sez = (
        '<section><div class="wrap"><div class="sec-head rv"><span class="label">Strumenti e territorio</span><h2>Prima di chiamare</h2></div>'
        f'<div class="tools-grid">{card_online()}{strumenti_card()}'
        f'<a class="card panel rv gcard" href="/costi-avvocato"><span class="label">Trasparenza</span><b>Quanto costa un avvocato</b><span class="note-s">Preventivo scritto, voci di costo, spese vive →</span></a>'
        "</div>"
        f'<div class="card panel rv" style="margin-top:14px"><span class="label">Dove operiamo</span><p style="margin-top:10px">Lo Studio riceve a Vigevano, in Via Egidio Sacchetti 14. Dai comuni qui sotto si arriva in meno di mezz\'ora: il tempo indicato è quello in auto fino allo Studio. </p><div class="chips" style="margin-top:14px">{chips}<a class=\'chip\' href=\'/{C.LOMELLINA["slug"]}\'>Tutta la Lomellina</a></div></div>'
        "</div></section>\n"
    )
    # Inserita prima della sezione "Guide pratiche", altrimenti in fondo al main
    m = re.search(r'<section[^>]*>(?:(?!<section).)*?Guide pratiche', s, re.S)
    if m:
        s = s[: m.start()] + sez + s[m.start():]
    else:
        s = s.replace("</main>", sez + "</main>", 1)
    return s


SEDI_HTML = "<li><strong>Sede</strong>: Vigevano, Via Egidio Sacchetti 14, dal lunedì al venerdì. È anche la sede per le <a href='/domiciliazioni'>domiciliazioni</a>.</li><li><strong><a href='/{cm}'>Courmayeur</a></strong>: in centro, in Via Roma, previo appuntamento telefonico.</li><li><strong><a href='/{mi}'>Milano</a></strong>: ove necessario, previo appuntamento telefonico.</li><li><strong><a href='/colloquio-online'>Online</a></strong>: colloqui in videoconferenza su Microsoft Teams, previo appuntamento.</li>".format(cm=CM.SLUG, mi=MI.SLUG)


def fix_contatti(s):
    s = s.replace('<aside', '<aside', 1)
    scelta = ('<div class="field"><label for="cf-sede">Dove preferisce incontrare l\'avvocato</label>'
              '<select id="cf-sede" name="sede"><option>Sede di Vigevano</option><option>Courmayeur, Via Roma</option><option>Milano</option>'
              '<option>Online, su Microsoft Teams</option><option>Indifferente</option></select></div>')
    s = s.replace('<div class="field"><label for="cf-msg">', scelta + '<div class="field"><label for="cf-msg">', 1)
    s = s.replace("Lo Studio opera anche davanti ai Tribunali di Milano e Novara.",
                  f"Lo Studio opera anche davanti ai Tribunali di Milano e Novara.</p>"
                  "<h3 style=\"margin-top:18px\">Sede e ricevimento</h3><ul>" + SEDI_HTML +
                  "</ul><p>Gli appuntamenti si fissano telefonicamente o via mail, in giorni da concordare.", 1)
    s = s.replace('<p class="sheet-addr">Via Egidio Sacchetti 14, Vigevano · Su appuntamento</p>',
                  f'<p class="sheet-addr">Via Egidio Sacchetti 14, Vigevano · Su appuntamento</p><p class="note-s">Previo appuntamento telefonico anche a <a href=\'/{CM.SLUG}\'>Courmayeur</a> e, ove necessario, a <a href=\'/{MI.SLUG}\'>Milano</a>.</p>', 1)
    m = re.search(r'<div class="card panel rv"><form', s)
    if m:
        s = s[:m.start()] + '<div style="margin-bottom:14px">' + card_online() + '</div>' + s[m.start():]
    s = s.replace('<p class="ok" hidden>Anteprima: nel sito pubblicato la richiesta arriva via email allo Studio.</p>\n', "")
    s = s.replace('<p class="ok" hidden>Anteprima: nel sito pubblicato la richiesta arriva via email allo Studio.</p>', "")
    s = s.replace("<form action='grazie' class='cf' id='cf' method='POST' name='contatti'>",
                  "<form action='/grazie' class='cf' id='cf' method='POST' name='contatti' data-netlify='true' netlify-honeypot='bot-field'>")
    return s


MISURA_TXT = ("<p><b>Misura delle visite, senza cookie.</b> Il sito conta in forma aggregata da dove arrivano le visite "
              "(per esempio Google, la scheda Google dello Studio, ChatGPT o altri assistenti IA) e quante volte vengono toccati i pulsanti "
              "Chiama, WhatsApp e invio dei moduli. Per ogni evento registra solo il tipo, la pagina, la provenienza, la regione, la fascia di distanza e l'ora: nessun cookie, "
              "nessun identificativo del dispositivo. La regione (per la Lombardia, anche se la visita arriva dalla zona di Vigevano e Lomellina o da Pavia) "
              "e la fascia di distanza dallo Studio (entro 22 km, 22-50 km, oltre) vengono ricavate dall'indirizzo IP nel momento della visita: "
              "l'indirizzo IP e la posizione non vengono conservati. La stessa posizione approssimata serve, solo nel momento della visita, "
              "a mostrare nella pagina quanto si è lontani dallo Studio. "
              "La provenienza e la pagina d'ingresso restano nel browser solo per la durata della visita "
              "(sessionStorage) e si cancella chiudendo la scheda. I dati sono conservati su Netlify, Inc. e servono solo allo Studio "
              "per capire quali pagine sono utili. Conta inoltre, lato server, le letture delle pagine da parte dei programmi automatici "
              "delle intelligenze artificiali.</p>\n")


def fix_privacy(s):
    add = ("<p><b>Colloqui a distanza.</b> Con il modulo di richiesta di colloquio online si possono inviare documenti, conservati "
           "dal fornitore del modulo (Netlify, Inc.) per il tempo necessario a gestire la richiesta e poi trasferiti nel fascicolo dello Studio. "
           "Le videochiamate si svolgono, a scelta del cliente, tramite Microsoft Teams (Microsoft), Jitsi Meet (8x8, Inc.) con un link personale non pubblicato, "
           "WhatsApp o telefono. I colloqui non vengono registrati. La prova di videocamera e microfono presente sul sito funziona solo nel browser "
           "e non trasmette immagini né audio.</p>\n"
           "<p><b>Calcolatori e strumenti per assistenti IA.</b> I calcolatori del sito funzionano nel browser e non inviano allo Studio i dati inseriti. "
           "Il servizio per assistenti IA all'indirizzo /mcp e gli strumenti WebMCP restituiscono solo informazioni pubbliche e calcoli: "
           "non chiedono e non conservano dati personali, salvo i normali registri tecnici del fornitore di hosting (Netlify, Inc.). "
           "La funzione che prepara una richiesta di contatto si limita a precompilare il modulo nel browser: l'invio resta sempre una scelta della persona.</p>\n"
           "<p><b>Ricerca nel sito.</b> La ricerca della pagina Cerca avviene per intero nel browser: le parole cercate non vengono inviate allo Studio né registrate. "
           "Il servizio di ricerca per assistenti IA (/api/cerca) restituisce solo testi pubblici del sito; lo Studio conta quante volte viene usato e da quale assistente, "
           "mai il testo delle domande.</p>\n")
    return s.replace("<p><b>Diritti.</b>", add + MISURA_TXT + "<p><b>Diritti.</b>", 1)


def fix_cookie(s):
    s = s.replace("<p>Il sito non usa cookie di profilazione né strumenti di statistica.",
                  "<p>Il sito non usa cookie, né di profilazione né di statistica. Per sapere da dove arrivano le visite usa una misura "
                  "propria senza cookie, descritta nell'<a href='/privacy'>informativa privacy</a>.", 1)
    return s.replace(
        "I caratteri tipografici sono forniti dal servizio Google Fonts: per scaricarli il browser si collega ai server di Google, che ricevono l'indirizzo IP del visitatore.",
        "I caratteri tipografici sono ospitati direttamente sul sito: il browser non si collega a servizi esterni per scaricarli.",
    )


CSS_EXTRA = """
/* --- aggiunte SEO/UX novembre 2026 --- */
.article > h2:first-child{margin-top:0}
.ticks a{text-decoration:underline;text-underline-offset:3px}
h1 .h1s{display:block;margin-top:.5em;font-family:var(--body);font-size:.95rem;letter-spacing:.14em;text-transform:uppercase;font-weight:500;color:var(--graphite)}
footer .fzones{margin-top:28px;font-size:.8rem;line-height:1.9;color:color-mix(in srgb,var(--on-dark) 70%,transparent)}
footer .fzones a{text-decoration:underline;text-underline-offset:3px}
footer .fzones span{text-transform:uppercase;letter-spacing:.16em;font-size:.66rem;margin-right:6px}
.tools-grid{display:grid;gap:14px}
@media (min-width:760px){.tools-grid{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}}
.tool form{display:grid;gap:16px}
.tool label{display:grid;gap:6px;font-size:.9rem;font-weight:500}
.tool input[type=number],.tool input[type=text],.tool input[type=date],.tool select{font:inherit;padding:12px 14px;border:1px solid color-mix(in srgb,var(--ink) 22%,transparent);border-radius:12px;background:var(--paper);color:var(--ink);min-height:48px;width:100%;box-sizing:border-box}
.tool .tgrid{display:grid;gap:14px}
@media (min-width:600px){.tool .tgrid{grid-template-columns:1fr 1fr}}
.tool .tchk{display:flex;align-items:center;gap:10px;grid-template-columns:none}
.tool input[type=checkbox]{width:20px;height:20px;accent-color:var(--ink)}
.qt{width:100%;border-collapse:collapse;margin-top:18px;font-size:.92rem}
.qt th,.qt td{text-align:left;padding:10px 8px;border-bottom:1px solid color-mix(in srgb,var(--ink) 12%,transparent);vertical-align:top}
.qt th{font-size:.7rem;letter-spacing:.14em;text-transform:uppercase;font-weight:500}
.qt small{color:var(--graphite)}
.qt tr.late td{opacity:.55;text-decoration:line-through}
.cklist{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:10px}
.cklist label{display:flex;gap:12px;align-items:flex-start;font-weight:400}
.cklist input{flex:none;margin-top:3px}
.tool h2{font-size:1.5rem;margin-top:22px}
@media print{header.top,.sheet,footer,.dock,aside,.phero .actions,.cta-card,#ck .actions{display:none!important}.tool{box-shadow:none;border:0}}
"""


CSS_EXTRA += """
/* 31/12/2026: nelle griglie lo spazio lo dà il gap, non il margine tra riquadri */
.prob-grid>.panel+.panel,.tools-grid>.panel+.panel,.area-layout>aside>.panel+.panel,[style*="display:grid"]>.panel+.panel{margin-top:0}
.gcard{align-content:start}
@media (min-width:1000px){.area-layout>aside{margin-top:0!important}}
.dove{margin:14px 0 0;font-size:.92rem;line-height:1.5;color:var(--graphite)}
.dove a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.chip-n{font-size:.78rem;color:var(--graphite)}
.prob-grid{display:grid;gap:10px;grid-template-columns:1fr 1fr}
.prob-grid .prob{padding:16px 14px}
@media (max-width:639px){.prob b{font-size:1.08rem}.prob .note-s{display:none}}
@media (min-width:640px){.prob-grid .prob{padding:22px}}
@media (min-width:1000px){.prob-grid{grid-template-columns:repeat(3,1fr)}}
.prob b{font-family:var(--display);font-weight:500;font-size:1.3rem;line-height:1.25}
.prob .note-s{margin-top:6px}
.probs{padding-top:0}
.article .caso{margin:30px 0;padding:22px 22px 18px;border-radius:18px;background:color-mix(in srgb,var(--forest) 7%,var(--card));border:1px solid color-mix(in srgb,var(--forest) 22%,transparent)}
.article .caso .caso-q{font-family:var(--display);font-size:1.45rem;line-height:1.3;margin:8px 0 6px;color:var(--ink)}
.article .caso p{margin:0 0 10px}
.article .caso .actions{margin:14px 0 10px}
/* pulsanti di contatto (dicembre 2026) */
.azioni{display:grid;gap:10px;max-width:460px}
.azioni .btn{padding:0 22px;font-size:.95rem}
.azioni .riga{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.azioni .orari{margin:-2px 0 0;font-size:.82rem;color:var(--graphite);text-align:center}
.phero .azioni{margin-top:26px}
.article .caso{background:var(--forest);color:var(--on-dark);border-color:var(--forest)}
.article .caso .caso-q{color:var(--on-dark)}
.article .caso p{color:color-mix(in srgb,var(--on-dark) 88%,transparent)}
.article .caso a{color:var(--on-dark)}
.article .caso a.btn{text-decoration:none}
.article .caso .btn-light{color:var(--forest)}
.article .caso .azioni{margin-top:16px}
.article .caso .orari{color:color-mix(in srgb,var(--on-dark) 75%,transparent)}
.article .caso .chi{display:flex;align-items:center;gap:12px;margin-bottom:6px}
.article .caso .chi img{width:56px;height:56px;border-radius:50%;object-fit:cover;flex:none;border:2px solid color-mix(in srgb,var(--on-dark) 30%,transparent)}
.article .caso .chi p{margin:0;line-height:1.3}
.article .caso .chi span{display:block;font-size:.8rem;opacity:.8}
.article .caso .dove{color:var(--on-dark)}
/* barra in basso: nascosta mentre si vedono i pulsanti in testa e mentre si scorre in giù */
.dock{transition:transform .35s var(--ease),opacity .35s var(--ease),visibility .35s}
.dock.via{transform:translate(-50%,160%);opacity:0;pointer-events:none}
.dock.via,body.typing .dock{visibility:hidden}
@media (prefers-reduced-motion:reduce){.dock{transition:none}}
.article .materia-l{margin:18px 0 26px;padding:12px 16px;border-left:3px solid var(--forest);background:color-mix(in srgb,var(--forest) 5%,var(--card));border-radius:0 12px 12px 0;font-size:.95rem}
.article .scrivi{margin:34px 0 24px;padding:22px;border-radius:18px;border:1px solid var(--rule);background:var(--card)}
.article .scrivi .caso-q{font-family:var(--display);font-size:1.45rem;line-height:1.3;margin:8px 0 6px;color:var(--ink)}
.article .scrivi form{margin-top:14px}
.article .scrivi .cf textarea{min-height:110px}
.article .scrivi .cf .consent{display:flex;gap:10px;align-items:flex-start;font-size:.85rem;font-weight:400}
.article .scrivi .cf .consent input{width:20px;height:20px;margin-top:1px}
.scrivi,#scrivi,#cf,#calcolo,#interessi{scroll-margin-top:96px}
@media (max-width:640px){.btn{white-space:normal;max-width:100%;padding-top:7px;padding-bottom:7px;line-height:1.25}}
.article p,.article li,.panel p,.panel li,main p{overflow-wrap:anywhere}
@media (max-width:900px){footer ul{gap:0}footer li a{display:inline-block;padding:5px 0}.fzones a{display:inline-block;padding:5px 2px}}
.article .scrivi .hp{display:none}
"""


def accessibile(s):
    """Nome del logo uguale al testo visibile, titoli del piè di pagina fuori dalla gerarchia, caroselli usabili da tastiera."""
    s = re.sub(r'aria-label=(["\'])Studio Legale Pernorio, home', r'aria-label=\1Pernorio Studio Legale, home', s)
    i = s.rfind("<footer")
    if i > 0:
        s = s[:i] + re.sub(r"<h4>(.*?)</h4>", r"<p class='fh'>\1</p>", s[i:], flags=re.S)
    s = s.replace('<div class="rscroll rv"', '<div class="rscroll rv" tabindex="0" role="region" aria-label="Recensioni"')
    s = re.sub(r'(id="(?:famiglia|casa|crediti|debiti|contratti|accordi)[^"]*">)<h3>(.*?)</h3>', r'\1<h2 class="h3">\2</h2>', s)
    return s.replace('<div class="gscroll rv"', '<div class="gscroll rv" tabindex="0" role="region" aria-label="Fotografie dello Studio"')


def build_css():
    fonts = open(os.path.join(STATIC, "fonts", "fonts.css"), encoding="utf-8").read()
    css = open(os.path.join(SRC, "style.css"), encoding="utf-8").read()
    return fonts + "\n" + css + CSS_EXTRA + CO.CSS + CE.CSS


# ---------------------------------------------------------------------------
# Agenti IA: grafo delle entità, versione Markdown, WebMCP (vedi tools/agenti.py)
# ---------------------------------------------------------------------------

def dati_studio():
    return {
        "nome": "Studio Legale Pernorio",
        "avvocato": "Avv. Daniela Pernorio, avvocato civilista iscritta all'Ordine degli Avvocati di Pavia dal 2014",
        "indirizzo": "Via Egidio Sacchetti 14, 27029 Vigevano (PV), Italia",
        "telefono": "+39 0381 386276",
        "whatsapp": "https://wa.me/393333368757",
        "instagram": INSTAGRAM,
        "orari": ORARI_TXT,
        "tribunali": ["Pavia", "Milano", "Novara", "Aosta"],
        "sede": "Via Egidio Sacchetti 14, Vigevano (anche per domiciliazioni)",
        "altri_luoghi_di_ricevimento": [{"luogo": "Courmayeur (AO), Via Roma, in centro", "modalita": "previo appuntamento telefonico", "url": clean_url(CM.SLUG)},
                                         {"luogo": "Milano", "modalita": "ove necessario, previo appuntamento telefonico", "url": clean_url(MI.SLUG)}],
        "colloqui_online": "videoconferenza su Microsoft Teams, previo appuntamento",
        "primo_colloquio": "In Studio a Vigevano oppure online in videochiamata, su appuntamento; preventivo scritto prima di iniziare.",
        "contatti": clean_url("contatti"),
        "colloquio_online": clean_url(CO.SLUG),
        "costi": clean_url("costi-avvocato"),
        "materie": [{"nome": v[0].upper() + v[1:], "url": clean_url("attivita-" + k)} for k, v in MATERIE_KW.items()],
        "comuni_serviti": [{"nome": "Vigevano", "url": BASE + "/"}] + [
            {"nome": c["nome"], "distanza": c["km"], "url": clean_url(c["slug"])} for c in C.COMUNI],
        "avvertenza": "Informazioni generali: ogni caso va valutato sui documenti con l'avvocato.",
    }


TITOLI_NUOVI = {
    "guida-eredita-con-debiti": "Eredità con debiti: rinuncia o beneficio d'inventario · Vigevano",
    "guida-usucapione-quando-si-diventa-proprietari": "Usucapione: quando si diventa proprietari · Studio Pernorio",
}

DESC_NUOVE = {
    "index": "Avv. Daniela Pernorio, avvocato civilista a Vigevano (PV): separazioni e divorzi, figli, eredità, sfratti, debiti con banche. Tribunale di Pavia.",
    "diritto-di-famiglia": "Separazione, divorzio, affidamento e mantenimento dei figli, unioni civili e convivenze: l'Avv. Daniela Pernorio a Vigevano, Tribunale di Pavia.",
    "guide": "Guide pratiche dell'Avv. Daniela Pernorio su famiglia, eredità, casa, debiti, lavoro e multe: risposte chiare, fonti di legge e casi frequenti.",
    "cookie": "Informativa cookie dello Studio Legale Pernorio di Vigevano: nessun cookie, nessuna profilazione; le visite sono contate in forma aggregata.",
    "privacy": "Informativa privacy dello Studio Legale Pernorio, Vigevano: quali dati raccoglie il sito con i moduli di contatto, perché e per quanto tempo.",
    "attivita": "Le 18 materie dell'Avv. Daniela Pernorio, avvocato civilista a Vigevano: famiglia e figli, eredità, casa e affitti, debiti, contratti, incidenti, lavoro.",
    "domiciliazioni": "Domiciliazioni e sostituzioni d'udienza per colleghi avvocati presso i Tribunali di Pavia, Milano e Novara e il Giudice di Pace di Vigevano.",
}

TITOLI_NUOVI.update(RI.TITOLI)
DESC_NUOVE.update(RI.DESCRIZIONI)

# Fonti normative aggiunte dopo l'analisi delle ricerche
FO.ATTI.setdefault("urn:nir:stato:decreto.legislativo:1993-09-01;385", "D.Lgs. 1 settembre 1993, n. 385 (Testo unico bancario)")
_ATTO = {"cc": FO.CC, "cpc": FO.CPC, "tub": "urn:nir:stato:decreto.legislativo:1993-09-01;385"}
for _slug, _lst in RI.FONTI_EXTRA.items():
    _gia = {x["urn"] for x in FO.FONTI.get(_slug, [])}
    for _et, _a, _art in _lst:
        _f = FO.f(_et, _ATTO[_a], _art)
        if _f["urn"] not in _gia:
            FO.FONTI.setdefault(_slug, []).append(_f)


# Navigazione istantanea: il browser precarica la pagina quando il dito o il mouse
# si avvicina al link (Speculation Rules, Chrome/Edge; ignorato dagli altri browser).
SPECULATION = ('<script type="speculationrules">' + json.dumps({"prefetch": [{"where": {"and": [
    {"href_matches": "/*"}, {"not": {"href_matches": "/grazie"}}, {"not": {"href_matches": "/*.md"}},
    {"not": {"selector_matches": "[target=_blank]"}}]}, "eagerness": "moderate"}]}) + "</script>")


CORRELATE = {}

# Materie affini: due guide si propongono a vicenda solo se la materia è la stessa o dello stesso gruppo
AFFINI = [
    {"separazione-divorzio", "affidamento-minori", "unioni-civili", "negoziazione-assistita", "mediazione-civile"},
    {"locazioni-comodato", "sfratti", "condominio"},
    {"usucapione-diritti-reali", "successioni"},
    {"successioni", "amministrazione-di-sostegno"},
    {"saldo-e-stralcio", "recupero-crediti", "crisi-impresa", "contratti"},
    {"sinistri-responsabilita", "codice-della-strada"},
]
STOP = set("della delle degli dello dalla dalle sono come cosa quando quanto anche più può deve fare essere stato alla allo agli alle nella nelle negli nel con per tra fra che non una uno gli dei del dal sul sulla questo questa studio pernorio avvocato vigevano guida guide".split())


def calcola_correlate(pagine):
    """Per ogni guida, le 3 guide più vicine per contenuto (Jaccard sulle parole)."""
    def parole(h):
        m = re.search(r"<main>(.*)</main>", h, re.S)
        t = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>", " ", m.group(1) if m else h, flags=re.S)))
        return {w for w in re.findall(r"[a-zàèéìòù]{5,}", t.lower()) if w not in STOP}
    g = {k: parole(v) for k, v in pagine.items() if k.startswith("guida-")}
    df = {}
    for ws in g.values():
        for w in ws:
            df[w] = df.get(w, 0) + 1
    comuni = {w for w, n in df.items() if n > len(g) * 0.2}  # parole troppo diffuse: non distinguono il tema
    g = {k: ws - comuni for k, ws in g.items()}
    titoli = {k: html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", v, re.S).group(1)) for k, v in pagine.items() if k in g}
    for a in g:
        def materie(k):
            return {x[len("attivita-"):] for x in (GUIDA_MATERIA.get(k), TE.SECONDA_MATERIA.get(k)) if x}
        ma = materie(a)
        def grado(b):  # 2 = stessa materia, 1 = materia affine, 0 = fuori tema
            mb = materie(b)
            return 2 if ma & mb else 1 if any(ma & g_ and mb & g_ for g_ in AFFINI) else 0
        sim = sorted(((grado(b), len(g[a] & g[b]) / max(1, len(g[a] | g[b])), b) for b in g if b != a and grado(b)), reverse=True)[:3]
        CORRELATE[a] = [(b, re.sub(r"<[^>]+>", "", titoli[b]).strip()) for _, _, b in sim]


TEL_TXT = "0381 386276"


def cta_guida(s, slug):
    """Pulsanti in testa alla guida e riquadro 'il suo caso' a metà articolo."""
    if not slug.startswith("guida-") or slug == "guida-domiciliazioni-tribunale-pavia":
        return s
    # pulsanti nell'intestazione, se mancano (guide originali)
    m = re.search(r'(<section class="phero">.*?<p class=lead>.*?</p>)(</div></section>)', s, re.S)
    if m and "class=actions" not in m.group(1):
        s = s.replace(m.group(0), m.group(1) + f"<div class=actions>{BTN_CALL}{BTN_WA}</div>" + m.group(2), 1)
    a = s.find('<article class="card panel article')
    if a == -1:
        return s
    dom, testo = RI.CTA.get(slug, RI.CTA_DEFAULT)
    mat = [x for x in (GUIDA_MATERIA.get(slug), TE.SECONDA_MATERIA.get(slug)) if x in TE.ANCORA]
    segue = ""
    if mat:
        coll = " e ".join(f"<a href='/{x}'>{esc(TE.ANCORA[x])}</a>" for x in mat)
        segue = (f"<p>Lo Studio segue queste pratiche a Vigevano e in tutta la Lomellina: {coll}. "
                 "Per chi risiede altrove, il primo colloquio può svolgersi <a href='/colloquio-online'>in videoconferenza</a>.</p>")
        if slug in {g["slug"] for g in CM.GUIDE}:
            coll = " e ".join(f"<a href='/{x}'>{esc(TE.ANCORA[x].replace(' a Vigevano', ''))}</a>" for x in mat)
            segue = (f"<p>Lo Studio segue queste pratiche ({coll}) anche per chi vive lontano, <a href='/colloquio-online'>in videoconferenza</a>. "
                     f"Di persona riceve a Vigevano e, previo appuntamento, a <a href='/{CM.SLUG}'>Courmayeur</a>.</p>")
    titolo = re.sub(r"<[^>]+>", "", html.unescape(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))).strip()
    s = wa_pagina(s, TE.WA_GUIDA.format(titolo=titolo))
    a = s.find('<article class="card panel article')
    wa_g = wa_link(TE.WA_GUIDA.format(titolo=titolo))
    box = (
        '<aside class="caso" aria-label="Parlarne con lo Studio">'
        '<div class="chi"><img src="/img/ritratto-avatar.webp" width="56" height="56" alt="Avv. Daniela Pernorio" loading="lazy">'
        '<p><b>Avv. Daniela Pernorio</b><span>Ordine degli Avvocati di Pavia</span></p></div>'
        f'<p class="caso-q">{esc(dom)}</p><p>{esc(testo)}</p>{segue}'
        '<div class="azioni">'
        f'<a class="btn btn-light full" href="tel:+390381386276">Chiama lo Studio</a>'
        f'<div class="riga"><a class="btn btn-line" href="{wa_g}" target="_blank" rel="noopener">WhatsApp</a>'
        '<a class="btn btn-line" href="#scrivi">Scrivi</a></div>'
        f'<p class="orari">{TEL_TXT} · {ORARI_TXT}</p></div>'
        '<p class="dove" data-dove hidden></p></aside>\n'
    )
    s = modulo_guida(s, slug, titolo, mat)
    a = s.find('<article class="card panel article')
    fine = s.find("</article>", a)
    pos = [m.start() for m in re.finditer(r"<h2[ >]", s[a:fine])]
    i = a + pos[2] if len(pos) >= 3 else (a + pos[-1] if pos else s.rfind('<p class="note-s">A cura', a, fine))
    if i < a:
        return s
    return s[:i] + box + s[i:]


def azioni_testa(s, slug):
    """Intestazione di guide e materie: un pulsante principale per telefonare, con numero e orari
    sotto, e una riga con WhatsApp e Scrivi."""
    m = re.search(r'(<section class="phero">.*?)<div class=actions>(.*?)</div>', s, re.S)
    if not m or not (slug.startswith("guida-") or slug.startswith("attivita-")):
        return s
    links = re.findall(r'<a [^>]*>.*?</a>', m.group(2), re.S)
    href = lambda x: re.search(r'href=["\']([^"\']+)', x).group(1)
    wa = next((href(x) for x in links if "wa.me" in x), WA)
    scrivi = next((href(x) for x in links if "#scrivi" in x), "#scrivi" if "id='scrivi'" in s else "/contatti#scrivi")
    nuovo = ('<div class="azioni">'
             '<a class="btn btn-primary full" href="tel:+390381386276">Chiama lo Studio</a>'
             f'<p class="orari">{TEL_TXT} · {ORARI_TXT}</p>'
             f'<div class="riga"><a class="btn btn-ghost" href="{wa}" target="_blank" rel="noopener">WhatsApp</a>'
             f'<a class="btn btn-ghost" href="{scrivi}">Scrivi</a></div></div>')
    return s[:m.start()] + m.group(1) + nuovo + s[m.end():]


def modulo_guida(s, slug, titolo, mat):
    """Le guide portano la maggior parte delle visite ma pochi contatti (2 su 364 in 30 giorni, contro
    10 su 40 nelle pagine delle materie): rimando alla materia subito dopo la sintesi e modulo breve
    in fondo, per chi legge da lontano o fuori orario e non telefona."""
    a = s.find('<article class="card panel article')
    fine = s.find("</article>", a)
    if a == -1 or "class='scrivi'" in s:
        return s
    if mat:
        riga = (f"<p class='materia-l'>Come lo Studio assiste in questi casi: "
                f"<a href='/{mat[0]}'>{esc(TE.ANCORA[mat[0]])}</a>.</p>")
        p = s.find("</p>", s.find('<div class="prose">', a) if s.find('<div class="prose">', a) != -1 else a)
        if a < p < fine:
            s = s[:p + 4] + riga + s[p + 4:]
            fine = s.find("</article>", a)
    form = (
        "<aside class='scrivi' id='scrivi' aria-label='Scrivere allo Studio'>"
        "<span class='label'>Scrivere allo Studio</span>"
        "<p class='caso-q'>Descriva brevemente la sua situazione</p>"
        "<p>La richiesta viene letta dall'Avv. Daniela Pernorio, che la ricontatterà per un primo inquadramento "
        "e, se opportuno, per fissare un appuntamento a Vigevano o in videoconferenza.</p>"
        "<form name='caso-guida' class='cf' method='POST' action='/grazie' data-netlify='true' netlify-honeypot='bot-field'>"
        "<input type='hidden' name='form-name' value='caso-guida'>"
        f"<input type='hidden' name='guida' value='{esc(titolo)}'>"
        "<p class='hp'><label>Non compilare<input name='bot-field'></label></p>"
        "<div class='field'><label for='sg-nome'>Nome e cognome</label><input id='sg-nome' name='nome' autocomplete='name' required></div>"
        "<div class='field'><label for='sg-tel'>Telefono</label><input id='sg-tel' name='telefono' type='tel' autocomplete='tel' inputmode='tel' required></div>"
        "<div class='field'><label for='sg-email'>Email (facoltativa)</label><input id='sg-email' name='email' type='email' autocomplete='email' inputmode='email'></div>"
        "<div class='field'><label for='sg-msg'>La sua situazione, in poche righe</label><textarea id='sg-msg' name='messaggio' required></textarea></div>"
        "<label class='consent' for='sg-privacy'><input id='sg-privacy' name='privacy' type='checkbox' required>"
        "<span>Ho letto l'<a href='/privacy'>informativa privacy</a>.</span></label>"
        "<button class='btn btn-primary full' type='submit'>Invia la richiesta</button>"
        "</form><p class='note-s'>I dati servono solo per ricontattarla e non vengono condivisi.</p></aside>"
    )
    n = s.rfind('<p class="note-s">A cura', a, fine)
    pos = n if n != -1 else fine
    s = s[:pos] + form + s[pos:]
    return s.replace("<a href='/contatti#scrivi'><svg", "<a href='#scrivi'><svg")


def applica_ricerche(s, slug):
    """Sezioni, FAQ e date aggiornate per le pagine viste in Search Console (tools/ricerche.py)."""
    if slug in RI.TITOLI:
        s = re.sub(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{esc(RI.TITOLI[slug])}">', s, count=1)
    sez = RI.SEZIONI.get(slug)
    faq = RI.FAQ.get(slug)
    if not (sez or faq) or "</article>" not in s:
        return s
    firma = '<p class="note-s">A cura dello Studio Legale Pernorio'
    if sez:
        i = s.rfind(firma)
        i = i if i != -1 else s.rfind("</article>")
        s = s[:i] + sez.strip() + "\n" + s[i:]
    s = re.sub(r"(Aggiornato a )ottobre 2026", r"\g<1>" + RI.AGGIORNATO, s)
    s = re.sub(r'"dateModified": "[^"]*"', f'"dateModified": "{OGGI}"', s)
    if faq:
        det = "".join(f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faq)
        box = (f'<div class="card panel faq rv" style="margin-top:14px"><h2>Domande frequenti</h2>{det}</div>' + ld(faq_ld(faq)))
        i = s.rfind("</article>") + len("</article>")
        s = s[:i] + box + s[i:]
    return s


def redirects(tutte):
    """301 da /pagina.html a /pagina (Search Console vede entrambe) e dai vecchi indirizzi."""
    righe = ["", "# Generato da tools/build.py: una sola versione per pagina, senza .html"]
    for vecchio, nuovo in RI.VECCHI_URL.items():
        righe.append(f"{vecchio}  {nuovo}  301!")
    for slug in sorted(tutte):
        if slug in ("index", "404"):
            continue
        righe.append(f"/{slug}.html  /{slug}  301!")
    return "\n".join(righe) + "\n"


def titolo_corto(t, n=65):
    """Title entro n caratteri (Google taglia oltre ~600 px): si accorcia la firma, mai il tema."""
    base = t.split(" · ")[0]
    if len(t) <= n:
        return t
    for suff in (" · Studio Pernorio, Vigevano", " · Studio Pernorio", " · Vigevano", ""):
        if "Vigevano" in base and "Vigevano" in suff:
            continue
        if len(base + suff) <= n:
            return base + suff
    return base


def fix_agenti(s, slug):
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    if m:
        nuovo = esc(TITOLI_NUOVI.get(slug) or titolo_corto(html.unescape(m.group(1).strip())))
        s = s.replace(m.group(0), f"<title>{nuovo}</title>", 1)
        s = re.sub(r'<meta property="og:title" content="[^"]*">', lambda _: f'<meta property="og:title" content="{nuovo}">', s, count=1)
    if CORRELATE.get(slug) and "</article>" in s:
        li = "".join(f"<li><a href='/{b}'>{esc(t)}</a></li>" for b, t in CORRELATE[slug])
        i = s.rfind("</article>") + len("</article>")
        s = s[:i] + f'<div class="card panel rv" style="margin-top:14px"><h2>Guide correlate</h2><ul>{li}</ul></div>' + s[i:]
    if slug in DESC_NUOVE:
        d = esc(DESC_NUOVE[slug])
        s = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', s, count=1)
        s = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', s, count=1)
    title = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())
    m = re.search(r'<meta name="description" content="([^"]*)">', s)
    desc = html.unescape(m.group(1)) if m else ""
    url = clean_url(slug)

    fonti = FO.FONTI.get(slug, [])

    def bc(mm):
        d = json.loads(mm.group(1))
        if isinstance(d, dict) and d.get("@type") == "BreadcrumbList":
            d["@id"] = url + "#percorso"
        if isinstance(d, dict) and d.get("@type") == "Article" and fonti:
            d["citation"] = [{"@type": "Legislation", "name": x["etichetta"], "legislationIdentifier": x["urn"],
                              "url": x["url"], "isPartOf": {"@type": "Legislation", "name": FO.ATTI[x["atto"]]},
                              "legislationJurisdiction": "IT"} for x in fonti]
        return ld(d)
    s = re.sub(r'<script type="application/ld\+json">(.*?)</script>', bc, s, flags=re.S)
    if fonti and "</article>" in s:
        li = "".join(f'<li><a href="{esc(x["url"])}" target="_blank" rel="noopener">{esc(x["etichetta"])}</a></li>' for x in fonti)
        box = ('<div class="card panel rv fonti" style="margin-top:14px"><h2>Fonti normative</h2>'
               f'<ul>{li}</ul><p class="note-s">Testi ufficiali su Normattiva, la banca dati pubblica della normativa italiana. Collegamenti controllati il 23/12/2026.</p></div>')
        i = s.rfind("</article>") + len("</article>")
        s = s[:i] + box + s[i:]
    nodi = []
    if url + "#pagina" not in s:
        n = AG.nodo_pagina(slug, title, desc, OGGI)
        if url + "#percorso" not in s:
            del n["breadcrumb"]
        nodi.append(n)
    if slug.startswith("attivita-"):
        kw = MATERIE_KW[slug[len("attivita-"):]]
        srv = AG.nodo_servizio(slug, "Avvocato per " + kw, url)
        srv["areaServed"] = ([{"@type": "City", "name": "Vigevano", "sameAs": "https://it.wikipedia.org/wiki/Vigevano"}]
                             + [{"@type": "City", "name": c["nome"]} for c in C.COMUNI]
                             + [{"@type": "AdministrativeArea", "name": "Lomellina"},
                                {"@type": "City", "name": MI.NOME, "sameAs": MI.WIKI}])
        srv["availableChannel"].insert(1, {"@type": "ServiceChannel", "name": "A Milano, previo appuntamento", "serviceLocation": {"@id": BASE + "/#sede-milano"}, "serviceUrl": clean_url(MI.SLUG)})
        if slug in {t[0] for t in CM.TEMI}:
            srv["areaServed"].append({"@type": "City", "name": CM.NOME, "sameAs": CM.WIKI})
            srv["availableChannel"].insert(1, {"@type": "ServiceChannel", "name": "A Courmayeur, in Via Roma, previo appuntamento", "serviceLocation": {"@id": BASE + "/#sede-courmayeur"}, "serviceUrl": clean_url(CM.SLUG)})
        nodi.append(srv)
    if slug == "contatti" and nodi:
        nodi[0]["mainEntity"] = [{"@id": BASE + "/#studio"}, {"@id": BASE + "/#sede-courmayeur"}, {"@id": BASE + "/#sede-milano"}]
        nodi += [sede_courmayeur_ld(True), sede_milano_ld(True)]
    if os.path.exists(os.path.join(STATIC, "og", slug + ".jpg")):
        img = f"{BASE}/og/{slug}.jpg"
        s = re.sub(r'<meta property="og:image" content="[^"]*">', "", s)
        s = re.sub(r'<meta name="twitter:image" content="[^"]*">', "", s)
        s = s.replace('<link rel="icon"', f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{esc(title)}"><meta name="twitter:image" content="{img}">\n<link rel="icon"', 1)
        if nodi:
            nodi[0]["primaryImageOfPage"] = {"@type": "ImageObject", "url": img, "width": 1200, "height": 630}
    if nodi:
        s = s.replace("</body>", "".join(ld(n) for n in nodi) + "\n</body>", 1)
    testa = f'<link rel="alternate" type="text/markdown" href="{AG.md_di(slug)}" title="Versione Markdown per assistenti IA">'
    s = s.replace('<link rel="manifest"', testa + '<link rel="manifest"', 1)
    s = s.replace("</body>", '<script src="/agenti.js" defer></script><script src="/conta.js" defer></script>\n' + SPECULATION + "\n</body>", 1)
    if slug == "contatti":
        s = AG.modulo_webmcp(s)
    return s


def csp(tutte):
    """Content-Security-Policy rigorosa: solo script del sito e script interni elencati per hash."""
    import base64
    import hashlib
    hs = set()
    for h in tutte.values():
        for m in re.finditer(r'<script(?: type="speculationrules")?>(.*?)</script>', h, re.S):
            hs.add("'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode()).digest()).decode() + "'")
    handler = "'sha256-" + base64.b64encode(hashlib.sha256(b"return false").digest()).decode() + "'"
    return "; ".join([
        "default-src 'self'",
        "script-src 'self' " + " ".join(sorted(hs)) + " 'unsafe-hashes' " + handler,
        "style-src 'self' 'unsafe-inline'",
        "img-src 'self' data: blob:",
        "font-src 'self'",
        "connect-src 'self'",
        "media-src 'self' blob: mediastream:",
        "frame-src 'none'",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'self'",
        "upgrade-insecure-requests",
    ])


def scrivi_agenti(tutte, indicizzabili):
    """File per agenti: Markdown di ogni pagina, indici di ricerca, agenti.js, robots.txt, server MCP, API di ricerca."""
    indice, md, meta = [], {}, {}
    for slug in indicizzabili:
        s = tutte[slug]
        md[slug] = AG.pagina_md(slug, s, DATE[slug]["mod"])
        with open(os.path.join(DIST, AG.md_di(slug).lstrip("/")), "w", encoding="utf-8") as fh:
            fh.write(md[slug])
        t = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1).strip())
        m = re.search(r'<meta name="description" content="([^"]*)">', s)
        d = html.unescape(m.group(1)) if m else ""
        meta[slug] = (t, d)
        h2 = " · ".join(x for x in (html.unescape(re.sub(r"<[^>]+>", "", x)).strip() for x in re.findall(r"<h2[^>]*>(.*?)</h2>", s, re.S))
                        if x.lower() not in CE.SEZIONI_ESCLUSE and x.lower() not in CE.RIGHE_ESCLUSE)
        indice.append({"t": t, "d": d, "k": h2[:600], "u": clean_url(slug), "m": BASE + AG.md_di(slug)})
    with open(os.path.join(DIST, "cerca.json"), "w", encoding="utf-8") as fh:
        json.dump(indice, fh, ensure_ascii=False, separators=(",", ":"))
    # Ricerca sul testo completo: indice dei passaggi, motore per il browser, API pubblica
    ix = CE.indice(md, meta)
    with open(os.path.join(DIST, "cerca-testo.json"), "w", encoding="utf-8") as fh:
        json.dump(ix, fh, ensure_ascii=False, separators=(",", ":"))
    with open(os.path.join(DIST, "cerca.js"), "w", encoding="utf-8") as fh:
        fh.write(CE.pagina_js())
    with open(os.path.join(DIST, "opensearch.xml"), "w", encoding="utf-8") as fh:
        fh.write(CE.OPENSEARCH)
    with open(os.path.join(DIST, "agenti.js"), "w", encoding="utf-8") as fh:
        fh.write(AG.agenti_js(dati_studio()))
    # Server MCP e API di ricerca (Netlify Functions), scheda di scoperta, OpenAPI
    versione = OGGI.replace("-", ".")
    os.makedirs(FUNZIONI, exist_ok=True)
    with open(os.path.join(FUNZIONI, "mcp.mjs"), "w", encoding="utf-8") as fh:
        fh.write(AG.mcp_function(dati_studio(), indice, versione, ix, CE.motore_js(), CE.CONTA_JS))
    with open(os.path.join(FUNZIONI, "cerca.mjs"), "w", encoding="utf-8") as fh:
        fh.write(CE.api_function(ix))
    with open(os.path.join(DIST, "openapi.json"), "w", encoding="utf-8") as fh:
        json.dump(CE.openapi(versione), fh, ensure_ascii=False, indent=1)
    wk = os.path.join(DIST, ".well-known", "mcp")
    os.makedirs(wk, exist_ok=True)
    with open(os.path.join(wk, "server-card.json"), "w", encoding="utf-8") as fh:
        json.dump(AG.server_card(versione), fh, ensure_ascii=False, indent=1)
    with open(os.path.join(DIST, "robots.txt"), "w", encoding="utf-8") as fh:
        fh.write(AG.ROBOTS)
    return md, ix


# ---------------------------------------------------------------------------

def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(SRC, DIST)
    shutil.copytree(os.path.join(STATIC, "fonts"), os.path.join(DIST, "fonts"))
    if os.path.isdir(os.path.join(STATIC, "og")):
        shutil.copytree(os.path.join(STATIC, "og"), os.path.join(DIST, "og"))
    for fn in os.listdir(os.path.join(STATIC, "root")):
        shutil.copy(os.path.join(STATIC, "root", fn), os.path.join(DIST, fn))
    os.remove(os.path.join(DIST, "fonts", "fonts.css"))
    with open(os.path.join(DIST, "style.css"), "w", encoding="utf-8") as fh:
        fh.write(build_css())

    pagine = {}
    for fn in sorted(os.listdir(SRC)):
        if fn.endswith(".html"):
            pagine[fn[:-5]] = open(os.path.join(SRC, fn), encoding="utf-8").read().replace(RF.VECCHIO_MULTA, RF.NUOVO_MULTA)

    nuove = {}
    nuove.update(pagine_comuni())
    nuove[C.LOMELLINA["slug"]] = pagina_lomellina()
    nuove[CM.SLUG] = pagina_courmayeur()
    nuove[MI.SLUG] = pagina_milano()
    nuove[C.COSTI["slug"]] = pagina_info(C.COSTI)
    nuove.update(pagine_strumenti())
    nuove.update(pagine_guide())
    nuove[CO.SLUG] = pagina_colloquio()
    nuove["cerca"] = pagina_cerca()

    calcola_materie({**pagine, **nuove})
    calcola_correlate({**pagine, **nuove})
    _titoli = {k: re.sub(r"<[^>]+>", "", html.unescape(m.group(1))).strip()
               for k, v in {**pagine, **nuove}.items() if (m := re.search(r"<h1[^>]*>(.*?)</h1>", v, re.S))}
    tutte = {}
    for slug, s in list(pagine.items()) + list(nuove.items()):
        if slug.startswith("attivita-"):
            s = fix_pratica(s, slug[len("attivita-"):])
        elif slug.startswith("guida-"):
            s = fix_guida(s, slug)
        elif slug == "index":
            s = fix_home(s)
        elif slug == "contatti":
            s = fix_contatti(s)
        elif slug == "cookie":
            s = fix_cookie(s)
        elif slug == "privacy":
            s = fix_privacy(s)
        elif slug == "guide":
            s = fix_indice_guide(s)
        elif slug == "studio":
            s = fix_studio(s)
        elif slug.startswith("avvocato-"):
            nome = next((c["nome"] for c in C.COMUNI if c["slug"] == slug), None)
            if nome:
                s = wa_pagina(s, TE.WA_COMUNE.format(nome=nome))
            elif slug == CM.SLUG:
                s = wa_pagina(s, CM.WA_MSG)
            elif slug == MI.SLUG:
                s = wa_pagina(s, MI.WA_MSG)
        s = RF.applica(s, slug, CORRELATE, _titoli, faq_html, lambda q: '<script type="application/ld+json">' + json.dumps(faq_ld(q), ensure_ascii=False) + "</script>")
        s = applica_ricerche(s, slug)
        s = approfondimenti(s, slug)
        s = cta_guida(s, slug)
        s = azioni_testa(s, slug)
        s = fix_orari_social(s)
        s = fix_urls(s)
        s = fix_ld(s)
        s = fix_head(s, slug, noindex=slug in ("404", "grazie", "cerca"))
        s = fix_nav(s)
        s = fix_cerca_nav(s, slug)
        s = fix_footer(s)
        s = s.replace(" a Abbiategrasso", " ad Abbiategrasso")
        s = ancore_h2(s)
        if slug not in ("404", "grazie"):
            s = fix_agenti(s, slug)
        if slug == "cerca":
            s = re.sub(r'<link rel="alternate" type="text/markdown"[^>]*>', "", s)
        s = link_testo(s, slug)
        s = alleggerisci(s, slug)
        if slug.startswith("attivita-"):
            s = re.sub(r"(['\"])/contatti#scrivi", r"\1/contatti?tema=" + slug[len("attivita-"):] + "#scrivi", s)
        s = accessibile(s)
        s = RF.visivo(s, slug)
        s = date_vere(s, slug)
        tutte[slug] = s
        with open(os.path.join(DIST, slug + ".html"), "w", encoding="utf-8") as fh:
            fh.write(s)

    with open(DATE_FILE, "w", encoding="utf-8") as fh:
        json.dump(DATE, fh, ensure_ascii=False, indent=1, sort_keys=True)

    # Sitemap
    esclusi = {"404", "grazie", "cerca"}
    prio = {"index": "1.0", "attivita": "0.9", "contatti": "0.9", "studio": "0.8"}
    urls = []
    for slug in sorted(tutte, key=lambda x: (x != "index", x)):
        if slug in esclusi:
            continue
        p = prio.get(slug, "0.9" if slug in (CM.SLUG, MI.SLUG) else "0.8" if slug.startswith(("attivita-", "avvocato-")) else "0.7")
        urls.append(f"<url><loc>{clean_url(slug)}</loc><lastmod>{DATE[slug]['mod']}</lastmod><priority>{p}</priority></url>")
    with open(os.path.join(DIST, "sitemap.xml"), "w", encoding="utf-8") as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")

    # robots.txt, Markdown, indice di ricerca e WebMCP
    md, ix = scrivi_agenti(tutte, [x for x in tutte if x not in esclusi])

    # llms.txt e llms-full.txt
    for fn in ("llms.txt", "llms-full.txt"):
        t = fix_urls(open(os.path.join(SRC, fn), encoding="utf-8").read())
        if fn == "llms.txt":
            t = t.rstrip() + "\n\n## Dove operiamo\n\n"
            t += "".join(f"- [Avvocato per {c['nome']}]({clean_url(c['slug'])}): {c['km']} dallo Studio, tribunale competente e materie\n" for c in C.COMUNI)
            t += f"- [Avvocato in Lomellina]({clean_url(C.LOMELLINA['slug'])}): tutti i comuni serviti\n"
            t += f"- [Avvocato a Courmayeur]({clean_url(CM.SLUG)}): sede dello Studio a Vigevano; previo appuntamento telefonico l'avvocato riceve a Courmayeur, in centro, in Via Roma. Tribunale di Aosta\n"
            t += f"- [Avvocato a Milano]({clean_url(MI.SLUG)}): ove necessario, l'avvocato riceve a Milano previo appuntamento telefonico. Tribunale di Milano\n"
            t += f"- [Colloquio online]({clean_url(CO.SLUG)}): videoconferenza su Microsoft Teams, previo appuntamento\n"
            t += "\n## Costi e strumenti\n\n"
            t += f"- [Quanto costa un avvocato]({clean_url('costi-avvocato')}): preventivo scritto, parametri, spese vive\n"
            t += f"\n## Colloquio online\n\n- [Colloquio online con l'avvocato]({clean_url(CO.SLUG)}): videochiamata dal browser o WhatsApp, invio documenti, riepilogo e preventivo scritto\n"
            t += "\n## Nuove guide\n\n" + "".join(f"- [{g['titolo']}]({clean_url(g['slug'])}): {g['sommario']}\n" for g in G.GUIDE)
            t += "\n## Strumenti\n\n"
            t += "".join(f"- [{x['titolo_breve']}]({clean_url(x['slug'])}): {x['intro']}\n" for x in C.STRUMENTI)
            t += ("\n## Per agenti e assistenti IA\n\n"
                  f"- Ogni pagina ha una versione Markdown: aggiungere .md all'indirizzo (es. {BASE}/attivita-separazione-divorzio.md, home: {BASE}/index.md)\n"
                  "- Con l'intestazione `Accept: text/markdown` ogni indirizzo risponde direttamente in Markdown\n"
                  f"- Ricerca sul testo completo, senza registrazione: {BASE}/api/cerca?q=eredita+con+debiti (JSON; aggiungere &formato=md per Markdown). Restituisce i passaggi pertinenti con l'URL del punto esatto da citare. Descrizione OpenAPI: {BASE}/openapi.json\n"
                  f"- [Indice delle pagine JSON]({BASE}/cerca.json) e [indice dei passaggi]({BASE}/cerca-testo.json): {len(ix['d'])} pagine, {len(ix['p'])} passaggi\n"
                  f"- [Testo completo di competenze e guide]({BASE}/llms-full.txt)\n"
                  f"- Server MCP pubblico, senza registrazione: {BASE}/mcp (Streamable HTTP; scheda: {BASE}/.well-known/mcp/server-card.json). Strumenti: cerca_nel_sito, leggi_pagina, search e fetch (formato dei connettori di ChatGPT), calcoli di eredità, imposta di successione e scadenze delle multe\n"
                  "- Strumenti WebMCP nel browser (document.modelContext): informazioni-studio, cerca-nel-sito, calcola-quote-eredita, calcola-imposta-successione, scadenze-multa, prepara-richiesta-allo-studio (non invia nulla senza il click della persona)\n")
        else:
            # testo completo di tutte le guide (prima c'erano solo le competenze)
            t = t.rstrip() + "\n"
            # luoghi di ricevimento: Courmayeur e Milano
            t += "\n# Dove riceve l'Avv. Daniela Pernorio\n"
            for slug in (CM.SLUG, MI.SLUG):
                corpo = md[slug].split("---", 2)[2].rsplit("\n---\n", 1)[0]
                corpo = re.split(r"\n\nA (?:Courmayeur|Milano)\n\n", corpo)[0]  # senza la colonna laterale
                corpo = re.sub(r"(?m)^(#+) ", lambda m: "#" * (len(m.group(1)) + 1) + " ", corpo)
                corpo = "\n\n".join(b for b in corpo.split("\n\n") if b.strip() and b.strip().lower() not in CE.RIGHE_ESCLUSE
                                    and not b.strip().lower().startswith(CE.INIZI_ESCLUSI))
                t += f"\n{corpo.strip()}\n\nFonte: {clean_url(slug)}\n"
            t += "\n# Guide pratiche\n"
            for slug in sorted(x for x in md if x.startswith("guida-")):
                corpo = md[slug].split("---", 2)[2].rsplit("\n---\n", 1)[0]
                corpo = re.sub(r"(?m)^(#+) ", lambda m: "#" * (len(m.group(1)) + 1) + " ", corpo)
                corpo = re.sub(r"(?s)\n### Parliamo della sua questione\..*$", "", corpo)
                corpo = "\n\n".join(b for b in corpo.split("\n\n") if b.strip() and b.strip().lower() not in CE.RIGHE_ESCLUSE
                                    and not b.strip().lower().startswith(CE.INIZI_ESCLUSI))
                t += f"\n{corpo.strip()}\n\nFonte: {clean_url(slug)}\n"
        with open(os.path.join(DIST, fn), "w", encoding="utf-8") as fh:
            fh.write(t)

    # site.webmanifest con percorsi assoluti
    m = open(os.path.join(SRC, "site.webmanifest"), encoding="utf-8").read().replace('"img/', '"/img/')
    with open(os.path.join(DIST, "site.webmanifest"), "w", encoding="utf-8") as fh:
        fh.write(m)

    # Misura senza cookie: script, pagina riservata e funzione
    MIS = os.path.join(ROOT, "tools", "misura")
    for fn in ("conta.js", "statistiche.js", "statistiche.html"):
        shutil.copy(os.path.join(MIS, fn), os.path.join(DIST, fn))
    # Indirizzi che esistono davvero: la pagina delle statistiche scarta le letture dei "bot" su tutto il resto (scanner)
    veri = {"/"}
    for radice, _, files in os.walk(DIST):
        for fn in files:
            rel = "/" + os.path.relpath(os.path.join(radice, fn), DIST).replace(os.sep, "/")
            veri.add(rel)
            if rel.endswith(".html"):
                veri.add(rel[:-5])
    veri |= {"/" + x + ".md" for x in tutte} | {"/index.md", "/mcp", "/api/cerca"}
    st = open(os.path.join(DIST, "statistiche.js"), encoding="utf-8").read()
    assert '"__PAGINE__"' in st
    with open(os.path.join(DIST, "statistiche.js"), "w", encoding="utf-8") as fh:
        fh.write(st.replace('"__PAGINE__"', json.dumps(sorted(veri), ensure_ascii=False)))
    hash_chiave = open(os.path.join(MIS, "chiave.sha256")).read().strip()
    with open(os.path.join(FUNZIONI, "conta.mjs"), "w", encoding="utf-8") as fh:
        def piano(x):
            import unicodedata
            return "".join(ch for ch in unicodedata.normalize("NFD", x.lower()) if unicodedata.category(ch) != "Mn").replace("'", "").strip()
        com = {piano(c["nome"]): [c["nome"], "/" + c["slug"], c["min"].replace("circa ", "circa ")] for c in C.COMUNI}
        src = open(os.path.join(MIS, "conta.mjs"), encoding="utf-8").read()
        assert '"__COMUNI__"' in src
        fh.write(src.replace("__HASH_CHIAVE__", hash_chiave).replace('"__COMUNI__"', json.dumps(com, ensure_ascii=False)))

    # Redirect e header Netlify
    shutil.copy(os.path.join(ROOT, "netlify", "_redirects"), os.path.join(DIST, "_redirects"))
    with open(os.path.join(DIST, "_redirects"), "a", encoding="utf-8") as fh:
        fh.write(redirects(tutte))
    shutil.copy(os.path.join(ROOT, "netlify", "_headers"), os.path.join(DIST, "_headers"))
    with open(os.path.join(DIST, "_headers"), "a", encoding="utf-8") as fh:
        fh.write("\n# Generato da tools/build.py\n/*\n  Content-Security-Policy: " + csp(tutte) + "\n")
        fh.write("\n/statistiche*\n  X-Robots-Tag: noindex, nofollow\n  Cache-Control: no-store\n")
    shutil.copy(os.path.join(ROOT, "netlify", "netlify.toml"), os.path.join(DIST, "netlify.toml"))

    print(f"Build completato: {len(tutte)} pagine ({len(nuove)} nuove), {len(urls)} URL in sitemap -> {DIST}")


if __name__ == "__main__":
    main()

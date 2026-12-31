"""Rifiniture SEO del 31/12/2026: sintesi iniziali, 'Altre guide' pertinenti, pagina Domiciliazioni, titoli senza anno."""
import html
import re

_A = '<article class="card panel article rv">'

SINTESI = {
    "guida-affidamento-figli-condiviso-esclusivo": "dopo la separazione la regola è l'<strong>affidamento condiviso</strong>: entrambi i genitori decidono insieme su scuola, salute ed educazione, anche se i figli vivono soprattutto con uno dei due. L'<strong>affidamento esclusivo</strong> è un'eccezione, prevista quando quello condiviso è contrario all'interesse del minore. Le regole sono le stesse per i genitori non sposati.",
    "guida-negoziazione-assistita-o-mediazione": "nella <strong>negoziazione assistita</strong> trattano gli avvocati delle parti; nella <strong>mediazione</strong> c'è anche un mediatore neutrale. Spesso è la legge a stabilire quale tentare prima della causa: la mediazione, ad esempio, per condominio, affitti, eredità e contratti bancari; la negoziazione per gli incidenti stradali e per molte richieste di pagamento fino a 50.000 euro.",
    "guida-scioglimento-unione-civile": "per sciogliere un'unione civile <strong>non serve la separazione</strong>. Basta una dichiarazione all'ufficiale di stato civile, anche di una sola delle parti; dopo <strong>tre mesi</strong> si può chiedere lo scioglimento in Comune, con la negoziazione assistita o in Tribunale.",
    "guida-separazione-divorzio-unica-domanda": "separazione e divorzio si possono chiedere <strong>con un solo atto</strong>, anche se i coniugi sono d'accordo. Il divorzio non è però immediato: servono la separazione definitiva e il decorso di <strong>sei mesi</strong> se consensuale, <strong>dodici</strong> se giudiziale.",
    "guida-successioni-autoliquidazione-imposta": "per le successioni aperte dal <strong>1° gennaio 2025</strong> sono gli eredi a calcolare e versare l'imposta di successione, senza attendere l'avviso dell'Agenzia delle Entrate. La dichiarazione va presentata di regola entro <strong>12 mesi</strong> dal decesso.",
}

ALTRE = {
    "guida-affidamento-figli-condiviso-esclusivo": ["guida-mantenimento-non-pagato", "guida-fine-convivenza-diritti", "guida-divorzio-tempi", "guida-costo-separazione-consensuale", "strumento-checklist-separazione"],
    "guida-amministrazione-di-sostegno": ["guida-testamento-olografo", "guida-erede-non-vuole-vendere", "guida-eredita-con-debiti", "guida-successioni-autoliquidazione-imposta", "strumento-calcolo-quote-eredita"],
    "guida-multa-autovelox-2026": ["strumento-scadenze-multa", "guida-incidente-stradale-cosa-fare", "guida-neve-dal-tetto-danni", "guida-incidente-sci-chi-paga"],
    "guida-negoziazione-assistita-o-mediazione": ["guida-impugnare-delibera-condominiale", "guida-incidente-stradale-cosa-fare", "guida-erede-non-vuole-vendere", "guida-sfratto-per-morosita", "guida-usucapione-quando-si-diventa-proprietari", "costi-avvocato"],
    "guida-saldo-e-stralcio-banche-finanziarie": ["guida-sovraindebitamento-come-uscirne", "guida-decreto-ingiuntivo-cosa-fare", "guida-pignoramento-stipendio-pensione", "guida-eredita-con-debiti", "guida-prestito-tra-privati"],
    "guida-scioglimento-unione-civile": ["guida-contratto-di-convivenza", "guida-casa-familiare-separazione", "guida-costo-separazione-consensuale", "guida-testamento-olografo", "guida-negoziazione-assistita-o-mediazione"],
    "guida-separazione-divorzio-unica-domanda": ["guida-costo-separazione-consensuale", "guida-divorzio-tempi", "guida-casa-familiare-separazione", "guida-mantenimento-non-pagato", "guida-assegno-mantenimento-figli", "guida-mantenimento-figli-maggiorenni"],
    "guida-sfratto-per-morosita": ["guida-diritti-inquilino", "guida-deposito-cauzionale-affitto", "guida-decreto-ingiuntivo-cosa-fare", "guida-affitti-brevi-regole", "guida-impugnare-delibera-condominiale"],
    "guida-successioni-autoliquidazione-imposta": ["strumento-calcolo-imposta-successione", "guida-testamento-olografo", "guida-erede-non-vuole-vendere", "guida-eredita-con-debiti", "guida-amministrazione-di-sostegno", "guida-usucapione-quando-si-diventa-proprietari", "strumento-calcolo-quote-eredita"],
    "guida-usucapione-quando-si-diventa-proprietari": ["guida-erede-non-vuole-vendere", "guida-impugnare-delibera-condominiale", "guida-testamento-olografo", "guida-seconda-casa-montagna-condominio", "guida-negoziazione-assistita-o-mediazione"],
}

VECCHIO_MULTA = "Multa da autovelox nel 2026: quando il ricorso ha senso"
NUOVO_MULTA = "Multa da autovelox non omologato: quando il ricorso ha senso"

DOM_TITLE = "Domiciliazioni Tribunale di Pavia · Studio Pernorio, Vigevano"
DOM_DESC = "Domiciliazioni e sostituzioni d'udienza per colleghi presso i Tribunali di Pavia, Milano e Novara e il Giudice di Pace di Vigevano. Verbale via PEC."
DOM_FAQ = [
    ("In quali uffici giudiziari lo Studio offre domiciliazioni?", "Presso i Tribunali di Pavia, Milano e Novara e presso il Giudice di Pace di Vigevano."),
    ("Esiste ancora il Tribunale di Vigevano?", "No. Dal 2013 il suo circondario è compreso in quello del Tribunale di Pavia, dove si svolgono le cause di Vigevano e della Lomellina."),
    ("Quanto preavviso serve per una sostituzione d'udienza?", "Conviene scrivere appena nota la data. Per le udienze ravvicinate è preferibile telefonare, per verificare subito la disponibilità."),
]
DOM_CORPO = """<section class="sect"><div class="wrap"><article class="card panel article rv">
<p><strong>In sintesi:</strong> l'Avv. Daniela Pernorio, iscritta all'Ordine degli Avvocati di Pavia, assiste i colleghi di altri fori con domiciliazioni, sostituzioni d'udienza e adempimenti presso gli uffici giudiziari di <strong>Pavia, Milano, Novara e Vigevano</strong>. Il resoconto è inviato il giorno stesso dell'udienza e la copia del verbale via PEC.</p>
<h2>Attività svolte</h2>
<ul>
<li>Domiciliazione per cause pendenti presso il Tribunale di Pavia.</li>
<li>Sostituzione in udienza con delega scritta del difensore.</li>
<li>Accesso in cancelleria e ritiro di copie.</li>
<li>Notifiche e adempimenti presso l'UNEP.</li>
<li>Udienze e adempimenti presso il Giudice di Pace.</li>
</ul>
<h2>Gli uffici di riferimento</h2>
<p>Dal 2013 il circondario del <strong>Tribunale di Pavia</strong> comprende anche quello del soppresso Tribunale di Vigevano: Vigevano, la Lomellina e parte dell'Abbiatense. A Vigevano ha sede il <strong>Giudice di Pace</strong>. Lo Studio si trova in Via Egidio Sacchetti 14.</p>
<h2>Come conferire l'incarico</h2>
<ol>
<li>Inviare una richiesta con ufficio, numero di ruolo, giudice, data e ora dell'udienza.</li>
<li>Lo Studio conferma la disponibilità e il compenso, concordato in anticipo.</li>
<li>Trasmettere la delega, le istruzioni scritte e gli atti rilevanti.</li>
<li>Ricevere il resoconto il giorno stesso e la copia del verbale via PEC.</li>
</ol>
<p>Per approfondire: <a href='/guida-domiciliazioni-tribunale-pavia'>come funzionano le domiciliazioni presso il Tribunale di Pavia</a>. Per un incarico: telefono <a href="tel:+390381386276">0381 386276</a>, <a href="mailto:daniela.pernorio@gmail.com">email</a> o <a href='/contatti'>modulo di contatto</a>.</p>
</article>__FAQ__</div></section>"""


def applica(s, slug, correlate, titoli, faq_html, ld):
    if slug in SINTESI and _A in s:
        s = s.replace(_A, _A + "<p><strong>In sintesi:</strong> " + SINTESI[slug] + "</p>", 1)
    if slug in ALTRE:
        gia = {b for b, _ in correlate.get(slug, [])}
        chips = "".join(f"<a class='chip' href='/{b}'>{html.escape(titoli[b], quote=False)}</a>" for b in ALTRE[slug] if b not in gia)
        s, n = re.subn(r'(<span class="label">Altre guide</span><div class="chips"[^>]*>).*?</div>', lambda m: m.group(1) + chips + "</div>", s, count=1, flags=re.S)
        assert n == 1, slug
    if slug == "domiciliazioni":
        s = s.replace("<h1>Domiciliazioni</h1>", "<h1>Domiciliazioni presso il Tribunale di Pavia</h1>", 1)
        s = s.replace("</main>", DOM_CORPO.replace("__FAQ__", faq_html(DOM_FAQ)) + ld(DOM_FAQ) + "</main>", 1)
    return s

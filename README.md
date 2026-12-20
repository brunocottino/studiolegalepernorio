# Sito Studio Legale Pernorio

Sorgente del sito https://studiolegalepernorio.com (Netlify, progetto `studiolegalepernorio`).

- `src/`: pagine originali, importate dal deploy del 29/10/2026
- `static/fonts/`: font ospitati in locale (prima venivano caricati da Google Fonts)
- `tools/contenuti.py`: testi delle pagine nuove (comuni, costi, gratuito patrocinio, strumenti)
- `tools/build.py`: applica le correzioni SEO e genera il sito in `dist/`
- `tools/agenti.py`: strumenti WebMCP, versioni Markdown, grafo delle entità, robots.txt per gli assistenti IA
- `tools/cerca.py`: ricerca sul testo completo, uguale per persone e IA. Indice dei passaggi (`/cerca-testo.json`), motore (`/cerca.js`), pagina `/cerca`, API `/api/cerca?q=` (funzione `functions/cerca.mjs`, generata), `openapi.json`, `opensearch.xml`. Sinonimi del linguaggio comune in `SINONIMI`
- `tools/prova_cerca.mjs`: 30 domande da cliente con la pagina attesa (`node tools/prova_cerca.mjs -v`); la lancia anche l'audit
- `netlify/edge-functions/markdown.js`: chi chiede una pagina con `Accept: text/markdown` riceve la versione Markdown
- `tools/audit.py`: audit SEO, GEO e agenti IA di `dist/`, scrive `AUDIT.md` (lanciarlo dopo ogni build)
- `tools/indexnow.py`: avvisa Bing e IndexNow degli URL, solo dopo la pubblicazione
- `tools/fonti.py`: fonti normative delle guide con link Normattiva (`python3 tools/fonti.py --verifica` controlla i link)
- `tools/visibilita_ia.py`: misura se ChatGPT, Gemini, Perplexity e Claude citano lo Studio (servono le chiavi API)
- `functions/mcp.mjs`: server MCP generato dalla build (non modificarlo a mano)
- `tools/immagini_og.mjs`: immagini di anteprima 1200x630 per ogni pagina (`node tools/immagini_og.mjs` dopo la build, scrive `static/og/`)
- `tools/social.mjs`: caroselli Instagram e piano editoriale (`social/`)
- `tools/ricerche.py`: sezioni, FAQ e title scritti sulle ricerche reali di Search Console; testi del riquadro "Il suo caso" nelle guide
- `tools/territorio.py`: comuni entro 22 km (distanze verificate, tribunale), situazioni della home, contenuto locale delle pagine per materia (dove si svolge la pratica per chi vive a Vigevano e in Lomellina), collegamenti guide ↔ materie e messaggi WhatsApp per pagina. Testi da far rileggere all'avvocata
- `tools/misura/`: misura senza cookie (provenienza delle visite, clic su Chiama/WhatsApp, visite dalle IA, regione di chi visita, pagina d'ingresso di chi contatta). Script `conta.js`, funzione `/api/conta` e `/api/statistiche` (Netlify Blobs), pagina riservata `/statistiche#k=CHIAVE`. In `chiave.sha256` c'è solo l'impronta della chiave, non la chiave
- `netlify/edge-functions/bot-ia.js`: conta le letture dei bot delle IA (gira solo per i loro user-agent)
- `dati/`: misure di visibilità nelle IA
- `ELENCHI.md`: dati identici da usare su Google, Bing, Apple, OpenStreetMap e negli elenchi
- `netlify/`: `_redirects` e `_headers`
- `RICERCA-STRUMENTI.md`: ricerca sugli strumenti open source e prossimi passi

## Build e pubblicazione

```
npm install                     # una volta: dipendenze delle funzioni (@netlify/blobs)
python3 tools/build.py          # genera dist/ e functions/
python3 tools/audit.py          # controlla dist/ e scrive AUDIT.md
netlify deploy --prod           # dalla radice: usa netlify.toml (dist, functions, edge functions). Il trascinamento di dist/ pubblica solo il sito, senza /mcp né misura
python3 tools/indexnow.py       # dopo la pubblicazione
```

Le modifiche future vanno fatte qui, in `src/` o `tools/`, e poi ricostruite: un deploy fatto da un'altra copia del sito cancellerebbe queste migliorie.

## Courmayeur (dicembre 2026)

`tools/courmayeur.py`: l'avvocato riceve anche a Courmayeur, su appuntamento, nel centro del paese (nessun indirizzo pubblicato).
Pagina `/avvocato-courmayeur`, sede nei dati strutturati (`#sede-courmayeur`, centro del paese, CAP 11013, senza via),
richiami discreti (riquadro "Dove riceviamo", piè di pagina, Studio, Contatti, una riga in fondo alla home), scelta del luogo nel modulo contatti,
tre guide (incidenti sulle piste, affitti brevi, lavoro stagionale). Misura: fascia "Zona Courmayeur" (Valle d'Aosta o entro 40 km),
messaggio dedicato in pagina e riquadri nelle statistiche.

## SEO tecnica per Courmayeur e Milano (dicembre 2026)

Titoli e descrizioni mirati ("avvocato a Courmayeur", "avvocato civilista a Milano"); percorso Home > Contatti > città;
dati strutturati dei due luoghi con città collegate a Wikipedia, catalogo dei servizi, mappa (Courmayeur, Via Roma), e-mail;
pagina Contatti con i tre luoghi come entità principali; servizi delle materie con area e canali anche a Milano e, per le materie
di Courmayeur, a Courmayeur; meta geografici; immagini di anteprima (`SOLO_MANCANTI=1 node tools/immagini_og.mjs`);
priorità 0.9 nella sitemap; testo completo dei due luoghi in llms-full.txt; robots con anteprime grandi.

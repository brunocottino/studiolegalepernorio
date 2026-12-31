# Ricerca: strumenti nuovi per farsi trovare (novembre 2026)

Obiettivo: lo Studio deve essere trovato per primo da chi cerca su Google e da chi chiede a ChatGPT, Gemini, Claude, Perplexity o Copilot. Ho cercato su GitHub i progetti più attivi, non solo di studi legali, ne ho studiato il codice e ho portato nel sito le idee migliori. Niente è stato pubblicato su Netlify.

## Cosa ho trovato su GitHub

| Progetto | Cosa fa | Cosa ne abbiamo preso |
|---|---|---|
| webmachinelearning/webmcp (W3C, circa 4.900 stelle) | Standard per far usare il sito agli assistenti IA nel browser. È attivo in Chrome 149 ed Edge 150 (in prova), in ChatGPT Desktop e in Brave. | 5 strumenti che l'assistente può usare sul nostro sito. Nessuno studio legale italiano lo usa ancora. |
| squirrelscan/squirrelscan | Audit con oltre 300 regole, tra cui quelle sulla leggibilità del sito da parte degli agenti IA | Pagine anche in Markdown, un'unica identità dello Studio nei dati strutturati, Content-Signal in robots.txt, controllo del peso in token |
| Auriti-Labs/geo-optimizer-skill | Misura da 0 a 100 quanto un sito viene citato da ChatGPT, Perplexity e Gemini | Elenco aggiornato dei bot IA (27), controlli sulla preparazione per gli AI Overviews di Google e per WebMCP |
| AgriciDaniel/claude-seo (circa 27.000 stelle) | Audit SEO completo, con una parte di SEO locale | "Swap test" contro le pagine dei comuni troppo simili, che Google penalizza; controllo che nome, indirizzo e telefono siano uguali ovunque |
| yaojingang/GEOInflow, elmohq/elmo, GetCito | Monitorano le visite dei bot IA e le citazioni nelle risposte delle IA | Prossimo passo, servono chiavi o un server (vedi sotto) |
| avalonreset/legends-geogrid, local-falcon/mcp | Mostrano la posizione su Google Maps strada per strada (geo-grid) | Prossimo passo, serve una chiave Google |
| nlweb-ai/NLWeb (Microsoft) | Fa rispondere il sito alle domande in linguaggio naturale | Valutato. Per ora basta WebMCP con l'indice di ricerca. |

Installare pacchetti esterni in questa sessione era bloccato dai permessi. Così ho letto il codice e le regole di questi strumenti e le ho riscritte in `tools/audit.py`, che giro io a ogni modifica.

## Cosa è stato aggiunto al sito

1. **Strumenti per gli assistenti IA (WebMCP)**, nel file `/agenti.js` caricato su tutte le pagine. Un assistente che sta guardando il sito può:
   - `informazioni-studio`: leggere indirizzo, telefono, orari, materie, comuni serviti e tribunali;
   - `cerca-nel-sito`: cercare tra guide, competenze, comuni e strumenti;
   - `calcola-quote-eredita`: calcolare le quote di eredità senza testamento;
   - `scadenze-multa`: calcolare le scadenze di una multa;
   - `prepara-richiesta-allo-studio`: precompilare il modulo contatti. Non invia mai nulla da solo: la persona rilegge, accetta la privacy e preme Invia.

   Anche il modulo contatti ha gli attributi WebMCP (`toolname`, `toolparamdescription`), senza invio automatico. È stato provato in Chromium simulando l'agente: tutti e 5 gli strumenti rispondono, il modulo si precompila e non ci sono errori. Sui browser senza WebMCP lo script non fa nulla.
2. **Versione Markdown di ogni pagina** (66 file, ad esempio `/attivita-separazione-divorzio.md` e `/index.md`). Ognuna è segnalata nella pagina con `<link rel="alternate" type="text/markdown">`. Gli assistenti leggono il testo pulito, senza grafica, e costa loro molti meno token. Sono `noindex` per Google, quindi non creano doppioni.
3. **Un'unica identità dello Studio**: ogni pagina ha un nodo WebPage collegato a `#studio`, `#sito` e, nelle guide e nelle materie, a `#avvocato` come autore e revisore, con la data di revisione. Ognuna delle 18 materie ha anche un nodo `Service`, con i comuni serviti e i due canali, in Studio e online. Ora Google e le IA vedono un solo Studio con una sola avvocata su 66 pagine.
4. **robots.txt con Content-Signal**: permesso esplicito per la ricerca, per le risposte IA e per l'addestramento, con 18 bot elencati. Per impedire l'addestramento basta mettere `ai-train=no` in `tools/agenti.py`.
5. **`/cerca.json`**: indice di tutte le pagine, usato da WebMCP e leggibile dagli agenti.
6. **llms.txt** con una nuova sezione dedicata agli agenti.
7. **Description riscritte** per `attivita` e `domiciliazioni`, prima troppo corte.
8. **`tools/indexnow.py`**: avvisa subito Bing di ogni pagina nuova. Bing alimenta anche Copilot e la ricerca di ChatGPT. Va lanciato solo dopo la pubblicazione.

## Risultato dell'audit (`tools/audit.py`, vedi AUDIT.md)

- 0 errori.
- Prima delle modifiche: nessuna versione Markdown, nessuno strumento WebMCP, niente Content-Signal e l'identità dello Studio presente su 1 pagina sola.
- Dopo: `#studio` e `#sito` collegati in 66 pagine su 66, `#avvocato` in 46.
- Pagine dei comuni: la somiglianza massima è del 38%, sotto la soglia di rischio del 50%. Non sono pagine fotocopia.
- Avvisi rimasti: molti title delle guide superano i 65 caratteri. Non è un errore (Google li taglia in anteprima), ma vanno accorciati a mano, uno per uno, perché sono testi che vanno scelti con cura.

## Prossimi passi (servono account o chiavi, che li forniate voi)

1. **Bing Places e Bing Webmaster Tools**: Bing alimenta ChatGPT e Copilot. Rivendicare la scheda, poi lanciare `tools/indexnow.py` dopo ogni pubblicazione.
2. **Monitorare le citazioni nelle IA** (sul modello di elmo e GetCito): ogni settimana si fanno le stesse 30 domande ("avvocato separazione Vigevano", "chi segue successioni in Lomellina"...) a ChatGPT, Gemini, Perplexity e Claude e si registra se lo Studio viene citato. Servono le chiavi API di quei servizi. Posso farlo girare io con una routine settimanale.
3. **Geo-grid su Google Maps** (sul modello di legends-geogrid): la posizione dello Studio per "avvocato" in una griglia di punti tra Vigevano, Mortara e Abbiategrasso. Serve una chiave Google Places.
4. **Log dei bot IA** (sul modello di GEOInflow): una piccola Edge Function su Netlify che conta quali bot IA leggono quali pagine. Va decisa insieme perché aggiunge codice lato server.
5. **Espansione su più sedi**: la struttura è pronta. Ogni sede nuova avrà un nodo `LegalService` con il proprio `@id` (es. `/#sede-pavia`), collegato a `#studio` con `parentOrganization`, una sua pagina `/sede-<città>` e una sua scheda Google. Il codice va scritto quando ci sarà l'indirizzo vero: inventare sedi è vietato da Google e dal codice deontologico.

Limite deontologico sempre valido: i testi restano informativi (art. 17 e 35 del Codice deontologico forense). Niente "primo studio d'Italia" sul sito, nemmeno negli strumenti per le IA: l'obiettivo si raggiunge con i fatti, non con lo slogan.

---

# Seconda ricerca, più a fondo (6 novembre 2026)

## Cosa dicono i dati più recenti

- **Studio di Yext** su 6,8 milioni di citazioni in ChatGPT, Gemini e Perplexity: il 44% viene dai siti delle aziende e il 42% dalle schede e dagli elenchi delle attività. Gli elenchi pesano quasi quanto il sito.
- **Sterling Sky** (giugno 2026): i risultati locali dati dalle IA mostrano molte meno attività rispetto ai 3 risultati della mappa di Google (5.943 contro 18.330 in 322 mercati). Chi entra lo fa a spese degli altri.
- **Princeton (KDD 2024)**: citare fonti precise, dati con la loro provenienza e citazioni di esperti aumenta la probabilità di essere ripresi dai motori IA.
- **Varietà tra motori**: ogni IA cita fonti diverse per la stessa domanda, quindi la visibilità va misurata motore per motore.
- **Mappe di ChatGPT**: usano Mapbox, che si basa su OpenStreetMap, e i risultati locali vengono anche da Bing.

## Cosa è stato aggiunto

1. **Fonti normative su tutte le 25 guide**: 70 riferimenti con link permanenti a Normattiva (URN:NIR ufficiali; i 15 atti sono stati controllati uno per uno con `tools/fonti.py --verifica`). Ogni fonte compare anche nei dati strutturati dell'articolo (`citation` di tipo `Legislation`). Nessuno studio della zona lo fa.
2. **Server MCP dello Studio** su `/mcp`, con la scheda di scoperta in `/.well-known/mcp/server-card.json`. Chiunque può aggiungere lo Studio come connettore in ChatGPT, Claude e negli altri programmi MCP, senza registrazione. Ha 6 strumenti di sola lettura: informazioni sullo Studio, ricerca nel sito, lettura di una pagina, quote di eredità, imposta di successione, scadenze di una multa. È stato provato con tutte le chiamate del protocollo. Va pubblicato con `--functions functions`.
3. **Nuovo strumento: calcolo dell'imposta di successione**, con franchigie, aliquote del 4, 6 e 8%, imposte ipotecaria e catastale e agevolazione prima casa (D.Lgs. 346/1990). È una ricerca molto frequente e attira link. È disponibile anche come strumento WebMCP e MCP.
4. **Guide correlate** in fondo a ogni guida, scelte in base al contenuto: le guide con un solo link in entrata sono scese da 6 a 1.
5. **Navigazione istantanea** (Speculation Rules): Chrome ed Edge precaricano la pagina quando il dito si avvicina al link. Migliora i Core Web Vitals.
6. **`ELENCHI.md`**: dati identici per Google, Bing Places, Apple Business Connect, OpenStreetMap (tag pronti), Pagine Gialle, Yelp, Foursquare e gli elenchi forensi.
7. **`tools/visibilita_ia.py`**: 15 domande da cliente poste a Gemini, ChatGPT, Perplexity e Claude con la ricerca web attiva, senza mai nominare lo Studio. Conta quante volte lo Studio viene citato e salva lo storico. Le chiamate alle API non sono ancora state provate: mancano le chiavi.

## Scartato, e perché

- **Pagine "servizio + comune" a tappeto** (es. 18 materie × 7 comuni): Google le tratta come pagine doorway. Le pagine dei comuni attuali sono diverse tra loro al 62% o più, e così devono restare.
- **Valutazioni a stelle nei dati strutturati**: Google non le mostra per le recensioni pubblicate dall'attività stessa e può penalizzarle.
- **Wikidata**: lo Studio non ha ancora fonti indipendenti che lo rendano rilevante. Rischio di cancellazione.
- **Risposte con IA sul sito (NLWeb, endpoint /ask)**: servirebbe un modello IA a pagamento e c'è il rischio di risposte legali sbagliate a nome dello Studio. MCP e WebMCP danno dati e calcoli certi, lasciando l'interpretazione all'assistente di chi chiede.

## Fonti della ricerca

- https://arxiv.org/pdf/2606.20065 (GEO at Scale)
- https://arxiv.org/pdf/2605.25517 (What Gets Cited)
- https://arxiv.org/pdf/2607.14035 (rassegna GEO 2023-2026)
- https://metavert.io/industry/generative-engine-optimization-for-local-businesses
- https://github.com/modelcontextprotocol/modelcontextprotocol/issues/1649 (MCP Server Cards)
- https://bndy.org/posts/chatgpt-attribution-mapbox-openstreetmap/
- https://www.normattiva.it/staticPage/utilita (link URN)
- https://github.com/Sanrovax/ai-visibility-checker

---

# Terzo giro: lavoro fatto in autonomia (6 novembre 2026)

- **Misura della visibilità** nella ricerca web di Claude, con domande da cliente: per le domande generiche lo Studio non compare, compaiono gli elenchi (Dequo, Virgilio, Lawzana). Dettagli in `dati/visibilita-2026-11-06.md`. Lawzana ha dati sbagliati. Le chiavi API per misurare ChatGPT e Gemini non sono state fornite.
- **IndexNow inviato** per le 66 pagine già online (risposta 200): Bing, Yandex, Seznam e Naver sono avvisati. Nessuna pubblicazione di contenuti nuovi.
- **Immagini di anteprima per ogni pagina** (67, 1200x630) in `static/og/`, collegate con og:image e twitter:image e nel nodo `primaryImageOfPage`. Quando un link viene condiviso su WhatsApp, Facebook o LinkedIn mostra il titolo della pagina e il volto dell'avvocata, non più la stessa immagine per tutte.
- **14 caroselli Instagram** (5 immagini ciascuno, 4:5) dalle guide, con didascalie, hashtag e post per la scheda Google in `social/PIANO-SOCIAL.md`. Calendario settimanale dal 9 novembre 2026.
- **Content-Security-Policy rigorosa**, generata a ogni build con le impronte dei 7 script interni e senza `unsafe-inline` per gli script. Provata su tutte le 69 pagine: 0 violazioni, tutti gli strumenti funzionano.
- **Prestazioni** misurate su un telefono simulato con CPU rallentata 4 volte: LCP 0,56-0,70 secondi e CLS 0 su home, guide, competenze, comuni e contatti (la soglia "buono" di Google è 2,5 secondi).

## Cosa non ho potuto fare, e perché

- **Google Business Profile, Bing Places, Apple Business Connect, Dequo, Lawzana, Italiaonline, OpenStreetMap**: servono un account intestato allo Studio e, per Google, Bing e Apple, una verifica del titolare (cartolina, telefono o video). Non posso creare account o fare verifiche a nome dell'avvocata. Tutto il testo da copiare è in `ELENCHI.md`.
- **Email sul dominio**: serve un servizio di posta (es. Google Workspace o Zoho) e la modifica del DNS, che è un'azione sul sito pubblicato.
- **Lettura diretta delle schede Virgilio, Pagine Bianche e Lawzana**: quei siti bloccano la lettura automatica.

---

# Pubblicazione (6 novembre 2026)

Rifiniture finali: title entro 65 caratteri su tutte le pagine (la firma si accorcia, il tema resta), descrizioni riscritte per home, diritto di famiglia, guide, cookie e privacy, e un paragrafo nell'informativa privacy su calcolatori, server MCP e WebMCP. Audit: 0 errori, 0 avvisi.

Pubblicato in produzione su studiolegalepernorio.com (deploy 6aeddf8453f260ed4f941a16), con il sito e la funzione `/mcp`. Controlli sul sito vero:
- tutte le pagine, le versioni `.md`, `cerca.json`, `agenti.js`, la scheda MCP e le immagini di anteprima rispondono 200;
- CSP e HSTS sono attivi, i file `.md` sono `noindex`;
- il server MCP risponde a initialize, cerca_nel_sito e leggi_pagina;
- nessun errore JavaScript o CSP in un browser reale su 10 pagine chiave;
- Netlify rileva entrambi i moduli (contatti e colloquio online);
- IndexNow ha ricevuto i 67 URL.

---

# Ricerca sul testo completo, per persone e per IA (12 novembre 2026)

Niente è stato pubblicato su Netlify: le modifiche sono su GitHub, nel ramo di lavoro.

## Il problema

- Sul sito non c'era una ricerca per le persone.
- La ricerca usata dalle IA (server MCP e WebMCP) guardava solo titolo e descrizione delle pagine. "Alimenti", "padrone di casa" o "caparra" non trovavano nulla, perché le guide dicono "mantenimento", "locatore" e "deposito cauzionale".
- `llms-full.txt` conteneva le 18 competenze ma nessuna delle 25 guide.

## Cosa è stato fatto

1. **Un solo motore di ricerca** (`tools/cerca.py`) sul testo completo: 67 pagine divise in 510 passaggi (ogni sezione e ogni domanda frequente è un risultato a sé). Usa BM25, le radici delle parole italiane e 34 gruppi di sinonimi tra linguaggio comune e termini giuridici. Ogni risultato porta al paragrafo esatto (ogni h2 ora ha un suo indirizzo, es. `/guida-assegno-mantenimento-figli#figli-maggiorenni`).
2. **Pagina `/cerca`** per le persone: risultati mentre si scrive, parole evidenziate, ricerche frequenti. Se non trova nulla propone di chiamare o scrivere. Lente nell'intestazione, voce nel menu del telefono e nel piè di pagina, casella nelle pagine Guide, Domande e 404. La ricerca gira nel browser: le parole cercate non vengono inviate né registrate.
3. **API pubblica `/api/cerca?q=...`** per gli assistenti IA: restituisce i passaggi con il testo e l'URL da citare, in JSON o in Markdown (`&formato=md`). Descritta in `/openapi.json`, così si può collegare a un GPT personalizzato.
4. **Server MCP**: `cerca_nel_sito` ora cerca nel testo completo e restituisce già la risposta. Aggiunti `search` e `fetch`, i due strumenti che ChatGPT richiede ai connettori per la ricerca e la ricerca approfondita.
5. **Markdown su richiesta**: un agente che chiede una pagina con `Accept: text/markdown` riceve direttamente il testo pulito (`netlify/edge-functions/markdown.js`, gira solo per quelle richieste).
6. **Scoperta**: `SearchAction` nei dati strutturati del sito, `opensearch.xml`, sezione per agenti in `llms.txt` aggiornata.
7. **`llms-full.txt`** ora contiene anche il testo completo delle 25 guide (da 23 a 138 KB).
8. **Misura**: le statistiche contano quante volte le IA usano `/api/cerca` e `/mcp` e quale assistente è, mai il testo delle domande. Paragrafo aggiunto all'informativa privacy.

## Controlli

- `tools/prova_cerca.mjs`: 30 domande scritte come le scriverebbe un cliente; per 30 su 30 la pagina giusta è tra le prime tre. Le soglie sono state regolate su queste stesse domande, quindi il numero è ottimistico: su domande nuove la ricerca è buona ma non perfetta.
- Audit: 0 errori, 0 avvisi; ogni risultato punta a un paragrafo che esiste.
- Provato in Chromium, computer e telefono: ricerca, clic sul risultato, WebMCP simulato, nessun errore di CSP. API, MCP e risposta Markdown provati in locale con un server di prova; l'Edge Function va riprovata sul sito vero dopo la pubblicazione.

## Argomenti cercati ma senza una pagina

Provando domande nuove, questi temi non hanno contenuto: gratuito patrocinio, liti di vicinato (rumori, animali), danni da animali. Sono candidati per le prossime guide.

## Pubblicazione (12 novembre 2026)

Pubblicato in produzione con il permesso di Bruno (deploy 6af5d77dfe1bb5a227811005). Controlli sul sito vero: `/cerca`, `/api/cerca`, `/mcp` (search e fetch), risposta Markdown con `Accept: text/markdown`, ancore dei paragrafi e CSP funzionano; nessun errore JavaScript in un browser reale. IndexNow ha ricevuto i 67 URL.

**Da sistemare: la build su Netlify non parte più.** Il 12/11 `python3 tools/build.py` fallisce sui server di Netlify ("Build script returned non-zero exit code: 2") anche con la versione dell'8/11, che allora era passata: il problema è nel loro ambiente, non nel codice. In locale la build e `netlify build --offline` passano. Per pubblicare ho caricato il sito già costruito qui (`dist/` e `functions/`), con un `netlify.toml` temporaneo che ha come comando un semplice `echo`. Il `netlify.toml` del repository non è stato cambiato. Per capire la causa serve il log del deploy fallito, visibile solo dal pannello Netlify (Deploys, deploy 6af5d67efbf7b3f65c3db3ff).

## Pubblicazione (15 novembre 2026)

Pubblicato in produzione con il permesso di Bruno (deploy 6afa13a73f1d34b2d1d4c79c): sezioni locali e guide collegate nelle 18 pagine per materia, collegamento dalle guide alle materie, messaggi WhatsApp per pagina, misura per regione e pagina d'ingresso, statistiche con i bot contati solo sulle pagine vere. Controlli sul sito vero: pagine, `/statistiche`, `/api/conta` (registra anche la regione), `/mcp` e nessun errore JavaScript in un browser reale.

Come il 12/11, la build sui server Netlify è stata saltata: ho caricato il sito costruito qui (`dist/` e `functions/`) con un `netlify.toml` temporaneo che come comando ha un `echo`. Il `netlify.toml` del repository non è cambiato. Il problema della build su Netlify resta da capire con il log di un deploy fallito.

## Pubblicazione (20 novembre 2026)

Pubblicato in produzione con il permesso di Bruno (deploy 6b000851f09632738a809f0d): 8 pagine dei comuni entro 22 km, distanze corrette, home con "Di cosa ha bisogno?", messaggio sulla distanza (`/api/dove`), indicazioni stradali, area servita, misura per fascia di distanza. Stesso metodo del 12/11 e del 15/11 (sito costruito qui, `netlify.toml` temporaneo con `echo`).

Dopo la pubblicazione `/api/statistiche` rispondeva 502 ("Invalid time value"): il nome degli eventi veniva letto dopo l'ultima "/", che può comparire nel nome. Corretto leggendo il nome dopo il prefisso del giorno e scartando gli eventi illeggibili; la correzione va pubblicata. Il contatore delle visite (`/api/conta`) ha continuato a registrare.

## Pubblicazione (9 dicembre 2026)

Pubblicato in produzione con il permesso di Bruno (deploy 6b19ad9df2dd45b45a04b027): pagina di Courmayeur (in centro, appuntamento per telefono o mail; in alternativa Milano, Vigevano, provincia di Pavia), sede senza indirizzo nei dati strutturati, scelta del luogo nel modulo contatti, tre guide nuove, zona Courmayeur e correzione del 5/12 sulle posizioni incerte nella misura. Stesso metodo dei deploy precedenti. IndexNow: 79 URL ricevuti.

Pubblicato anche il 9/12 sera (deploy 6b19b0c7a9b9488dcea522c8): pagina di Milano, presentazione riorganizzata (sede a Vigevano anche per domiciliazioni; Courmayeur, Via Roma, e Milano ove necessario previo appuntamento telefonico; colloqui su Microsoft Teams), tono formale nei testi nuovi.

## Pubblicazione (20 dicembre 2026)

Pubblicato con il permesso di Bruno (deploy 6b2840573c20b007a5825053): SEO tecnica per Courmayeur e Milano (titoli, descrizioni, dati strutturati, percorso, meta geografici, anteprime, sitemap, llms-full, robots) e home con Courmayeur e Milano solo nelle note in fondo. Controlli sul sito vero: pagine, immagini, statistiche, nessun errore JavaScript. IndexNow: 80 URL ricevuti.

## 22 dicembre 2026: interventi dalle statistiche

- Dati 30 giorni: le guide portano quasi tutti gli ingressi da Google (70 su 78 nell'ultima settimana); la Scheda Google porta in home (32 in due settimane); prime visite da ChatGPT verso /contatti.
- Quattro nuove guide che approfondiscono le più lette: decreto ingiuntivo, contratto di convivenza, mantenimento dei figli maggiorenni, scrittura privata di prestito (tools/guide_dicembre.py, fonti Normattiva verificate).
- Riga "Approfondimenti" in fondo alle guide più lette verso le nuove, per trattenere il lettore.
- Riquadro "Il suo caso" delle guide: per chi risiede altrove, invito al colloquio in videoconferenza (la maggior parte dei lettori è oltre 50 km).
- Da far rileggere all'avvocata: le quattro nuove guide.

## 22 dicembre 2026: più contatti dalle guide

- Dati 30 giorni: guide 364 ingressi e 2 contatti; pagine delle materie 40 ingressi e 10 contatti; home 124 e 13.
- Guide: rimando alla pagina della materia subito dopo la sintesi; modulo breve "Descriva brevemente la sua situazione" in fondo (modulo Netlify `caso-guida`, con il titolo della guida); il pulsante "Scrivi" della barra in basso porta al modulo della pagina.
- Misura: la ricerca interna non conta più come contatto "modulo", ora contano solo i moduli inviati (POST).
- Dopo la pubblicazione: verificare che le notifiche email di Netlify coprano anche il modulo `caso-guida`.

## Pubblicazione del 23 dicembre 2026

- Deploy Netlify 6b2b6647b5f066788930570c: quattro guide nuove, modulo breve `caso-guida` nelle guide, nuovi pulsanti di contatto (intestazione, riquadro "Il suo caso" con ritratto, barra in basso discreta).
- Verifiche: pagine nuove 200, modulo `caso-guida` registrato da Netlify, nessun errore nel browser, IndexNow 200.
- Confronto da fare dal 6 gennaio: contatti partiti dalle guide nelle due settimane prima e dopo il 23 dicembre.

## 23 dicembre 2026: studio con dieci agenti (SEO ed engagement)

Corretto, NON ancora pubblicato:
- Guide di dicembre: sospensione dei termini in agosto, termini per chi risiede all'estero, opposizione tardiva, registrazione e data certa della scrittura di prestito, accordi sul mantenimento da formalizzare, recesso dal contratto di convivenza. Ritocchi a usucapione di terreni, prestito e fine convivenza. Da far rileggere all'avvocata.
- Link a Normattiva per i codici: aprivano l'art. 1 del decreto di approvazione, ora l'articolo citato (formato `regio.decreto:1942-03-16;262:2~art…` e `regio.decreto:1940-10-28;1443:1~art…`). Il controllo deve leggere il numero dell'articolo, non solo il codice 200.
- `fix_ld`: le sedi di Milano e Courmayeur non sovrascrivono più `#studio` (Vigevano).
- Barra in basso mai sopra un modulo (copriva "Invia la richiesta") e non raggiungibile col Tab quando è nascosta.
- "Scrivi" nella guida sulle domiciliazioni; "ad Abbiategrasso"; Teams nell'informativa privacy.
- Date vere per pagina in `tools/date_pagine.json`: la modifica cambia solo se cambia il testo.

Dati (6/11-23/12, visite ripulite): resa per pagina di ingresso materie 27% (8/30), home 8% (9/111), guide 0,8% (3/368). I 51 contatti sono circa 31 persone. Per giudicare le novità servono mesi, non due settimane.

Da decidere: meno inviti al contatto nelle guide; tabelle ed esempi nelle guide più lette; tre temi nuovi (mantenimento non pagato, erede che non vuole vendere, debiti insostenibili); pannello statistiche più prudente; description troncate; titoli senza animazione. Non investire oltre in llms.txt né in nuove pagine di comuni.

## 23 dicembre 2026, secondo studio con dieci agenti (pubblicato il 23/12, deploy 6b2c50a267713883bd0c7c30)

- **Link alle recensioni**: apriva un profilo Google vuoto, ora la scheda dello Studio. `audit.py` blocca il vecchio indirizzo.
- **Costo della separazione**: tolta la marca non dovuta, aggiunti gli importi (43 € e 98 €, tabella del Tribunale di Pavia, dicembre 2024) e il diritto fisso in Comune (massimo 16 €, art. 12 D.L. 132/2014).
- **Calcolo del pignoramento** in `tools/pignoramento.py`, dentro la guida. OGNI GENNAIO: aggiungere il nuovo assegno sociale dalla circolare INPS e verificare se l'art. 72-ter è passato nell'art. 171 D.Lgs. 33/2025.
- **Date vere**: `date_vere()` guarda solo il testo proprio della pagina; date ricostruite dalla cronologia git, uguali nel testo, nei dati strutturati, nella sitemap e nel Markdown.
- **Firma delle guide**: "A cura dello Studio" e autore Organizzazione, finché l'avvocata non conferma la rilettura di ciascuna guida.
- **Guide correlate** solo della stessa materia o affini; 20 collegamenti dentro frasi esistenti (`LINK_TESTO` in `territorio.py`); guida sfratto collegata alla materia Sfratti.
- **Materie**: descrizioni intere, sei titoli accorciati, tema già scritto nel modulo da ogni pulsante Scrivi.
- **Statistiche**: ricaricare la pagina non conta più come nuovo ingresso. Dalla pubblicazione gli ingressi caleranno di qualche punto senza un calo reale.
- **Scartato**: calcolatore dei 40 giorni (una data sbagliata fa perdere il diritto), altro schema per le IA, pagine per ogni variante, prerender completo.
- **In attesa di decisione**: rimozione di WebMCP (tocca l'informativa privacy), nuova struttura delle pagine delle materie, orario 18:30 o 19:00.

## 24 dicembre 2026: picco di falsi ingressi (filtro pubblicato il 27/12)

- Tra le 00:21 e le 01:37 il programma automatico di Meta (meta-externalads) ha aperto quasi tutte le pagine: 110 ingressi "Diretto, Estero", più uno alle 03:41. Nessun contatto.
- `conta.mjs`: i programmi automatici non vengono più registrati e questi 111 ingressi sono esclusi dalla lettura.
- Nella stessa notte circa 270 richieste a file inesistenti (.env, phpinfo): scansione automatica, tutte respinte con 404.

## 24 dicembre 2026: controllo del percorso fino al contatto (pubblicato il 27/12, deploy 6b3154833eb995168e7e0398)

- Dati a 50 giorni, visite ripulite: pagina saldo e stralcio 7 contatti su 15 ingressi, home 14 su 175; costo separazione, prestito e pignoramento 264 ingressi e nessun contatto. Le guide solo informative portano visite, non incarichi.
- **Tre guide nuove** su problemi che richiedono un avvocato: `guida-mantenimento-non-pagato`, `guida-erede-non-vuole-vendere`, `guida-sovraindebitamento-come-uscirne`. Norme lette su Normattiva il 24/12. DA FAR RILEGGERE all'avvocata.
- **Modulo contatti**: telefono obbligatorio, email facoltativa (prima il contrario), come nel modulo delle guide.
- **Pagina Grazie**: numero da chiamare se c'è una scadenza vicina e documenti da preparare.
- **Courmayeur**: titolo con "Valle d'Aosta" e frase iniziale più chiara.
- Descrizioni per Google: nessuna più troncata. Nelle materie prima le guide dedicate.
- Statistiche: escluse anche le prove tecniche e le ricerche nel sito contate come moduli.
- Collegamenti a Normattiva: 104 su 104 aprono l'articolo giusto.

## 30 dicembre 2026: valori 2027 e guide più lette (pubblicato, deploy 6b353eadaa4d7a8fddfdd415)

- Dati: 1.146 ingressi e circa 50 contatti dal 1° novembre. Home 221 ingressi, 15 contatti; saldo e stralcio 19/5; guida prestito 124/0; pignoramento 68/0. Fascia 22-50 km: 125 ingressi, 12 contatti.
- **Assegno sociale 2027**: 563,72 € (circolare INPS 134 del 30/12/2026, allegato 2). Il calcolo usa il valore dell'anno in corso.
- **Tasso legale 2027**: 3,40% (D.M. 14/12/2026, G.U. 291 del 15/12/2026). Nuovo `tools/interessi.py`: calcolo nelle guide prestito e deposito. OGNI DICEMBRE aggiungere il tasso nuovo in `TASSI` e aggiornare i testi.
- **Testi unici dal 1/1/2027**: art. 72-ter D.P.R. 602/1973 → art. 171 D.Lgs. 33/2025; D.Lgs. 346/1990 → artt. 93 e seguenti D.Lgs. 123/2025. Limiti e aliquote identici, letti su Normattiva.
- **Contributo unificato**: art. 13 D.P.R. 115/2002 letto nel testo vigente al 2/1/2027, 43 e 98 € confermati. Titolo della guida portato al 2027.
- Modello di richiesta scritta nella guida prestito, DA FAR RILEGGERE all'avvocata.
- "In sintesi" in sfratto, saldo e stralcio, usucapione, autovelox, amministrazione di sostegno.
- Controllo di tutte le pagine a 320, 390 e 1280 px con axe: 14 pagine dei comuni e privacy uscivano dallo schermo sul telefono (pulsante "Indicazioni da…" su una riga sola, indirizzi lunghi). Corretti anche contrasto e spaziatura del piè di pagina, casella privacy, caroselli da tastiera, ordine dei titoli; tolta l'animazione sul titolo e sul testo iniziale.

## 31/12/2026 · Chi ha casa in montagna (pubblicato il 31/12, deploy 6b36cb424b743aaea45056ac)

- Dati dal 9/12: nessuna visita umana alla pagina Courmayeur e nessuna visita rilevata dalla Valle d'Aosta; la guida sullo sci invece riceve visite da Google. Si punta quindi sui problemi cercati, non sul nome del paese.
- Guide nuove: affitti brevi in Valle d'Aosta (L.R. 11/2023, dal sito della Regione), seconda casa in montagna e condominio, neve caduta dal tetto.
- Guida sci: casco obbligatorio per tutti, fuori pista, pratica seguita a distanza. Guida affitti brevi: aliquote 21/26%, impresa dal terzo appartamento, fonte aggiornata all'art. 207 D.Lgs. 117/2026 (dal 1/1/2027; l'art. 4 D.L. 50/2017 è in gran parte abrogato).
- In queste guide la frase di contatto cita la videoconferenza, Vigevano e Courmayeur su appuntamento. Home invariata.
- Da ricontrollare: L.R. 11/2023 e aliquote a ogni inizio anno.

## 31/12/2026 · SEO generale (pubblicato il 31/12, deploy 6b36cb424b743aaea45056ac)

- Pagina Domiciliazioni: era quasi vuota; ora attività, uffici, incarico, domande frequenti, titolo su "Tribunale di Pavia".
- Dieci guide storiche: "Altre guide" fuori tema sostituite con guide della stessa materia (tools/rifiniture.py); nuovi collegamenti verso guide poco collegate.
- "In sintesi" aggiunta alle cinque guide che ne erano prive.
- Titolo della guida autovelox senza anno; calcolo successione 2027 (aliquote e franchigie verificate, art. 93 D.Lgs. 123/2025).
- Da seguire: possibile nuovo Codice della strada nel 2027 e importi delle multe (fonti di stampa, da verificare in Gazzetta Ufficiale).

## 31/12/2026 · Controllo visivo di tutte le pagine (pubblicato il 31/12, deploy 6b36cb424b743aaea45056ac)

- 94 pagine viste a 390 e 1280 px. Corretti: riquadri disallineati nelle griglie, colonna laterale delle dieci guide storiche, "Altre guide" doppie rispetto a "Guide correlate", punto delle migliaia nei calcolatori, forme con il "tu", anno nel piè di pagina.
- Attenzione: `.panel + .panel` aggiunge 14 px; nelle griglie il margine va azzerato (regola in CSS_EXTRA).

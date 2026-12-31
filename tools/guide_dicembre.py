# -*- coding: utf-8 -*-
"""Quattro guide di dicembre 2026, scelte dalle statistiche: approfondiscono le guide più lette
(prestito tra privati, fine della convivenza, assegno per i figli, saldo e stralcio) e trattengono
il lettore sul sito con collegamenti incrociati."""

_R = "https://www.normattiva.it/uri-res/N2Ls?"
_CC = "urn:nir:stato:regio.decreto:1942-03-16;262:2"
_CPC = "urn:nir:stato:regio.decreto:1940-10-28;1443:1"
_L76 = "urn:nir:stato:legge:2016-05-20;76"
_D28 = "urn:nir:stato:decreto.legislativo:2010-03-04;28"


def _f(etichetta, atto, art=None):
    urn = atto + (f"~art{art}" if art else "")
    return {"etichetta": etichetta, "urn": urn, "atto": atto, "url": _R + urn}


GUIDE = [
    {
        "slug": "guida-decreto-ingiuntivo-cosa-fare",
        "cat": "Debiti",
        "titolo": "Decreto ingiuntivo: cosa fare nei 40 giorni",
        "sommario": "È arrivato un decreto ingiuntivo? I 40 giorni per l'opposizione, quando è subito esecutivo, cosa succede se non si fa nulla e quando conviene un accordo.",
        "min": 5,
        "materia": ("attivita-recupero-crediti", "Recupero crediti ed esecuzioni"),
        "corpo": """
<p><strong>In sintesi:</strong> il decreto ingiuntivo è un ordine di pagamento emesso dal giudice su richiesta del creditore, senza sentire prima il debitore. Dalla notifica ci sono <strong>40 giorni</strong> per proporre opposizione. Se non si fa nulla, il decreto diventa definitivo e il creditore può procedere al pignoramento. Il termine è perentorio: è sospeso dal 1° al 31 agosto, salvo eccezioni come i crediti di lavoro, e il calcolo va fatto verificare subito.</p>

<h2>Primo passo: la data di notifica</h2>
<p>I 40 giorni decorrono dalla data in cui il decreto è stato notificato, non da quella in cui è stato emesso. Conviene annotare subito la data indicata nella relata di notifica, o nella ricevuta della PEC, e conservare la busta. Se il debitore risiede in un altro Stato dell'Unione europea il termine è di 50 giorni, in altri Stati di 60. Il giudice può ridurre o aumentare i termini: vale quello indicato nel decreto.</p>
<table class="qt"><thead><tr><th>Notifica</th><th>Scadenza con 40 giorni e sospensione di agosto</th></tr></thead><tbody>
<tr><td>22 giugno 2026</td><td>1° settembre 2026</td></tr>
<tr><td>10 luglio 2026</td><td>21 settembre 2026 (il 19 è sabato)</td></tr>
<tr><td>10 agosto 2026</td><td>12 ottobre 2026 (il 10 è sabato)</td></tr>
</tbody></table>
<p>Sono solo esempi: la data esatta va calcolata sull'atto ricevuto.</p>
<p>Il decreto deve essere notificato entro 60 giorni dalla pronuncia, 90 se la notifica va eseguita all'estero: oltre questo termine diventa inefficace, ma il creditore può riproporre la domanda. L'inefficacia va fatta valere: non conviene ignorare un decreto notificato in ritardo.</p>

<h2>Quando è subito esecutivo</h2>
<p>Di regola il creditore deve attendere che scadano i 40 giorni. Se il credito si basa su una cambiale, un assegno o un atto notarile, però, il giudice autorizza su richiesta del creditore la <strong>provvisoria esecuzione</strong> fin dall'inizio. Può concederla anche se il ritardo comporta un grave pregiudizio o se il creditore produce un documento firmato dal debitore. In questo caso al decreto segue spesso l'atto di precetto e il pignoramento può arrivare prima della decisione sull'opposizione. Con l'opposizione si può chiedere di sospenderla.</p>

<h2>Cosa verificare prima di decidere</h2>
<ul>
<li><strong>Il debito esiste ed è di quell'importo?</strong> Pagamenti già fatti, interessi e spese conteggiati in modo corretto.</li>
<li><strong>È prescritto?</strong> Il termine dipende dal tipo di credito: per esempio dieci anni per un prestito, cinque per canoni e interessi.</li>
<li><strong>Chi chiede il pagamento è legittimato?</strong> Con i crediti ceduti da banche e finanziarie va verificata la cessione.</li>
<li><strong>Il contratto è valido?</strong> Clausole, tassi e commissioni possono essere contestati.</li>
</ul>

<h2>L'opposizione</h2>
<p>Si propone con un atto dell'avvocato davanti allo stesso giudice che ha emesso il decreto. Si apre una causa ordinaria in cui il creditore deve provare il proprio credito e il debitore può far valere le sue ragioni. Se la controversia riguarda materie come contratti bancari e finanziari, condominio o locazioni, dopo la decisione del giudice sulla provvisoria esecuzione va avviata la mediazione, a cura del creditore.</p>
<p>Chi prova di non aver avuto tempestiva conoscenza del decreto per una notifica irregolare, per caso fortuito o per forza maggiore può proporre un'opposizione tardiva, al più tardi entro dieci giorni dal primo atto di esecuzione.</p>

<h2>Quando conviene un accordo</h2>
<p>Se il debito è fondato, l'opposizione serve a poco e aumenta le spese. In questi casi conviene trattare subito un <a href='/guida-saldo-e-stralcio-banche-finanziarie'>saldo e stralcio</a> o una rateizzazione, prima che si aggiungano i costi del pignoramento. Per chi ha più debiti e non riesce a sostenerli esistono le procedure di <a href='/attivita-crisi-impresa'>sovraindebitamento</a>.</p>

<blockquote>Quaranta giorni passano in fretta: la scelta tra opposizione e accordo va fatta nelle prime settimane, con i documenti alla mano.</blockquote>
""",
        "faq": [
            ("Entro quanto si fa opposizione al decreto ingiuntivo?", "Di regola entro 40 giorni dalla notifica, con la sospensione dal 1° al 31 agosto salvo eccezioni. Il termine è perentorio: vale quello indicato nel decreto e, una volta scaduto, il decreto diventa definitivo."),
            ("Se non faccio opposizione cosa succede?", "Il decreto diventa definitivo e il creditore può notificare l'atto di precetto e procedere al pignoramento di conto, stipendio o beni."),
            ("Posso fare opposizione da solo?", "Di regola no, serve un avvocato; davanti al giudice di pace si può stare in giudizio di persona nelle cause fino a 1.100 euro. Prima di decidere conviene far verificare il debito: a volte la strada migliore è un accordo."),
        ],
        "fonti": [
            _f("Art. 633 c.p.c., condizioni del decreto ingiuntivo", _CPC, "633"),
            _f("Art. 641 c.p.c., termine di 40 giorni", _CPC, "641"),
            _f("Art. 642 c.p.c., esecuzione provvisoria", _CPC, "642"),
            _f("Art. 644 c.p.c., notifica entro 60 giorni", _CPC, "644"),
            _f("Art. 647 c.p.c., decreto non opposto", _CPC, "647"),
            _f("Art. 650 c.p.c., opposizione tardiva", _CPC, "650"),
            _f("Legge 742/1969, art. 1, sospensione dei termini in agosto", "urn:nir:stato:legge:1969-10-07;742", "1"),
            _f("Art. 5-bis D.Lgs. 28/2010, mediazione nell'opposizione", _D28, "5bis"),
        ],
        "cta": ("Ha ricevuto un decreto ingiuntivo?", "Con il decreto, la data di notifica e i documenti del debito si valuta subito se opporsi o trattare un accordo, prima che scadano i 40 giorni."),
    },
    {
        "slug": "guida-contratto-di-convivenza",
        "cat": "Famiglia",
        "titolo": "Contratto di convivenza: cosa si può prevedere",
        "sommario": "Forma, contenuto, registrazione in Comune e scioglimento del contratto di convivenza: come i conviventi non sposati possono regolare casa, spese e beni.",
        "min": 5,
        "materia": ("attivita-unioni-civili", "Unioni civili e convivenze"),
        "corpo": """
<p><strong>In sintesi:</strong> i conviventi di fatto possono regolare i loro rapporti patrimoniali con un <strong>contratto di convivenza</strong>. Deve essere fatto per iscritto, con atto pubblico o con scrittura privata autenticata da un notaio o da un avvocato, che lo trasmette al Comune per l'iscrizione all'anagrafe. Può stabilire dove vivere, come dividere le spese e se mettere i beni in comunione.</p>

<h2>Chi può farlo</h2>
<p>Due persone maggiorenni unite stabilmente da un legame di coppia e di reciproca assistenza, non vincolate da rapporti di parentela, affinità o adozione, da matrimonio o da un'unione civile. La convivenza si dimostra con la dichiarazione anagrafica di residenza comune.</p>

<h2>La forma</h2>
<ul>
<li><strong>Scritta</strong>, a pena di nullità: un accordo a voce non vale come contratto di convivenza.</li>
<li><strong>Atto pubblico</strong> o <strong>scrittura privata autenticata</strong> da un notaio o da un avvocato, che ne attestano la conformità alla legge.</li>
<li>Il professionista lo trasmette entro <strong>dieci giorni</strong> al Comune di residenza: così il contratto diventa opponibile ai terzi.</li>
</ul>

<h2>Cosa si può prevedere</h2>
<ul>
<li>La <strong>residenza</strong> comune.</li>
<li>L'<strong>indirizzo</strong> di ciascuno per le comunicazioni relative al contratto, che va sempre indicato.</li>
<li>Come ciascuno <strong>contribuisce</strong> alle spese della vita in comune, in relazione alle sostanze e alla capacità di lavoro, professionale o casalingo.</li>
<li>Il regime della <strong>comunione dei beni</strong>, se lo si desidera, secondo le regole del codice civile.</li>
<li>Altri accordi patrimoniali, ad esempio sulla ripartizione delle spese della casa e sul suo uso.</li>
</ul>
<p>Termini e condizioni, se inseriti, si considerano non apposti. Non si può neppure disporre dell'eredità: per pensare al convivente dopo la propria morte serve un <a href='/guida-testamento-olografo'>testamento</a>.</p>

<h2>Come si scioglie</h2>
<p>Per accordo, per recesso di uno dei due, per matrimonio o unione civile o per morte. Il recesso va formalizzato con le stesse forme del contratto. Se la casa è nella disponibilità esclusiva di chi recede, la dichiarazione deve indicare, a pena di nullità, un termine di almeno <strong>novanta giorni</strong> per consentire all'altro di lasciarla. Il professionista che riceve o autentica il recesso ne notifica copia all'altro convivente.</p>

<h2>Senza contratto</h2>
<p>Anche senza contratto la legge riconosce alcuni diritti: assistenza in ospedale, diritto di abitazione temporaneo nella casa comune dopo la morte del partner, alimenti in caso di bisogno alla fine della convivenza. Per i dettagli: <a href='/guida-fine-convivenza-diritti'>fine della convivenza, cosa spetta a ciascuno</a>.</p>

<blockquote>Il contratto si scrive quando le cose vanno bene: è il modo più semplice per evitare liti se un giorno dovessero andare male.</blockquote>
""",
        "faq": [
            ("Il contratto di convivenza si può fare senza notaio?", "Sì. Basta una scrittura privata con le firme autenticate da un avvocato, che ne verifica la conformità alla legge e la trasmette al Comune. Il notaio resta necessario se il contratto comporta il trasferimento di immobili."),
            ("Il contratto di convivenza dà diritti sull'eredità?", "No, il convivente non diventa erede per effetto del contratto. Per lasciargli dei beni serve un testamento, nei limiti della quota riservata ai familiari."),
            ("Si può recedere dal contratto di convivenza?", "Sì, anche da soli, con le stesse forme del contratto. Se la casa è nella disponibilità esclusiva di chi recede, l'altro ha almeno novanta giorni per lasciarla."),
        ],
        "fonti": [
            _f("Legge 76/2016, art. 1 commi 36-65 (convivenze di fatto)", _L76, "1"),
        ],
        "cta": ("State pensando di regolare la vostra convivenza?", "Un contratto ben scritto chiarisce casa, spese e beni. Lo Studio lo redige, autentica le firme e cura la trasmissione al Comune."),
    },
    {
        "slug": "guida-mantenimento-figli-maggiorenni",
        "cat": "Famiglia",
        "titolo": "Mantenimento dei figli maggiorenni: fino a quando",
        "sommario": "L'assegno non finisce a 18 anni: quando cessa, chi deve provare l'autosufficienza, il pagamento diretto al figlio e perché non bisogna smettere di pagare da soli.",
        "min": 5,
        "materia": ("attivita-affidamento-minori", "Affidamento dei figli"),
        "corpo": """
<p><strong>In sintesi:</strong> l'obbligo di mantenere i figli <strong>non cessa con la maggiore età</strong>. Dura finché il figlio non è economicamente autosufficiente, oppure finché la mancata autosufficienza non dipende da lui, ad esempio perché rifiuta senza motivo occasioni di lavoro. Per smettere di pagare l'assegno serve però un provvedimento del giudice o un accordo formalizzato, in tribunale o con la negoziazione assistita: chi sospende da solo rischia il pignoramento e conseguenze penali.</p>

<h2>Quando cessa l'obbligo</h2>
<ul>
<li>Quando il figlio ha un <strong>lavoro stabile</strong> o un reddito adeguato, anche se poi lo perde.</li>
<li>Quando, raggiunta un'età in cui è ragionevole aspettarsi l'indipendenza, il figlio <strong>non si impegna</strong> negli studi o nella ricerca di un lavoro.</li>
<li>Più il figlio cresce, più spetta a lui dimostrare di avere ancora bisogno del mantenimento e di essersi attivato per diventare autonomo.</li>
</ul>
<p>Per i figli maggiorenni con disabilità grave valgono le stesse regole previste per i figli minori.</p>

<h2>A chi si paga</h2>
<p>La legge prevede che l'assegno disposto per il figlio maggiorenne sia versato <strong>direttamente a lui</strong>, salvo diversa decisione del giudice. Se il provvedimento in vigore indica come destinatario il genitore con cui il figlio vive, si continua però a pagare quel genitore finché il provvedimento non viene modificato: chi versa di propria iniziativa al figlio rischia di dover pagare di nuovo.</p>

<h2>Come si chiede la modifica</h2>
<p>Se il figlio è diventato autosufficiente, o se sono cambiati i redditi dei genitori, si chiede al giudice la <strong>modifica delle condizioni</strong> di separazione, di divorzio o di mantenimento dei figli nati fuori dal matrimonio. Se c'è accordo, va formalizzato in tribunale o con la negoziazione assistita, con l'intervento del Pubblico Ministero: un'intesa privata non basta. Fino al nuovo provvedimento resta dovuto l'importo stabilito.</p>

<h2>Le spese straordinarie</h2>
<p>Università, master, spese mediche importanti: per i figli maggiorenni si dividono secondo quanto stabilito nel provvedimento, di solito a metà o in proporzione ai redditi. Conviene concordarle prima per iscritto. Per il calcolo dell'assegno: <a href='/guida-assegno-mantenimento-figli'>come si calcola l'assegno di mantenimento</a>.</p>

<blockquote>Il figlio maggiorenne che lavora non fa cessare l'assegno da sé: serve un nuovo provvedimento del giudice o un accordo formalizzato.</blockquote>
""",
        "faq": [
            ("Il mantenimento finisce a 18 anni?", "No. Dura finché il figlio non è economicamente autosufficiente o finché la mancata autosufficienza non dipende da lui."),
            ("Posso smettere di pagare se mio figlio lavora?", "Non da solo. Bisogna chiedere la modifica al giudice o formalizzare un accordo con l'altro genitore, in tribunale o con la negoziazione assistita. Un'intesa privata non basta: fino ad allora l'assegno resta dovuto."),
            ("L'assegno si può versare direttamente al figlio?", "Sì, è la regola prevista dalla legge per l'assegno disposto in favore del figlio maggiorenne, salvo diversa decisione del giudice. Occorre però rispettare il provvedimento in vigore finché non viene modificato."),
        ],
        "fonti": [
            _f("Art. 337-septies c.c., figli maggiorenni", _CC, "337septies"),
            _f("Art. 337-ter c.c., mantenimento dei figli", _CC, "337ter"),
            _f("Art. 6 D.L. 132/2014, negoziazione assistita in materia di famiglia", "urn:nir:stato:decreto.legge:2014-09-12;132", "6"),
        ],
        "cta": ("Suo figlio è maggiorenne e l'assegno va rivisto?", "Con il provvedimento di separazione o divorzio e la situazione attuale del figlio si valuta se e come chiedere la modifica, cercando prima un accordo."),
    },
    {
        "slug": "guida-scrittura-privata-prestito",
        "cat": "Crediti",
        "titolo": "Prestito tra privati: come scriverlo per tutelarsi",
        "sommario": "Cosa scrivere in una scrittura privata di prestito tra amici o familiari: importo, restituzione, interessi, data certa e bonifico. Per non trovarsi senza prove.",
        "min": 5,
        "materia": ("attivita-contratti", "Contratti"),
        "corpo": """
<p><strong>In sintesi:</strong> un prestito tra privati è valido anche a voce, ma senza uno scritto è difficile dimostrarlo e farselo restituire. Basta una <strong>scrittura privata</strong> firmata da entrambi, con importo, modalità e tempi di restituzione ed eventuali interessi, e un pagamento <strong>tracciabile</strong>, come un bonifico con causale "prestito".</p>

<h2>Cosa scrivere</h2>
<ul>
<li><strong>Le parti</strong>: nomi, codici fiscali, residenze.</li>
<li><strong>L'importo</strong> e come viene consegnato: bonifico, con data e riferimenti.</li>
<li>Che si tratta di un <strong>prestito da restituire</strong>, non di un regalo.</li>
<li><strong>La restituzione</strong>: in un'unica soluzione o a rate, con le scadenze.</li>
<li><strong>Gli interessi</strong>: se si vogliono, la misura; se non si vogliono, va scritto espressamente.</li>
<li>Cosa succede in caso di <strong>ritardo</strong>, ad esempio la decadenza dal beneficio delle rate.</li>
<li>Luogo, data e firma di entrambi.</li>
</ul>

<h2>Gli interessi</h2>
<p>Per legge il prestito si presume a interesse, al tasso legale, salvo che le parti abbiano stabilito diversamente. Interessi più alti del tasso legale sono dovuti solo se pattuiti per iscritto. Interessi oltre la soglia dell'usura non sono dovuti affatto.</p>

<h2>La data certa</h2>
<p>Per far valere la data della scrittura anche verso i terzi, ad esempio altri creditori, serve una data certa: la registrazione all'Agenzia delle Entrate, l'autentica delle firme o, per un documento informatico, la marca temporale. La scrittura può essere soggetta a registrazione, con la relativa imposta: conviene verificarlo prima di firmare.</p>

<h2>Il pagamento tracciabile</h2>
<p>Conviene sempre il bonifico, con causale chiara. Oltre a provare il prestito, evita contestazioni fiscali sull'origine delle somme e rispetta i limiti di legge all'uso del contante. Tra familiari, un bonifico senza scritto può essere scambiato per una donazione.</p>

<h2>Se non viene restituito</h2>
<p>Con la scrittura e la prova del bonifico si può chiedere un decreto ingiuntivo, per il quale non serve il tentativo preventivo di negoziazione assistita, obbligatorio invece prima di una causa ordinaria fino a 50.000 euro. I passaggi sono descritti nella guida <a href='/guida-prestito-tra-privati'>prestito non restituito: come recuperarlo</a>.</p>

<blockquote>Due righe firmate e un bonifico con causale valgono più di qualsiasi testimone.</blockquote>
""",
        "faq": [
            ("Un prestito a voce è valido?", "Sì, ma va provato. Senza scritto valgono bonifici, messaggi e testimoni, con molte più difficoltà."),
            ("Devo registrare la scrittura privata di prestito?", "Dipende da come è formato l'accordo: una scrittura firmata da entrambi può essere soggetta a registrazione entro un termine e a imposta, mentre per altre forme la registrazione è richiesta solo in caso d'uso. Conviene verificarlo prima di firmare. La registrazione dà anche data certa alla scrittura."),
            ("Se non scrivo nulla sugli interessi?", "Il prestito si presume a interesse al tasso legale. Se lo si vuole gratuito, conviene scriverlo espressamente."),
        ],
        "fonti": [
            _f("Art. 1813 c.c., il mutuo", _CC, "1813"),
            _f("Art. 1815 c.c., interessi", _CC, "1815"),
            _f("Art. 1284 c.c., saggio degli interessi", _CC, "1284"),
            _f("Art. 2704 c.c., data della scrittura privata", _CC, "2704"),
        ],
        "cta": ("Deve prestare o ha prestato una somma importante?", "Lo Studio prepara una scrittura chiara, con interessi, rate e data certa, e se il prestito non viene restituito segue il recupero."),
    },
]

# Collegamenti dalle guide più lette verso le nuove (in fondo all'articolo, prima della nota finale)
APPROFONDIMENTI = {
    "guida-prestito-tra-privati": ["guida-scrittura-privata-prestito", "guida-decreto-ingiuntivo-cosa-fare"],
    "guida-fine-convivenza-diritti": ["guida-contratto-di-convivenza"],
    "guida-assegno-mantenimento-figli": ["guida-mantenimento-figli-maggiorenni"],
    "guida-saldo-e-stralcio-banche-finanziarie": ["guida-decreto-ingiuntivo-cosa-fare"],
    "guida-pignoramento-stipendio-pensione": ["guida-decreto-ingiuntivo-cosa-fare"],
    "guida-costo-separazione-consensuale": ["guida-mantenimento-figli-maggiorenni"],
}


# ---------------------------------------------------------------------------
# 24/12/2026: tre guide su problemi che non si risolvono da soli. Le guide solo informative (costi, prestito,
# pignoramento) avevano 264 ingressi e nessun contatto; la pagina saldo e stralcio 7 contatti su 15 ingressi.
# Norme lette su Normattiva il 24/12/2026.
_CCII = "urn:nir:stato:decreto.legislativo:2019-01-12;14"
_CP = "urn:nir:stato:regio.decreto:1930-10-19;1398:1"

GUIDE += [
    {
        "slug": "guida-mantenimento-non-pagato",
        "cat": "Famiglia",
        "titolo": "Mantenimento non pagato: come recuperare l'assegno",
        "sommario": "L'altro genitore o l'ex coniuge non versa l'assegno: la messa in mora, il pagamento diretto dal datore di lavoro, il pignoramento e le altre tutele.",
        "min": 5,
        "materia": ("attivita-affidamento-minori", "Affidamento dei minori"),
        "corpo": """
<p><strong>In sintesi:</strong> se l'assegno è stabilito da un provvedimento del giudice o da un accordo di negoziazione assistita, non serve una nuova causa per accertarlo. Dopo la messa in mora e <strong>almeno 30 giorni</strong> di inadempimento, si può chiedere che lo versi <strong>direttamente il datore di lavoro</strong> o l'ente che paga la pensione. Per gli arretrati si può procedere con il pignoramento. Ogni rata si prescrive in <strong>cinque anni</strong>.</p>

<h2>Prima di tutto: c'è un provvedimento?</h2>
<p>I provvedimenti sul contributo economico, anche temporanei, sono immediatamente esecutivi. Permettono anche di iscrivere ipoteca sugli immobili di chi non paga. Se i genitori si sono separati di fatto e nessun atto stabilisce la somma, occorre invece chiedere al giudice di fissarla, oppure raggiungere un accordo valido.</p>

<h2>Il pagamento diretto dal datore di lavoro</h2>
<p>È spesso la strada più efficace quando chi deve pagare ha uno stipendio o una pensione. I passaggi sono questi:</p>
<ol>
<li>si mette in mora chi non paga, con una richiesta scritta di cui resti la prova;</li>
<li>se l'inadempimento dura da almeno 30 giorni, si notifica il provvedimento, o l'accordo di negoziazione assistita, a chi gli versa periodicamente lo stipendio o la pensione;</li>
<li>si comunica la richiesta anche a chi non ha pagato;</li>
<li>dal mese successivo alla notifica, il datore di lavoro o l'ente è tenuto a versare l'assegno a chi ne ha diritto.</li>
</ol>
<p>Se il datore di lavoro non versa, si può agire direttamente nei suoi confronti.</p>

<h2>Gli arretrati</h2>
<p>Per le somme già scadute si notifica un atto di precetto e, se il pagamento non arriva, si procede al pignoramento di stipendio, conto corrente o altri beni. Per i crediti alimentari la quota di stipendio pignorabile è autorizzata dal giudice: i limiti sono spiegati nella guida al <a href='/guida-pignoramento-stipendio-pensione'>pignoramento di stipendio e pensione</a>.</p>

<h2>Le altre tutele</h2>
<ul>
<li><strong>Garanzie e sequestro</strong>: se c'è il pericolo che chi deve pagare si sottragga all'obbligo, il giudice può imporre una garanzia. Si può chiedere anche il sequestro dei suoi beni o crediti.</li>
<li><strong>Provvedimenti verso il genitore inadempiente</strong>: in caso di gravi inadempienze, anche economiche, il giudice può ammonirlo, fissare una somma per ogni ulteriore violazione, applicare una sanzione da 75 a 5.000 euro e condannarlo al risarcimento dei danni.</li>
<li><strong>Tutela penale</strong>: il mancato versamento può costituire reato. Se e quando presentare una querela va valutato con attenzione, perché incide sui rapporti familiari.</li>
</ul>

<h2>Cosa non fare</h2>
<ul>
<li>Non impedire gli incontri con i figli perché l'assegno non arriva: sono due obblighi distinti.</li>
<li>Non accettare riduzioni a voce: le modifiche vanno formalizzate.</li>
<li>Non lasciare passare gli anni: le rate più vecchie si prescrivono, se non si interrompe il termine con una richiesta scritta.</li>
</ul>

<h2>I documenti utili</h2>
<ul>
<li>Il provvedimento o l'accordo che stabilisce l'assegno.</li>
<li>L'elenco delle mensilità non pagate, o pagate solo in parte, e gli estratti conto.</li>
<li>Le spese straordinarie anticipate, con le ricevute.</li>
<li>Il nome del datore di lavoro dell'altro genitore, se conosciuto.</li>
</ul>
""",
        "faq": [
            ("Dopo quanti mesi non pagati si può agire?", "Per il pagamento diretto dal datore di lavoro bastano la messa in mora e almeno 30 giorni di inadempimento. Per il precetto e il pignoramento non è previsto un numero minimo di mesi."),
            ("Se l'altro genitore non paga, posso non fargli vedere i figli?", "No. Il diritto dei figli a frequentare entrambi i genitori non dipende dal pagamento dell'assegno. Chi ostacola gli incontri può subire a sua volta provvedimenti del giudice."),
            ("Si possono recuperare gli assegni di anni fa?", "Sì, se non sono prescritti. Ogni rata si prescrive in cinque anni, ma una richiesta scritta di pagamento interrompe il termine, che ricomincia a decorrere."),
        ],
        "fonti": [
            _f("Art. 473-bis.36 c.p.c., garanzie a tutela del credito", _CPC, "473bis.36"),
            _f("Art. 473-bis.37 c.p.c., pagamento diretto del terzo", _CPC, "473bis.37"),
            _f("Art. 473-bis.39 c.p.c., inadempienze e violazioni", _CPC, "473bis.39"),
            _f("Art. 2948 c.c., prescrizione di cinque anni", _CC, "2948"),
            _f("Art. 570-bis c.p., violazione degli obblighi di assistenza", _CP, "570bis"),
        ],
        "cta": ("L'assegno di mantenimento non arriva?", "Con il provvedimento e l'elenco delle mensilità non pagate, lo Studio valuta la strada più rapida: messa in mora, pagamento diretto dal datore di lavoro o pignoramento."),
    },
    {
        "slug": "guida-erede-non-vuole-vendere",
        "cat": "Successioni",
        "titolo": "Casa ereditata: cosa fare se un erede non vuole vendere",
        "sommario": "Un coerede blocca la vendita della casa: accordo, cessione della quota, mediazione e divisione giudiziale. Quando il giudice può disporre la vendita.",
        "min": 5,
        "materia": ("attivita-successioni", "Successioni ed eredità"),
        "corpo": """
<p><strong>In sintesi:</strong> nessun erede è obbligato a restare comproprietario per sempre. Ciascuno può <strong>sempre chiedere la divisione</strong>, anche se gli altri non sono d'accordo. Per vendere l'intera casa serve il consenso di tutti; se manca, si tenta un accordo in <strong>mediazione</strong> e, in ultima istanza, si chiede la divisione al giudice. Se la casa non si può dividere e nessuno la vuole per sé, viene venduta all'incanto.</p>

<h2>Cosa si può fare senza il consenso degli altri</h2>
<ul>
<li><strong>Chiedere la divisione</strong>: è un diritto di ogni coerede. Il testamento può rinviarla solo entro limiti precisi, di regola non oltre cinque anni dalla morte.</li>
<li><strong>Cedere la propria quota</strong>: è possibile, ma se l'acquirente è un estraneo bisogna prima notificare la proposta agli altri coeredi, indicando il prezzo. Hanno due mesi per esercitare la prelazione. Se la notifica manca, possono riscattare la quota dall'acquirente finché dura la comunione ereditaria.</li>
</ul>
<p>Non si può invece vendere l'intera casa, né impegnarsi a venderla per conto di tutti, senza la partecipazione degli altri comproprietari.</p>

<h2>Le soluzioni con un accordo</h2>
<ul>
<li>Un erede tiene la casa e versa agli altri il valore delle loro quote.</li>
<li>La casa si vende e il ricavato si divide in base alle quote.</li>
<li>Se ci sono più beni, si formano porzioni diverse e si compensa la differenza in denaro.</li>
<li>Se la casa è abbastanza grande, si ricavano unità separate.</li>
</ul>
<p>Una stima di un tecnico scelto insieme aiuta spesso a sbloccare la trattativa, perché il disaccordo riguarda quasi sempre il valore.</p>

<h2>La mediazione è obbligatoria</h2>
<p>Prima di chiedere la divisione al giudice va tentata la <a href='/attivita-mediazione-civile'>mediazione</a>, obbligatoria per divisioni e successioni. Non è solo un passaggio formale: con l'assistenza degli avvocati si può chiudere la questione senza una causa.</p>

<h2>La divisione davanti al giudice</h2>
<p>La domanda va proposta nei confronti di tutti gli eredi. Il giudice verifica se la casa può essere divisa comodamente. Se non è possibile, la assegna di preferenza per intero all'erede con la quota maggiore, o a più eredi che la chiedono insieme, con il pagamento della differenza agli altri. Se nessuno la vuole, ne dispone la vendita.</p>
<p>È la strada più lunga e costosa, e con la vendita all'incanto il prezzo può essere inferiore a quello di mercato. Spesso questa prospettiva convince anche chi si opponeva a trattare.</p>

<h2>Se un erede abita nella casa</h2>
<p>Ogni comproprietario può usare il bene comune, ma non può impedire agli altri di farne pari uso. Se uno solo occupa la casa ed esclude gli altri, si può valutare la richiesta di un'indennità. È utile mettere per iscritto la richiesta di usare la casa, o di trovare un accordo.</p>

<h2>I documenti utili</h2>
<ul>
<li>Il testamento, se c'è, e la dichiarazione di successione.</li>
<li>Visura e planimetria catastale, atto di provenienza.</li>
<li>Le spese sostenute per la casa da ciascun erede.</li>
<li>I messaggi e le proposte già scambiate.</li>
</ul>
<p>Per conoscere le quote quando non c'è un testamento si può usare il <a href='/strumento-calcolo-quote-eredita'>calcolo delle quote di eredità</a>.</p>
""",
        "faq": [
            ("Un solo erede può bloccare la vendita della casa?", "Può rifiutarsi di firmare la vendita, ma non può impedire la divisione. Gli altri possono avviare la mediazione e poi chiedere al giudice di dividere il bene o, se non è divisibile, di disporne la vendita."),
            ("Posso vendere solo la mia quota?", "Sì. Se l'acquirente è un estraneo, però, la proposta con il prezzo va prima notificata agli altri coeredi, che hanno due mesi per esercitare la prelazione."),
            ("Serve una causa per dividere una casa ereditata?", "No, se tutti sono d'accordo: la divisione si fa con un atto davanti al notaio. In caso di disaccordo bisogna prima tentare la mediazione; la causa è l'ultima possibilità."),
        ],
        "fonti": [
            _f("Art. 713 c.c., facoltà di domandare la divisione", _CC, "713"),
            _f("Art. 720 c.c., immobili non divisibili", _CC, "720"),
            _f("Art. 732 c.c., diritto di prelazione", _CC, "732"),
            _f("Art. 1102 c.c., uso della cosa comune", _CC, "1102"),
            _f("Art. 784 c.p.c., domanda di divisione", _CPC, "784"),
            _f("Art. 5 D.Lgs. 28/2010, mediazione obbligatoria", "urn:nir:stato:decreto.legislativo:2010-03-04;28", "5"),
        ],
        "cta": ("Un erede blocca la vendita o la divisione?", "Lo Studio esamina quote e documenti, scrive agli altri eredi con una proposta e, se serve, assiste in mediazione prima di pensare a una causa."),
    },
    {
        "slug": "guida-sovraindebitamento-come-uscirne",
        "cat": "Debiti",
        "titolo": "Troppi debiti: come funziona il sovraindebitamento",
        "sommario": "Quando i debiti superano ciò che si può pagare: il piano del consumatore, la liquidazione controllata e l'esdebitazione. Chi può accedere e cosa serve.",
        "min": 6,
        "materia": ("attivita-crisi-impresa", "Sovraindebitamento e crisi d'impresa"),
        "corpo": """
<p><strong>In sintesi:</strong> chi non riesce più a pagare i propri debiti può rivolgersi al tribunale con una procedura prevista dal Codice della crisi. Il consumatore può proporre un <strong>piano</strong> con pagamento parziale e dilazionato. In alternativa c'è la <strong>liquidazione controllata</strong> dei beni, che dopo tre anni può portare alla liberazione dai debiti rimasti. Chi non ha nulla da offrire può chiedere, una sola volta, l'esdebitazione dell'incapiente. Non è un diritto automatico: il giudice verifica anche il comportamento di chi chiede.</p>

<h2>Chi può accedere</h2>
<p>Le procedure sono pensate per consumatori, professionisti, piccoli imprenditori, imprenditori agricoli e altri debitori ai quali non si applica la liquidazione giudiziale, cioè il vecchio fallimento. Occorre trovarsi in uno stato di crisi o di insolvenza: una rata in ritardo non basta.</p>

<h2>Le strade possibili</h2>
<h3>Il piano di ristrutturazione dei debiti del consumatore</h3>
<p>Il consumatore propone ai creditori tempi e modi di pagamento, anche solo parziale. Il piano può comprendere i prestiti con cessione del quinto. A certe condizioni permette di continuare a pagare il mutuo sull'abitazione principale. Su richiesta, il giudice può sospendere i pignoramenti che mettono a rischio il piano.</p>
<h3>Il concordato minore</h3>
<p>È la procedura per professionisti e piccole imprese, soprattutto se l'attività può proseguire.</p>
<h3>La liquidazione controllata</h3>
<p>I beni vengono liquidati per pagare i creditori. Restano escluse le cose che la legge dichiara impignorabili e la parte di reddito che il giudice ritiene necessaria al mantenimento della famiglia. La liberazione dai debiti residui può arrivare alla chiusura della procedura o già dopo <strong>tre anni</strong> dall'apertura.</p>
<h3>L'esdebitazione dell'incapiente</h3>
<p>Riguarda la persona fisica meritevole che non può offrire nulla ai creditori, nemmeno in prospettiva. Si può ottenere una sola volta. Se nei tre anni successivi arrivano nuove entrate rilevanti, il debito può tornare esigibile nei limiti previsti dalla legge.</p>

<h2>Quando non è possibile</h2>
<ul>
<li>Se i debiti sono stati causati con colpa grave, malafede o frode.</li>
<li>Se si è già ottenuta l'esdebitazione nei cinque anni precedenti, o per due volte.</li>
</ul>
<p>Non si cancellano comunque gli obblighi di mantenimento e alimentari, i risarcimenti da fatto illecito e le sanzioni penali e amministrative pecuniarie che non siano accessorie a debiti estinti. Inoltre i creditori possono ancora rivolgersi a garanti e coobbligati.</p>

<h2>Procedura o accordo con i creditori?</h2>
<p>Se i creditori sono pochi e si dispone di una somma, anche con l'aiuto dei familiari, un <a href='/guida-saldo-e-stralcio-banche-finanziarie'>saldo e stralcio</a> può essere più semplice e veloce. Quando i debiti sono molti, o ci sono già pignoramenti, una procedura che li comprenda tutti può essere preferibile. La scelta dipende da redditi, beni e origine dei debiti.</p>

<h2>Come si comincia</h2>
<p>La procedura coinvolge un Organismo di composizione della crisi (OCC), che esamina la situazione e prepara la relazione per il giudice. Conviene raccogliere:</p>
<ul>
<li>l'elenco dei creditori e degli importi, con contratti e solleciti;</li>
<li>le dichiarazioni dei redditi degli ultimi tre anni e le buste paga;</li>
<li>l'elenco di case, auto, conti e altri beni;</li>
<li>gli atti importanti degli ultimi cinque anni, come vendite e donazioni;</li>
<li>le spese necessarie della famiglia;</li>
<li>gli atti di precetto, i pignoramenti e le cartelle ricevuti.</li>
</ul>

<h2>Errori da evitare</h2>
<ul>
<li>Chiedere nuovi prestiti per pagare i vecchi.</li>
<li>Vendere o donare beni prima di avere un parere: può pregiudicare la procedura.</li>
<li>Pagare chi promette la cancellazione certa dei debiti: nessuno può garantirla prima della decisione del giudice.</li>
</ul>
""",
        "faq": [
            ("Con il sovraindebitamento si perde la casa?", "Dipende dalla procedura. Il piano del consumatore può prevedere, a certe condizioni, di continuare a pagare il mutuo sull'abitazione principale. Nella liquidazione controllata, invece, gli immobili di regola rientrano tra i beni da liquidare."),
            ("Si possono includere i debiti con il Fisco?", "La procedura riguarda l'insieme dei debiti, compresi di regola quelli fiscali. Alcune sanzioni possono restare dovute. Cartelle e avvisi vanno esaminati uno per uno."),
            ("I pignoramenti in corso si fermano?", "Non automaticamente con la sola richiesta di informazioni. Nel piano del consumatore il giudice, su istanza del debitore, può sospendere le esecuzioni che mettono a rischio il piano."),
        ],
        "fonti": [
            _f("Art. 2 Codice della crisi, definizione di sovraindebitamento", _CCII, "2"),
            _f("Art. 67 Codice della crisi, ristrutturazione dei debiti del consumatore", _CCII, "67"),
            _f("Art. 69 Codice della crisi, condizioni ostative", _CCII, "69"),
            _f("Art. 70 Codice della crisi, omologazione e sospensione delle esecuzioni", _CCII, "70"),
            _f("Art. 74 Codice della crisi, concordato minore", _CCII, "74"),
            _f("Art. 268 Codice della crisi, liquidazione controllata", _CCII, "268"),
            _f("Art. 278 Codice della crisi, esdebitazione", _CCII, "278"),
            _f("Art. 282 Codice della crisi, esdebitazione dopo tre anni", _CCII, "282"),
            _f("Art. 283 Codice della crisi, debitore incapiente", _CCII, "283"),
        ],
        "cta": ("I debiti superano ciò che riesce a pagare?", "Con l'elenco dei creditori e i documenti sui redditi si valuta se tentare un accordo o una procedura di sovraindebitamento, e con quali prospettive."),
    },
]

for _da, _a in {
    "guida-assegno-mantenimento-figli": "guida-mantenimento-non-pagato",
    "guida-divorzio-tempi": "guida-mantenimento-non-pagato",
    "guida-affidamento-figli-condiviso-esclusivo": "guida-mantenimento-non-pagato",
    "guida-testamento-olografo": "guida-erede-non-vuole-vendere",
    "guida-eredita-con-debiti": "guida-erede-non-vuole-vendere",
    "guida-successioni-autoliquidazione-imposta": "guida-erede-non-vuole-vendere",
    "guida-pignoramento-stipendio-pensione": "guida-sovraindebitamento-come-uscirne",
    "guida-saldo-e-stralcio-banche-finanziarie": "guida-sovraindebitamento-come-uscirne",
}.items():
    APPROFONDIMENTI.setdefault(_da, []).insert(0, _a)

for _da, _a in {
    "guida-impugnare-delibera-condominiale": "guida-seconda-casa-montagna-condominio",
    "guida-affitti-brevi-regole": "guida-affitti-brevi-valle-d-aosta",
    "guida-incidente-sci-chi-paga": "guida-neve-dal-tetto-danni",
    "guida-incidente-stradale-cosa-fare": "guida-neve-dal-tetto-danni",
    "guida-erede-non-vuole-vendere": "guida-seconda-casa-montagna-condominio",
}.items():
    APPROFONDIMENTI.setdefault(_da, []).insert(0, _a)

# 31/12/2026: collegamenti pertinenti verso guide poco collegate
for _da, _a in [
    ("guida-diritti-inquilino", "guida-sfratto-per-morosita"),
    ("guida-deposito-cauzionale-affitto", "guida-sfratto-per-morosita"),
    ("guida-erede-non-vuole-vendere", "guida-usucapione-quando-si-diventa-proprietari"),
    ("guida-testamento-olografo", "guida-amministrazione-di-sostegno"),
    ("guida-pignoramento-stipendio-pensione", "guida-sovraindebitamento-come-uscirne"),
    ("guida-prestito-tra-privati", "guida-scrittura-privata-prestito"),
    ("guida-lavoro-stagionale-diritti", "guida-licenziamento-cosa-fare"),
]:
    if _a not in APPROFONDIMENTI.setdefault(_da, []):
        APPROFONDIMENTI[_da].append(_a)

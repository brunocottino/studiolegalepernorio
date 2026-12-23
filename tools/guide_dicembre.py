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

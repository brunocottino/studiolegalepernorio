# -*- coding: utf-8 -*-
"""Quindici nuove guide pratiche (novembre 2026).

Ogni guida: slug, categoria, titolo, sommario (per elenco e meta), minuti,
materia collegata, corpo HTML, FAQ.
"""

GUIDE = [
    # 1 -------------------------------------------------------------------
    {
        "slug": "guida-costo-separazione-consensuale",
        "cat": "Famiglia",
        "titolo": "Quanto costa una separazione consensuale nel 2027",
        "sommario": "Le voci di costo di una separazione consensuale in tribunale, con negoziazione assistita o in Comune: contributo unificato e compenso degli avvocati.",
        "min": 5,
        "materia": ("attivita-separazione-divorzio", "Separazione e divorzio"),
        "corpo": """
<p><strong>In sintesi:</strong> la separazione consensuale è la strada meno costosa. In tribunale si paga un contributo unificato di <strong>43 euro</strong>. Con la negoziazione assistita non ci sono tasse di iscrizione, ma ciascun coniuge ha il proprio avvocato. In Comune si paga solo un diritto fisso, non superiore a 16 euro, ma la procedura è possibile solo in casi limitati. La voce principale resta il compenso dell'avvocato, che va concordato con un preventivo scritto.</p>

<h2>Le tre strade e i loro costi</h2>
<h3>1. Ricorso congiunto in tribunale</h3>
<p>I coniugi presentano insieme un ricorso al Tribunale di Pavia, se vivono a Vigevano o in Lomellina, con le condizioni già concordate. Si paga il <strong>contributo unificato</strong>, in misura fissa e ridotta per i procedimenti consensuali; la marca per le anticipazioni forfettarie non è dovuta. Può bastare un solo avvocato per entrambi i coniugi, anche se spesso è preferibile che ciascuno abbia il proprio.</p>
<h3>2. Negoziazione assistita</h3>
<p>Ciascun coniuge ha il suo avvocato. L'accordo si firma in studio, viene trasmesso al Pubblico Ministero per il nulla osta (o l'autorizzazione, se ci sono figli minori, maggiorenni non autosufficienti o con disabilità grave) e poi all'ufficiale di stato civile. Non c'è contributo unificato e non ci sono udienze. I costi sono i compensi dei due avvocati.</p>
<h3>3. Accordo davanti al sindaco</h3>
<p>È la strada più economica, ma è possibile solo se non ci sono figli minori, maggiorenni non autosufficienti o con disabilità grave, e se l'accordo non contiene trasferimenti di beni. Si paga un diritto fisso al Comune, non superiore a 16 euro. L'assistenza dell'avvocato è facoltativa.</p>

<h2>Quanto si paga di contributo unificato</h2>
<table class="qt"><thead><tr><th>Procedura</th><th>Contributo unificato</th></tr></thead><tbody>
<tr><td>Separazione consensuale</td><td>43 €</td></tr>
<tr><td>Divorzio congiunto</td><td>43 €</td></tr>
<tr><td>Separazione consensuale e divorzio congiunto nello stesso ricorso</td><td>43 € + 43 €</td></tr>
<tr><td>Separazione giudiziale</td><td>98 €</td></tr>
<tr><td>Negoziazione assistita</td><td>Non dovuto</td></tr>
</tbody></table>
<p>Gli importi in tribunale sono quelli della <a href="https://tribunale-pavia.giustizia.it/resources/cms/documents/Tabella_contributi_unificati_procedimenti_in_materia_di_famiglia_1.pdf" target="_blank" rel="noopener">tabella del Tribunale di Pavia</a>, che segue la circolare ministeriale del 19 dicembre 2024. Corrispondono all'art. 13 del D.P.R. 115/2002 nel testo in vigore dal 1° gennaio 2027. Vanno confermati al momento del deposito.</p>

<h2>Da cosa dipende il compenso dell'avvocato</h2>
<ul>
<li><strong>Quanto è già definito l'accordo</strong>: se le condizioni vanno ancora negoziate, servono più incontri.</li>
<li><strong>Figli</strong>: calendario, mantenimento, spese straordinarie richiedono un piano dettagliato.</li>
<li><strong>Patrimonio</strong>: case cointestate, mutui, trasferimenti di immobili o quote aumentano il lavoro e possono richiedere un notaio.</li>
<li><strong>Divorzio nello stesso ricorso</strong>: dopo la Riforma Cartabia si può chiedere anche il divorzio, con un risparmio complessivo rispetto a due procedure separate.</li>
</ul>
<p>I riferimenti per i compensi sono i parametri forensi ministeriali, ma avvocato e cliente possono concordare un importo fisso. La legge impone il preventivo scritto: lo Studio lo consegna prima di iniziare. Per approfondire: <a href="/costi-avvocato">quanto costa un avvocato</a>.</p>

<h2>Le spese che si dimenticano</h2>
<ul>
<li>Il <strong>notaio</strong>, se si trasferisce la casa o una quota a un coniuge o ai figli.</li>
<li>Le <strong>imposte sui trasferimenti</strong>: gli atti legati alla separazione godono di esenzioni fiscali, ma vanno verificate caso per caso.</li>
<li>Il <strong>cambio di intestazione</strong> di utenze, mutuo, assicurazioni.</li>
</ul>

<blockquote>Più l'accordo è chiaro prima del deposito, meno costa la separazione. E meno rischia di tornare in tribunale dopo.</blockquote>
""",
        "faq": [
            ("Basta un solo avvocato per la separazione consensuale?", "In tribunale sì, con ricorso congiunto. Nella negoziazione assistita invece ogni coniuge deve avere il proprio avvocato."),
            ("La separazione in Comune è gratis?", "Si paga solo un diritto fisso, non superiore a 16 euro. Però è possibile solo senza figli minori o non autosufficienti e senza trasferimenti di beni."),
            ("Conviene chiedere subito anche il divorzio?", "Spesso sì: con un'unica domanda si risparmia una seconda procedura. Va valutato se gli accordi sono stabili nel tempo."),
        ],
    },
    # 2 -------------------------------------------------------------------
    {
        "slug": "guida-casa-familiare-separazione",
        "cat": "Famiglia",
        "titolo": "Separazione: chi resta nella casa familiare",
        "sommario": "La casa va al genitore con cui vivono i figli, anche se non è il proprietario. Quando si perde l'assegnazione, cosa succede al mutuo e senza figli.",
        "min": 5,
        "materia": ("attivita-separazione-divorzio", "Separazione e divorzio"),
        "corpo": """
<p><strong>In sintesi:</strong> la casa familiare si assegna tenendo conto prima di tutto dell'interesse dei figli. Di regola resta al genitore con cui i figli vivono prevalentemente, chiunque sia il proprietario. Senza figli, o con figli economicamente indipendenti, il giudice non assegna la casa: valgono le regole ordinarie della proprietà.</p>

<h2>La regola: conta l'interesse dei figli</h2>
<p>L'art. 337-sexies del codice civile stabilisce che il godimento della casa familiare è attribuito tenendo prioritariamente conto dell'interesse dei figli. L'obiettivo è non sradicarli dall'ambiente in cui sono cresciuti. Per questo la casa va normalmente al genitore collocatario, anche se l'immobile è dell'altro genitore, dei suoi genitori o di entrambi i coniugi.</p>
<p>L'assegnazione <strong>non trasferisce la proprietà</strong>: dà solo il diritto di abitare la casa con i figli. Il giudice ne tiene conto quando stabilisce gli assegni, perché abitare gratis una casa ha un valore economico.</p>

<h2>E se non ci sono figli?</h2>
<p>Senza figli minori o maggiorenni non autosufficienti la casa non viene assegnata. Se è di proprietà di un solo coniuge, resta a lui. Se è cointestata, i coniugi devono accordarsi: uno compra la quota dell'altro, la vendono, oppure si arriva alla divisione giudiziale.</p>

<h2>Quando si perde l'assegnazione</h2>
<ul>
<li>Se l'assegnatario <strong>non abita</strong> o smette di abitare stabilmente nella casa.</li>
<li>Se i figli diventano <strong>economicamente autosufficienti</strong> o vanno a vivere altrove.</li>
<li>Se l'assegnatario inizia una <strong>convivenza</strong> o si risposa. La revoca però non è automatica: il giudice valuta se resta nell'interesse dei figli.</li>
</ul>

<h2>Il mutuo chi lo paga?</h2>
<p>Verso la banca il mutuo resta a carico di chi l'ha firmato, indipendentemente dall'assegnazione. Tra i coniugi, invece, l'accordo di separazione o il giudice possono stabilire chi sostiene le rate e come incidono sul mantenimento. È uno dei punti da scrivere con più precisione nell'accordo.</p>

<h2>La casa in affitto</h2>
<p>Se la casa familiare è in affitto, al coniuge assegnatario si trasferisce il contratto di locazione. Il proprietario non può opporsi.</p>
""",
        "faq": [
            ("La casa è dei miei genitori: può essere assegnata a mia moglie?", "Se era stata concessa in comodato come casa familiare, sì: l'assegnazione può durare finché c'è l'esigenza abitativa dei figli. Va verificato il tipo di comodato."),
            ("Chi paga le spese condominiali dopo l'assegnazione?", "Di regola le spese ordinarie spettano a chi abita la casa; quelle straordinarie al proprietario. L'accordo può prevedere diversamente."),
            ("L'assegnazione vale anche verso chi compra la casa?", "Sì, se il provvedimento è trascritto nei registri immobiliari è opponibile ai terzi acquirenti."),
        ],
    },
    # 3 -------------------------------------------------------------------
    {
        "slug": "guida-assegno-mantenimento-figli",
        "cat": "Famiglia",
        "titolo": "Assegno di mantenimento per i figli: come si calcola",
        "sommario": "Non esiste una tabella fissa: i criteri del codice civile, le spese straordinarie, l'adeguamento ISTAT e fino a quando si paga per i figli maggiorenni.",
        "min": 6,
        "materia": ("attivita-affidamento-minori", "Affidamento dei minori"),
        "corpo": """
<p><strong>In sintesi:</strong> non esiste una formula di legge. Il giudice, o i genitori nell'accordo, determina l'assegno in base alle esigenze dei figli, al tenore di vita goduto, ai tempi di permanenza presso ciascun genitore e ai redditi di entrambi. All'assegno mensile si aggiungono le spese straordinarie, di solito divise al 50% o in proporzione ai redditi.</p>

<h2>I criteri dell'art. 337-ter c.c.</h2>
<ul>
<li>Le <strong>esigenze attuali</strong> del figlio: età, scuola, salute, attività.</li>
<li>Il <strong>tenore di vita</strong> goduto quando viveva con entrambi i genitori.</li>
<li>I <strong>tempi di permanenza</strong> presso ciascun genitore.</li>
<li>Le <strong>risorse economiche</strong> di entrambi i genitori.</li>
<li>La <strong>valenza economica dei compiti domestici e di cura</strong> assunti da ciascuno.</li>
</ul>
<p>Anche con l'affidamento condiviso l'assegno è la regola: il genitore con cui il figlio vive di più sostiene direttamente le spese quotidiane, l'altro contribuisce versandogli una somma mensile.</p>

<h2>Ordinarie e straordinarie</h2>
<p>L'assegno copre le spese ordinarie: vitto, abbigliamento, utenze, spese scolastiche correnti. Le <strong>spese straordinarie</strong> sono imprevedibili o rilevanti: cure mediche e dentistiche non coperte dal servizio sanitario, gite e viaggi di studio, attività sportive, libri di testo, corsi. Molti tribunali hanno protocolli che le elencano e dicono quali richiedono il consenso preventivo dell'altro genitore.</p>

<h2>Adeguamento e modifica</h2>
<p>L'assegno si rivaluta ogni anno secondo l'indice ISTAT, anche se l'accordo non lo dice. Se cambiano in modo significativo le condizioni, come la perdita del lavoro, un nuovo figlio o un trasferimento del figlio, si può chiedere la <strong>modifica</strong> al tribunale. Smettere di pagare di propria iniziativa, invece, espone al pignoramento e a conseguenze penali.</p>

<h2>Figli maggiorenni</h2>
<p>L'obbligo non cessa con i 18 anni: dura finché il figlio non è economicamente indipendente o finché il mancato raggiungimento dell'indipendenza non dipende da sua colpa. Il giudice può disporre che l'assegno sia versato direttamente al figlio maggiorenne.</p>

<h2>Se l'assegno non viene pagato</h2>
<p>Si può chiedere al datore di lavoro dell'obbligato di versare direttamente l'importo, oppure procedere con pignoramento. Il mancato pagamento può integrare il reato di violazione degli obblighi di assistenza familiare.</p>
""",
        "faq": [
            ("Alimenti e mantenimento dei figli sono la stessa cosa?", "No, anche se nel linguaggio comune si dice \"alimenti per i figli\". Il mantenimento dei figli copre tutte le loro esigenze, in proporzione ai redditi dei genitori (art. 337-ter c.c.). Gli alimenti in senso tecnico spettano invece a chi è in stato di bisogno e non può provvedere a sé stesso (art. 438 c.c.)."),
            ("Esiste una percentuale fissa dello stipendio?", "No. Alcuni tribunali usano tabelle orientative, ma il giudice decide caso per caso secondo i criteri dell'art. 337-ter c.c."),
            ("Se i figli stanno metà tempo con ciascuno si paga l'assegno?", "Può non esserci, se i redditi sono simili. Se sono molto diversi, il genitore più forte economicamente può dover comunque contribuire."),
            ("Le spese straordinarie vanno sempre concordate?", "Quelle non urgenti e rilevanti di regola sì. I protocolli dei tribunali indicano quali richiedono il consenso preventivo."),
        ],
    },
    # 4 -------------------------------------------------------------------
    {
        "slug": "guida-fine-convivenza-diritti",
        "cat": "Famiglia",
        "titolo": "Fine della convivenza: cosa spetta a ciascuno",
        "sommario": "Conviventi non sposati: casa, beni, alimenti, figli. Cosa prevede la legge Cirinnà e perché un contratto di convivenza può evitare liti.",
        "min": 5,
        "materia": ("attivita-unioni-civili", "Unioni civili e convivenze"),
        "corpo": """
<p><strong>In sintesi:</strong> quando finisce una convivenza non c'è separazione né assegno di mantenimento per l'ex partner. Ognuno tiene i beni intestati a sé. Il convivente in stato di bisogno può però chiedere gli alimenti per un periodo limitato. Per i figli valgono esattamente le stesse regole dei genitori sposati.</p>

<h2>Chi sono i conviventi di fatto</h2>
<p>La legge 76/2016 riconosce come conviventi di fatto due persone maggiorenni unite stabilmente da legami affettivi di coppia e di reciproca assistenza, non vincolate da parentela, affinità o adozione, da matrimonio o da unione civile. La convivenza si dimostra di solito con la dichiarazione anagrafica al Comune di residenza.</p>

<h2>La casa</h2>
<ul>
<li>Se la casa è di <strong>uno solo</strong>, alla fine della convivenza l'altro non ha diritto di restarvi, salvo che ci siano figli: in quel caso il giudice può assegnarla al genitore con cui vivono, come per le coppie sposate.</li>
<li>Se è in <strong>affitto</strong> intestato a uno solo, l'altro non subentra in modo automatico; in caso di morte del conduttore, o se questi recede dal contratto, il convivente di fatto può succedergli.</li>
<li>In caso di <strong>morte</strong> del convivente proprietario, il superstite può continuare ad abitare la casa per un periodo da due a cinque anni, a seconda della durata della convivenza.</li>
</ul>

<h2>I beni e il denaro</h2>
<p>Tra conviventi non c'è comunione dei beni, a meno che non l'abbiano scelta con un contratto di convivenza. Conta l'intestazione. Chi ha contribuito in modo rilevante all'acquisto di un bene intestato all'altro, oltre i normali doveri di contribuzione, può in certi casi chiedere la restituzione. Sono cause complesse e dipendono molto dalle prove: bonifici, causali, scritture.</p>

<h2>Gli alimenti</h2>
<p>Se un ex convivente è in stato di bisogno e non è in grado di mantenersi, il giudice può riconoscergli gli <strong>alimenti</strong>, per un periodo proporzionato alla durata della convivenza. Non si tratta di un mantenimento, ma del minimo necessario per vivere.</p>

<h2>I figli</h2>
<p>Affidamento, collocamento, mantenimento e assegnazione della casa seguono le stesse regole dei figli di genitori sposati. Il procedimento si svolge davanti al tribunale ordinario. Vedi la <a href="/guida-affidamento-figli-condiviso-esclusivo">guida sull'affidamento</a>.</p>

<h2>Il contratto di convivenza</h2>
<p>Con un contratto redatto da un avvocato o da un notaio, i conviventi possono regolare la contribuzione alle spese, il regime dei beni e cosa succede in caso di separazione. Va registrato all'anagrafe. È il modo più semplice per prevenire liti.</p>
""",
        "faq": [
            ("Il mio ex convivente deve mantenermi?", "No, non esiste un assegno di mantenimento tra ex conviventi. Possono spettare solo gli alimenti, se c'è stato di bisogno, per un periodo limitato."),
            ("Ho pagato parte della casa intestata al mio compagno: posso riavere i soldi?", "In alcuni casi sì, se il contributo ha superato i normali doveri della convivenza. Servono prove documentali: va valutato con un avvocato."),
            ("Serve il tribunale per l'affidamento dei figli se non eravamo sposati?", "Se c'è accordo si può depositare un ricorso congiunto o usare la negoziazione assistita; in mancanza di accordo decide il giudice."),
        ],
    },
    # 5 -------------------------------------------------------------------
    {
        "slug": "guida-divorzio-tempi",
        "cat": "Famiglia",
        "titolo": "Divorzio: quanto tempo serve dopo la separazione",
        "sommario": "Sei mesi o un anno dalla separazione, da quando si contano, e quanto dura poi la procedura: congiunta, giudiziale o con negoziazione assistita.",
        "min": 4,
        "materia": ("attivita-separazione-divorzio", "Separazione e divorzio"),
        "corpo": """
<p><strong>In sintesi:</strong> il divorzio si può chiedere dopo <strong>sei mesi</strong> di separazione consensuale o dopo <strong>dodici mesi</strong> di separazione giudiziale. I termini si contano dalla comparizione dei coniugi davanti al giudice nella separazione, o dalla data certificata dell'accordo di negoziazione assistita o di quello davanti al sindaco. Con la Riforma Cartabia la domanda di divorzio può essere proposta già insieme a quella di separazione.</p>

<h2>Da quando si contano i termini</h2>
<ul>
<li><strong>Separazione in tribunale</strong>: dalla prima udienza di comparizione dei coniugi davanti al presidente o al giudice.</li>
<li><strong>Negoziazione assistita</strong>: dalla data certificata nell'accordo.</li>
<li><strong>Accordo in Comune</strong>: dalla data dell'atto davanti all'ufficiale di stato civile.</li>
</ul>
<p>Se durante la separazione i coniugi tornano a convivere stabilmente, la separazione si interrompe e i termini ripartono da capo.</p>

<h2>Quanto dura la procedura di divorzio</h2>
<p>Il <strong>divorzio congiunto</strong>, con condizioni concordate, si chiude di regola in pochi mesi dal deposito del ricorso, spesso con una sola udienza o con trattazione scritta. Con la <strong>negoziazione assistita</strong> i tempi dipendono soprattutto dal nulla osta del Pubblico Ministero e sono in genere più brevi. Il <strong>divorzio giudiziale</strong>, quando c'è disaccordo su assegni o figli, può richiedere uno o più anni.</p>

<h2>Separazione e divorzio insieme</h2>
<p>Dal 2023 il ricorso di separazione può contenere anche la domanda di divorzio, che il giudice esamina quando sono decorsi i termini. È utile quando gli accordi sono stabili e si vuole evitare una seconda procedura. Ne parliamo nella <a href="/guida-separazione-divorzio-unica-domanda">guida dedicata</a>.</p>

<h2>Cosa cambia con il divorzio</h2>
<ul>
<li>Cessano gli effetti civili del matrimonio e si può contrarre un nuovo matrimonio.</li>
<li>L'ex coniuge perde i diritti successori, salvo l'eventuale assegno a carico dell'eredità se era titolare di assegno divorzile.</li>
<li>L'assegno divorzile, se spetta, ha funzione assistenziale, compensativa e perequativa: non serve a mantenere il tenore di vita matrimoniale.</li>
</ul>
""",
        "faq": [
            ("Se la separazione è stata giudiziale ma poi abbiamo trovato un accordo, quanto devo aspettare?", "Il termine è di sei mesi se la separazione giudiziale si è trasformata in consensuale; altrimenti dodici mesi dalla comparizione."),
            ("Il divorzio si può fare in Comune?", "Sì, alle stesse condizioni della separazione: senza figli minori o non autosufficienti e senza trasferimenti di beni."),
            ("Serve di nuovo andare in udienza?", "Nel divorzio congiunto spesso basta il deposito di note scritte; dipende dalle prassi del tribunale e dalla presenza di figli."),
        ],
    },
    # 6 -------------------------------------------------------------------
    {
        "slug": "guida-eredita-con-debiti",
        "cat": "Successioni",
        "titolo": "Eredità con debiti: rinunciare o accettare con beneficio d'inventario",
        "sommario": "Se il defunto lascia debiti, gli eredi non sono obbligati a pagarli. Rinuncia, beneficio d'inventario, termini e cosa succede ai figli di chi rinuncia.",
        "min": 6,
        "materia": ("attivita-successioni", "Successioni ed eredità"),
        "corpo": """
<p><strong>In sintesi:</strong> chi accetta l'eredità ne risponde anche con il proprio patrimonio, debiti compresi. Per evitarlo si può <strong>rinunciare</strong>, oppure <strong>accettare con beneficio d'inventario</strong>, cioè pagando i debiti solo fino al valore dei beni ereditati. Attenzione ai comportamenti che valgono come accettazione tacita e ai termini brevi per chi è nel possesso dei beni.</p>

<h2>Accettazione pura e semplice: il rischio</h2>
<p>L'accettazione può essere espressa, con un atto scritto, o <strong>tacita</strong>, cioè con comportamenti che presuppongono la volontà di accettare: vendere un bene ereditato, incassare crediti del defunto, riscuotere canoni, intestarsi l'auto. Chi accetta puramente e semplicemente confonde il proprio patrimonio con quello del defunto e risponde dei suoi debiti.</p>

<h2>La rinuncia</h2>
<ul>
<li>Si fa con dichiarazione davanti a un <strong>notaio</strong> o al <strong>cancelliere del tribunale</strong> del luogo di apertura della successione.</li>
<li>Chi rinuncia è come se non fosse mai stato erede: non riceve nulla e non paga nulla.</li>
<li>Al posto del rinunciante subentrano, per rappresentazione, i suoi <strong>figli</strong>. Se anche loro non vogliono l'eredità, devono rinunciare a loro volta; se sono minori serve l'autorizzazione del giudice tutelare.</li>
</ul>

<h2>Il beneficio d'inventario</h2>
<p>L'erede accetta, ma il patrimonio del defunto resta separato dal suo: i creditori del defunto vengono pagati solo con i beni ereditari. Serve una dichiarazione davanti a notaio o cancelliere e la redazione dell'<strong>inventario</strong>. È obbligatorio per i minori e per le persone sotto amministrazione di sostegno, quando previsto dal decreto di nomina.</p>
<p>Il beneficio è utile quando non si sa se l'attivo copre i debiti, per esempio quando c'è una casa ma anche un mutuo e debiti fiscali.</p>

<h2>I termini</h2>
<ul>
<li>Il diritto di accettare si prescrive in <strong>dieci anni</strong> dall'apertura della successione.</li>
<li>Chi è nel <strong>possesso dei beni</strong> ereditari, per esempio chi abitava con il defunto, deve fare l'inventario entro <strong>tre mesi</strong>, altrimenti è considerato erede puro e semplice.</li>
<li>Un creditore o un altro interessato può chiedere al giudice di fissare un termine entro cui l'erede deve dichiarare se accetta.</li>
</ul>

<h2>La dichiarazione di successione</h2>
<p>Chi rinuncia prima della scadenza non deve presentare la dichiarazione di successione. Per le regole fiscali vedi la <a href="/guida-successioni-autoliquidazione-imposta">guida sull'imposta di successione</a>.</p>
""",
        "faq": [
            ("Se rinuncio all'eredità posso tenere qualcosa del defunto?", "No. Ma restano fuori dall'eredità alcune somme, come il TFR non ancora pagato e le indennità previste dalla legge per i familiari, e le polizze vita con beneficiario designato."),
            ("I miei figli ereditano i debiti se rinuncio?", "Subentrano al suo posto e devono valutare a loro volta se rinunciare. Per i figli minori serve l'autorizzazione del giudice tutelare."),
            ("Ho pagato il funerale con i soldi del conto del defunto: ho accettato?", "Il pagamento delle spese funerarie di per sé non vale come accettazione tacita. Altri atti di disposizione sì: meglio chiedere prima."),
        ],
    },
    # 7 -------------------------------------------------------------------
    {
        "slug": "guida-testamento-olografo",
        "cat": "Successioni",
        "titolo": "Testamento olografo: come farlo valido",
        "sommario": "Scritto a mano, datato e firmato: i requisiti, gli errori più comuni, la quota di legittima che non si può toccare e dove conservarlo.",
        "min": 5,
        "materia": ("attivita-successioni", "Successioni ed eredità"),
        "corpo": """
<p><strong>In sintesi:</strong> il testamento olografo è valido se è <strong>scritto per intero a mano</strong> dal testatore, <strong>datato</strong> e <strong>firmato</strong>. Non servono testimoni né notaio. Non può però ledere la <strong>quota di legittima</strong> che la legge riserva a coniuge, figli e, in mancanza di figli, ai genitori.</p>

<h2>I tre requisiti</h2>
<ol>
<li><strong>Autografia</strong>: tutto il testo deve essere scritto di pugno dal testatore. Un testamento scritto al computer o da un'altra persona, anche se firmato, è nullo.</li>
<li><strong>Data</strong>: giorno, mese e anno. Serve a stabilire, tra più testamenti, qual è l'ultimo.</li>
<li><strong>Sottoscrizione</strong>: alla fine delle disposizioni, con nome e cognome o comunque in modo che identifichi con certezza il testatore.</li>
</ol>

<h2>La quota di legittima</h2>
<p>Una parte del patrimonio è riservata per legge ai familiari più stretti. Indicativamente:</p>
<ul>
<li>un figlio solo: metà del patrimonio; due o più figli: due terzi, divisi tra loro;</li>
<li>coniuge solo: metà, più il diritto di abitazione nella casa familiare;</li>
<li>coniuge e un figlio: un terzo ciascuno;</li>
<li>coniuge e due o più figli: un quarto al coniuge e la metà ai figli;</li>
<li>senza figli, genitori soli: un terzo; con il coniuge, un quarto ai genitori e metà al coniuge.</li>
</ul>
<p>Il resto è la <strong>quota disponibile</strong>, di cui si può disporre liberamente. Se il testamento lede la legittima non è nullo: i legittimari possono agire per ottenere la loro quota. Per sapere come si divide un'eredità senza testamento c'è il <a href="/strumento-calcolo-quote-eredita">calcolo delle quote</a>.</p>

<h2>Gli errori più frequenti</h2>
<ul>
<li>Parole come "lascio la casa a mio figlio" quando le case sono due: le disposizioni vanno scritte in modo che identifichino i beni senza dubbi.</li>
<li>Cancellature e aggiunte non firmate, che aprono contestazioni.</li>
<li>Testamenti congiunti, per esempio dei due coniugi nello stesso foglio: sono vietati.</li>
<li>Dimenticare di aggiornarlo dopo eventi importanti, come la nascita di un figlio o un divorzio.</li>
</ul>

<h2>Dove conservarlo</h2>
<p>Un testamento che nessuno trova non produce effetti. Si può affidare a una persona di fiducia o depositare presso un notaio. Dopo la morte, chi lo possiede deve portarlo a un notaio per la <strong>pubblicazione</strong>. In alternativa esiste il testamento pubblico, ricevuto dal notaio con due testimoni, più difficile da contestare.</p>
""",
        "faq": [
            ("Posso diseredare un figlio con il testamento?", "No: al figlio spetta comunque la quota di legittima. Può essere escluso solo in casi gravi di indegnità previsti dalla legge."),
            ("Il testamento olografo si può revocare?", "Sì, in ogni momento: con un nuovo testamento, con un atto notarile o distruggendolo."),
            ("Serve un avvocato per scriverlo?", "Non è obbligatorio, ma un controllo preventivo evita nullità e contestazioni, soprattutto se ci sono più figli o beni di valore."),
        ],
    },
    # 8 -------------------------------------------------------------------
    {
        "slug": "guida-deposito-cauzionale-affitto",
        "cat": "Locazioni",
        "titolo": "Deposito cauzionale: quando il proprietario deve restituirlo",
        "sommario": "Massimo tre mensilità, interessi ogni anno, restituzione a fine contratto. Cosa può trattenere il locatore e come recuperarlo se non lo rende.",
        "min": 4,
        "materia": ("attivita-locazioni-comodato", "Locazioni e comodato"),
        "corpo": """
<p><strong>In sintesi:</strong> nelle locazioni abitative il deposito cauzionale non può superare <strong>tre mensilità</strong> del canone e produce <strong>interessi legali</strong> a favore dell'inquilino. A fine contratto va restituito, salvo che il proprietario dimostri danni oltre l'uso normale o canoni e oneri non pagati.</p>

<h2>Le regole</h2>
<ul>
<li>Importo massimo: <strong>tre mensilità</strong> (art. 11 della legge 392/1978).</li>
<li>Gli <strong>interessi legali</strong> vanno corrisposti all'inquilino alla fine di ogni anno.</li>
<li>Una clausola che dice che il deposito non produce interessi è nulla.</li>
</ul>
__INT_DEPOSITO__

<h2>Cosa può trattenere il proprietario</h2>
<p>Il deposito garantisce gli obblighi dell'inquilino. Il proprietario può trattenere somme per:</p>
<ul>
<li>canoni e oneri condominiali non pagati;</li>
<li><strong>danni</strong> all'immobile che vanno oltre il normale deterioramento d'uso.</li>
</ul>
<p>Non può trattenere nulla per l'usura normale: pareti da ritinteggiare dopo anni, piccoli segni sui pavimenti, elettrodomestici invecchiati. L'inquilino deve restituire l'immobile nello stato in cui l'ha ricevuto, salvo il deterioramento derivante dall'uso conforme al contratto (art. 1590 c.c.). Per questo è utile un <strong>verbale con foto</strong> all'ingresso e all'uscita.</p>

<h2>Se il deposito non viene restituito</h2>
<ol>
<li>Lettera di <strong>diffida</strong>, anche via PEC, con un termine per la restituzione.</li>
<li>Se ci sono contestazioni su danni o spese, conviene un confronto con documenti e foto.</li>
<li>In mancanza di risposta, un <strong>decreto ingiuntivo</strong> sulla base del contratto e della prova del versamento. Nelle locazioni la mediazione è obbligatoria prima di una causa ordinaria.</li>
</ol>

<h2>Deposito e ultimi canoni</h2>
<p>Molti inquilini smettono di pagare gli ultimi mesi "scalandoli" dal deposito. Non è consentito senza l'accordo del proprietario, e lo espone a uno sfratto per morosità. Meglio un accordo scritto.</p>
""",
        "faq": [
            ("Il deposito può essere di sei mesi in un affitto per abitazione?", "No, nelle locazioni abitative il massimo è tre mensilità. Per le locazioni a uso diverso la disciplina è diversa e va verificata."),
            ("Entro quanto va restituito?", "Alla riconsegna dell'immobile, dopo la verifica del suo stato. Un ritardo ingiustificato fa maturare gli interessi e consente di agire per il recupero."),
            ("Posso non pagare l'ultimo mese e usare il deposito?", "Solo con l'accordo scritto del proprietario. Altrimenti è morosità."),
        ],
    },
    # 9 -------------------------------------------------------------------
    {
        "slug": "guida-diritti-inquilino",
        "cat": "Locazioni",
        "titolo": "Il padrone di casa può entrare in casa? I diritti dell'inquilino",
        "sommario": "Visite, riparazioni, recesso anticipato: cosa può fare il proprietario e cosa no durante l'affitto, e chi paga le manutenzioni.",
        "min": 4,
        "materia": ("attivita-locazioni-comodato", "Locazioni e comodato"),
        "corpo": """
<p><strong>In sintesi:</strong> durante la locazione la casa è nella disponibilità dell'inquilino. Il proprietario <strong>non può entrare senza il suo consenso</strong>, nemmeno se ha le chiavi. Può visitarla solo nei limiti previsti dal contratto, con preavviso. Le riparazioni di piccola manutenzione spettano all'inquilino, le altre al proprietario.</p>

<h2>Entrare in casa: no senza consenso</h2>
<p>Con il contratto di locazione il proprietario cede il godimento dell'immobile. Entrare senza il consenso dell'inquilino può costituire <strong>violazione di domicilio</strong>, reato previsto dall'art. 614 del codice penale. Molti contratti prevedono una clausola di visita: per controlli, riparazioni o per mostrare la casa a futuri acquirenti o inquilini, con preavviso e in orari concordati. In assenza di clausola si decide insieme, secondo buona fede.</p>

<h2>Chi paga le riparazioni</h2>
<ul>
<li><strong>Piccola manutenzione</strong>: a carico dell'inquilino. Sono le riparazioni dovute all'uso, come rubinetti, interruttori, serrature (art. 1609 c.c.).</li>
<li><strong>Riparazioni straordinarie</strong> e quelle non dovute all'uso: a carico del proprietario, come caldaia da sostituire, infiltrazioni, impianti non a norma (art. 1576 c.c.).</li>
<li>Se il proprietario non interviene su riparazioni urgenti, l'inquilino può provvedere e chiedere il rimborso, avvisandolo subito.</li>
</ul>

<h2>Recesso anticipato dell'inquilino</h2>
<p>Nei contratti abitativi l'inquilino può recedere per <strong>gravi motivi</strong>, sopravvenuti e non prevedibili, con <strong>sei mesi</strong> di preavviso. Molti contratti prevedono anche il recesso libero con preavviso. Il proprietario invece non può recedere liberamente prima della scadenza: alla prima scadenza può disdire solo per i motivi previsti dalla legge.</p>

<h2>Aumenti del canone</h2>
<p>Il canone si aggiorna solo se il contratto lo prevede, di regola in base all'indice ISTAT. Aumenti diversi richiedono l'accordo dell'inquilino.</p>

<h2>Contratto non registrato</h2>
<p>Il contratto va registrato entro 30 giorni a cura del proprietario. Le conseguenze di un contratto non registrato o con canone dichiarato inferiore a quello reale vanno valutate caso per caso.</p>
""",
        "faq": [
            ("Il proprietario può cambiare la serratura se non pago?", "No. Per riavere l'immobile deve passare per lo sfratto. Cambiare la serratura o staccare le utenze è illegittimo."),
            ("Chi paga la manutenzione della caldaia?", "La manutenzione ordinaria e il controllo periodico spettano all'inquilino; la sostituzione o le riparazioni straordinarie al proprietario."),
            ("Posso andarmene prima se trovo lavoro in un'altra città?", "Un trasferimento di lavoro imprevisto è normalmente un grave motivo: serve il preavviso di sei mesi, salvo patti più favorevoli nel contratto."),
        ],
    },
    # 10 ------------------------------------------------------------------
    {
        "slug": "guida-licenziamento-cosa-fare",
        "cat": "Lavoro",
        "titolo": "Licenziamento: cosa fare nei primi 60 giorni",
        "sommario": "Il termine di 60 giorni per impugnare, i 180 per andare dal giudice, la NASpI e i documenti da conservare. Le prime mosse dopo la lettera.",
        "min": 5,
        "materia": ("attivita-lavoro", "Diritto del lavoro"),
        "corpo": """
<p><strong>In sintesi:</strong> chi riceve un licenziamento ha <strong>60 giorni</strong> per impugnarlo per iscritto, anche con una semplice lettera. Poi ha <strong>180 giorni</strong> per depositare il ricorso in tribunale o chiedere il tentativo di conciliazione. Se si lasciano scadere i termini, il licenziamento non è più contestabile, anche se era illegittimo.</p>

<h2>1. Controllare la lettera</h2>
<ul>
<li>Il licenziamento deve essere <strong>scritto</strong>: quello solo orale è inefficace.</li>
<li>Deve indicare i <strong>motivi</strong>. Nel licenziamento disciplinare deve essere preceduto dalla contestazione dell'addebito e dalla possibilità di difendersi.</li>
<li>Conservare la busta o la ricevuta: dalla data di ricezione decorrono i termini.</li>
</ul>

<h2>2. Impugnare entro 60 giorni</h2>
<p>L'impugnazione è un atto scritto, anche stragiudiziale, con cui si contesta il licenziamento. Può essere fatta dal lavoratore, dal sindacato o dall'avvocato, via raccomandata o PEC. Non serve motivarla nel dettaglio. È un passaggio semplice ma decisivo.</p>

<h2>3. Ricorso entro 180 giorni</h2>
<p>Entro 180 giorni dall'impugnazione bisogna depositare il ricorso al tribunale, sezione lavoro, oppure comunicare al datore la richiesta di conciliazione o arbitrato. La causa di lavoro ha un rito veloce e, nella maggior parte dei casi, il lavoratore non paga il contributo unificato se ha un reddito sotto una certa soglia.</p>

<h2>4. Le tutele</h2>
<p>Le conseguenze di un licenziamento illegittimo dipendono dalla data di assunzione, dalle dimensioni dell'azienda e dal tipo di vizio. Si va dal reintegro nel posto di lavoro a un'indennità economica. Le regole sono cambiate più volte, anche per effetto delle sentenze della Corte costituzionale: per questo la valutazione va fatta sul caso concreto.</p>

<h2>5. NASpI e documenti</h2>
<ul>
<li>La domanda di <strong>NASpI</strong> all'INPS va presentata entro <strong>68 giorni</strong> dalla cessazione del rapporto. Impugnare il licenziamento non impedisce di chiederla.</li>
<li>Conservare buste paga, contratto, comunicazioni, turni, messaggi di lavoro.</li>
<li>Controllare che TFR, ferie non godute e ultime retribuzioni siano pagati correttamente.</li>
</ul>

<h2>E le dimissioni?</h2>
<p>Le dimissioni si danno solo in via telematica, con la procedura del Ministero del Lavoro. Se si dimettono per giusta causa, per esempio per stipendi non pagati, si ha diritto alla NASpI.</p>
""",
        "faq": [
            ("Basta una mail per impugnare il licenziamento?", "Serve un atto scritto che arrivi al datore di lavoro con data certa: raccomandata A/R o PEC sono le forme più sicure."),
            ("Se impugno perdo la NASpI?", "No. La NASpI si può chiedere comunque, entro 68 giorni dalla cessazione."),
            ("Il datore mi offre una somma per chiudere: conviene?", "Dipende dalle possibilità di vincere la causa e dalle tutele applicabili. Un accordo va firmato in sede protetta per essere definitivo."),
        ],
    },
    # 11 ------------------------------------------------------------------
    {
        "slug": "guida-incidente-stradale-cosa-fare",
        "cat": "Sinistri",
        "titolo": "Incidente stradale: cosa fare con l'assicurazione",
        "sommario": "Constatazione amichevole, denuncia entro tre giorni, risarcimento diretto, tempi dell'offerta e prescrizione. La guida passo per passo.",
        "min": 5,
        "materia": ("attivita-sinistri-responsabilita", "Sinistri e responsabilità"),
        "corpo": """
<p><strong>In sintesi:</strong> dopo un incidente bisogna compilare, se possibile, il modulo di <strong>constatazione amichevole</strong> e denunciare il sinistro alla propria assicurazione entro <strong>tre giorni</strong>. Se gli unici coinvolti sono due veicoli assicurati, di regola si chiede il risarcimento alla <strong>propria</strong> compagnia. Il diritto al risarcimento si prescrive in <strong>due anni</strong>.</p>

<h2>Sul posto</h2>
<ul>
<li>Mettere in sicurezza le persone e il veicolo; se ci sono feriti, chiamare il 112.</li>
<li>Scambiarsi i dati: targhe, assicurazioni, patenti.</li>
<li>Compilare il <strong>modulo CAI</strong>. Se entrambi lo firmano, i tempi per l'offerta si riducono.</li>
<li>Fotografare veicoli, posizione, segnaletica; annotare nomi e numeri di eventuali testimoni.</li>
</ul>

<h2>Dopo l'incidente</h2>
<ol>
<li><strong>Denuncia</strong> alla propria assicurazione entro tre giorni.</li>
<li><strong>Richiesta di risarcimento</strong> con raccomandata o PEC: alla propria compagnia in caso di risarcimento diretto, altrimenti a quella del responsabile.</li>
<li><strong>Perizia</strong>: il veicolo deve restare a disposizione per l'ispezione per alcuni giorni prima delle riparazioni.</li>
<li>In caso di <strong>lesioni</strong>: referto del pronto soccorso, certificati medici, spese sostenute. Senza documentazione medica è difficile ottenere il risarcimento.</li>
</ol>

<h2>I tempi della compagnia</h2>
<ul>
<li><strong>60 giorni</strong> per formulare l'offerta per i danni al veicolo e alle cose;</li>
<li><strong>30 giorni</strong> se il modulo CAI è firmato da entrambi i conducenti;</li>
<li><strong>90 giorni</strong> in caso di lesioni personali.</li>
</ul>
<p>Si può accettare l'offerta, accettarla come acconto o rifiutarla. Prima di firmare una quietanza "a saldo" conviene valutare se l'importo copre davvero tutti i danni, comprese le lesioni.</p>

<h2>Quando serve un avvocato</h2>
<p>Quando la responsabilità è contestata, quando ci sono lesioni, quando l'offerta è bassa o non arriva. Le spese di assistenza legale possono in parte essere riconosciute nel risarcimento. Nelle controversie sul risarcimento da circolazione stradale, prima della causa, è obbligatoria la negoziazione assistita.</p>
""",
        "faq": [
            ("Se l'altro conducente non vuole firmare il CAI?", "Si compila comunque per la propria parte e si fa la denuncia. Foto, testimoni e un eventuale verbale delle forze dell'ordine diventano decisivi."),
            ("Entro quanto si prescrive il risarcimento?", "In due anni dal sinistro per i danni da circolazione stradale. Una richiesta scritta interrompe la prescrizione."),
            ("Posso far riparare l'auto subito?", "Meglio aspettare la perizia o il termine previsto per l'ispezione, altrimenti la compagnia può contestare l'entità del danno."),
        ],
    },
    # 12 ------------------------------------------------------------------
    {
        "slug": "guida-prestito-tra-privati",
        "cat": "Crediti",
        "titolo": "Prestito non restituito tra privati: come recuperarlo",
        "sommario": "Come provare il prestito, la diffida, la negoziazione assistita obbligatoria fino a 50.000 euro e il decreto ingiuntivo. E la prescrizione di dieci anni.",
        "min": 5,
        "materia": ("attivita-recupero-crediti", "Recupero crediti ed esecuzioni"),
        "corpo": """
<p><strong>In sintesi:</strong> per recuperare un prestito tra privati il punto decisivo è la <strong>prova</strong> dell'obbligo di restituire: una scrittura firmata o messaggi in cui il debitore lo riconosce. Il bonifico, anche con causale, prova il versamento e aiuta, ma da solo può non bastare. Con una prova scritta si può chiedere un <strong>decreto ingiuntivo</strong>. Il credito si prescrive in <strong>dieci anni</strong>.</p>

<h2>Prestito o regalo?</h2>
<p>Il problema più frequente è che chi ha ricevuto il denaro sostiene che si trattava di una donazione o di un contributo. Un bonifico da solo prova il passaggio di denaro, non l'obbligo di restituirlo. Servono elementi che dimostrino che era un prestito:</p>
<ul>
<li>una <strong>scrittura privata</strong> firmata, anche semplice;</li>
<li>la <strong>causale</strong> del bonifico ("prestito", "mutuo"), utile insieme ad altri elementi, perché è scritta da chi versa;</li>
<li><strong>messaggi o email</strong> in cui il debitore parla di restituzione, chiede tempo o propone rate;</li>
<li>pagamenti parziali già ricevuti.</li>
</ul>

<h2>I passaggi</h2>
<ol>
<li><strong>Diffida</strong> scritta con richiesta di pagamento entro un termine: interrompe la prescrizione e mette in mora il debitore.</li>
<li><strong>Negoziazione assistita</strong>: per le richieste di pagamento fino a 50.000 euro è condizione per fare causa ordinaria. Non è richiesta per il decreto ingiuntivo.</li>
<li><strong>Decreto ingiuntivo</strong>: se c'è prova scritta, il giudice ordina il pagamento senza udienza. Il debitore ha 40 giorni per opporsi.</li>
<li><strong>Pignoramento</strong>: se il debitore non paga, su stipendio, conto o beni.</li>
</ol>

__LETTERA__
__INT_PRESTITO__
<h2>Contanti</h2>
<p>I trasferimenti in contanti tra privati sono soggetti al limite di legge, oggi di 5.000 euro. Un prestito in contanti è anche più difficile da dimostrare: chi presta somme importanti dovrebbe sempre usare il bonifico e mettere per iscritto le condizioni di restituzione.</p>

<h2>Prima di agire</h2>
<p>Conviene verificare se il debitore ha redditi o beni aggredibili: vincere una causa contro chi non ha nulla serve a poco. Un piano di rientro firmato può essere una soluzione migliore e vale anche come riconoscimento del debito.</p>
""",
        "faq": [
            ("Ho solo i messaggi WhatsApp: bastano?", "Possono essere una prova utile, soprattutto se il debitore riconosce il debito. La loro efficacia va valutata insieme agli altri elementi."),
            ("Dopo quanto tempo non posso più chiedere i soldi?", "Il credito si prescrive in dieci anni; ogni richiesta scritta di pagamento interrompe la prescrizione."),
            ("Posso chiedere gli interessi?", "Sì. Gli interessi legali decorrono almeno dalla messa in mora: il tasso è dell'1,60% nel 2026 e del 3,40% dal 1° gennaio 2027. Interessi più alti devono essere pattuiti per iscritto."),
        ],
    },
    # 13 ------------------------------------------------------------------
    {
        "slug": "guida-impugnare-delibera-condominiale",
        "cat": "Condominio",
        "titolo": "Condominio: come contestare una delibera",
        "sommario": "Trenta giorni per impugnare, chi può farlo, la mediazione obbligatoria e la differenza tra delibere annullabili e nulle.",
        "min": 4,
        "materia": ("attivita-condominio", "Condominio"),
        "corpo": """
<p><strong>In sintesi:</strong> una delibera contraria alla legge o al regolamento si impugna entro <strong>30 giorni</strong>: dalla data dell'assemblea per chi era presente e ha votato contro o si è astenuto, dalla comunicazione del verbale per chi era assente. Prima della causa è obbligatorio il tentativo di <strong>mediazione</strong>. Le delibere nulle si possono contestare senza limiti di tempo.</p>

<h2>Chi può impugnare</h2>
<ul>
<li>Il condomino <strong>assente</strong>.</li>
<li>Il condomino <strong>dissenziente</strong>, che ha votato contro.</li>
<li>Il condomino <strong>astenuto</strong>.</li>
</ul>
<p>Chi ha votato a favore non può impugnare, salvo i casi di nullità.</p>

<h2>Annullabili o nulle</h2>
<p>La maggior parte dei vizi rende la delibera <strong>annullabile</strong>: irregolarità nella convocazione, maggioranze non raggiunte, verbale incompleto. Si contesta entro 30 giorni, altrimenti la delibera diventa definitiva.</p>
<p>Sono invece <strong>nulle</strong>, e contestabili in ogni tempo, le delibere con oggetto impossibile o illecito, quelle che incidono sui diritti individuali dei condomini sulle parti esclusive, o che modificano i criteri di ripartizione delle spese stabiliti dalla legge senza il consenso di tutti.</p>

<h2>Come si procede</h2>
<ol>
<li>Richiedere il <strong>verbale</strong> e i documenti all'amministratore.</li>
<li>Avviare la <strong>mediazione</strong> entro i 30 giorni: la domanda di mediazione impedisce la decadenza.</li>
<li>Se la mediazione non riesce, citare il condominio in tribunale.</li>
</ol>
<p>L'impugnazione non sospende automaticamente l'efficacia della delibera: se serve, ad esempio per lavori costosi, si chiede al giudice la sospensione.</p>

<h2>Le spese ripartite in modo sbagliato</h2>
<p>Una ripartizione errata in un singolo bilancio è di regola causa di annullabilità: va contestata nei 30 giorni. Per questo conviene leggere sempre il rendiconto e il riparto prima dell'assemblea.</p>
""",
        "faq": [
            ("Non ho ricevuto il verbale: da quando decorrono i 30 giorni?", "Per l'assente il termine decorre dalla comunicazione del verbale. Se non è mai arrivato, il termine non è iniziato."),
            ("Devo pagare le spese approvate se impugno?", "Sì, salvo che il giudice sospenda la delibera. L'amministratore può chiedere un decreto ingiuntivo per le quote non pagate."),
            ("La mediazione è proprio obbligatoria?", "Sì, in materia condominiale è condizione per poter fare causa."),
        ],
    },
    # 14 ------------------------------------------------------------------
    {
        "slug": "guida-pignoramento-stipendio-pensione",
        "cat": "Debiti",
        "titolo": "Pignoramento di stipendio e pensione: quanto possono prendere",
        "sommario": "Il limite del quinto, la quota di pensione impignorabile, il conto corrente e le regole diverse per l'Agenzia delle Entrate Riscossione.",
        "min": 5,
        "materia": ("attivita-saldo-e-stralcio", "Saldo e stralcio con banche e finanziarie"),
        "corpo": """
<p><strong>In sintesi:</strong> per i debiti ordinari si può pignorare al massimo <strong>un quinto</strong> dello stipendio netto. Sulla pensione è impignorabile una parte pari al <strong>doppio dell'assegno sociale</strong>, con un minimo di 1.000 euro; sul resto si applica il quinto. L'Agenzia delle Entrate Riscossione ha limiti più bassi per gli stipendi fino a 5.000 euro.</p>

__CALCOLO__
<h2>Lo stipendio</h2>
<ul>
<li>Crediti ordinari (banche, finanziarie, fornitori): fino a <strong>un quinto</strong> del netto.</li>
<li>Crediti alimentari, come l'assegno di mantenimento: la misura la stabilisce il giudice e può essere superiore.</li>
<li>Più pignoramenti insieme non possono superare complessivamente la metà dello stipendio.</li>
</ul>

<h2>La pensione</h2>
<p>Una parte della pensione è sempre protetta: il <strong>doppio dell'assegno sociale</strong>, comunque non meno di 1.000 euro al mese. Sulla parte eccedente si applica il limite del quinto.</p>

<h2>Il conto corrente</h2>
<p>Quando stipendio o pensione vengono accreditati sul conto, le regole cambiano:</p>
<ul>
<li>le somme <strong>già presenti</strong> al momento del pignoramento sono pignorabili per la parte che supera il triplo dell'assegno sociale;</li>
<li>gli accrediti <strong>successivi</strong> seguono i limiti di stipendio e pensione.</li>
</ul>
<p>Il pignoramento oltre questi limiti è inefficace per la parte in eccesso, e il giudice può rilevarlo anche d'ufficio.</p>

<h2>Agenzia delle Entrate Riscossione</h2>
<p>Per i debiti fiscali riscossi con cartella i limiti sullo stipendio sono progressivi:</p>
<ul>
<li>un <strong>decimo</strong> fino a 2.500 euro netti;</li>
<li>un <strong>settimo</strong> tra 2.500 e 5.000 euro;</li>
<li>un <strong>quinto</strong> oltre 5.000 euro.</li>
</ul>
<p>Se lo stipendio è accreditato sul conto, gli obblighi della banca non si estendono all'ultimo accredito.</p>

<h2>Cosa si può fare</h2>
<ul>
<li>Verificare che il credito sia esistente, non prescritto e correttamente calcolato.</li>
<li>Controllare che i limiti siano rispettati: gli errori sono frequenti, soprattutto sui conti correnti.</li>
<li>Valutare un <a href="/guida-saldo-e-stralcio-banche-finanziarie">saldo e stralcio</a> o, nei casi più gravi, una procedura di <a href="/attivita-crisi-impresa">sovraindebitamento</a>.</li>
</ul>
""",
        "faq": [
            ("Possono pignorarmi tutto il conto?", "No: le somme già presenti sono protette fino al triplo dell'assegno sociale se derivano da stipendio o pensione. Il resto è pignorabile."),
            ("Il pignoramento del quinto dura per sempre?", "Fino all'estinzione del debito, comprensivo di interessi e spese. Un accordo con il creditore può chiuderlo prima."),
            ("La cessione del quinto è un pignoramento?", "No, è un finanziamento volontario. Ma riduce lo stipendio disponibile e conta nel limite complessivo della metà."),
        ],
    },
    # 15 ------------------------------------------------------------------
    {
        "slug": "guida-domiciliazioni-tribunale-pavia",
        "cat": "Per i colleghi",
        "titolo": "Domiciliazioni presso il Tribunale di Pavia: come funzionano",
        "sommario": "Per colleghi di fuori foro: domiciliazione, sostituzione d'udienza, accesso agli uffici. Cosa serve, tempi e come si ricevono i verbali.",
        "min": 3,
        "materia": ("domiciliazioni", "Domiciliazioni"),
        "corpo": """
<p><strong>In sintesi:</strong> lo Studio offre ai colleghi domiciliazioni e sostituzioni d'udienza presso i Tribunali di Pavia, Milano e Novara, con resoconto il giorno stesso e copia del verbale via PEC.</p>

<h2>Domiciliazione e sostituzione: le differenze</h2>
<p>Con il processo telematico l'elezione di domicilio fisico è meno frequente, ma resta utile la presenza di un collega sul posto. La <strong>sostituzione d'udienza</strong> si fa con delega scritta del difensore. L'<strong>attività presso gli uffici</strong> comprende accesso in cancelleria, ritiro di copie, notifiche, attività presso UNEP e giudice di pace.</p>

<h2>Il Tribunale di Pavia</h2>
<p>Dal 2013 il circondario del Tribunale di Pavia comprende anche quello del soppresso Tribunale di Vigevano: Vigevano, la Lomellina e parte dell'Abbiatense. Molte cause con parti residenti in questo territorio si svolgono quindi a Pavia.</p>

<h2>Cosa serve allo Studio</h2>
<ul>
<li>Delega o atto di nomina, con numero di ruolo e giudice.</li>
<li>Istruzioni scritte sull'attività da svolgere e sulle posizioni da sostenere.</li>
<li>Gli atti rilevanti, se l'udienza richiede interventi nel merito.</li>
</ul>

<h2>Come lavoriamo</h2>
<ul>
<li>Conferma della disponibilità al ricevimento della richiesta.</li>
<li>Resoconto dell'udienza il giorno stesso.</li>
<li>Copia del verbale via PEC.</li>
<li>Compensi concordati in anticipo.</li>
</ul>
<p>Per richieste: <a href="/domiciliazioni">pagina domiciliazioni</a>, telefono 0381 386276 o PEC.</p>
""",
        "faq": [
            ("In quali tribunali offrite domiciliazioni?", "Pavia, Milano e Novara."),
            ("Quanto preavviso serve?", "Prima si scrive, meglio è; per le udienze ravvicinate conviene telefonare per verificare la disponibilità."),
            ("Come ricevo il verbale?", "Via PEC, con resoconto il giorno stesso dell'udienza."),
        ],
    },
]

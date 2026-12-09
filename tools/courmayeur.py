# -*- coding: utf-8 -*-
"""Courmayeur: l'avvocato riceve anche lì, su appuntamento (dicembre 2026).

Scelte:
- nessun indirizzo: come riferimento c'è il centro del paese, il luogo esatto si comunica con l'appuntamento;
- non in evidenza in home: pagina dedicata, chip "Dove riceviamo", piè di pagina, contatti, dati strutturati;
- tre guide utili sia a chi vive in Valle d'Aosta sia a chi ha una seconda casa in montagna (traffico nazionale).
"""

SLUG = "avvocato-courmayeur"
NOME = "Courmayeur"
CENTRO = (45.7966, 6.9694)  # centro del paese, Via Roma
CAP = "11013"
VICINI = ["Pré-Saint-Didier", "La Thuile", "Morgex", "La Salle", "Aosta"]

WA_MSG = "Buongiorno Avvocato, vorrei fissare un appuntamento a Courmayeur."
INDICAZIONI = "https://www.google.com/maps/search/?api=1&query=Courmayeur%2C+AO"

TITLE = "Avvocato a Courmayeur · Avv. Daniela Pernorio, su appuntamento"
DESCRIPTION = ("Avvocato civilista a Courmayeur, su appuntamento: seconde case, affitti brevi, condominio, eredità, "
               "incidenti sulle piste, lavoro stagionale. Avv. Daniela Pernorio, Tribunale di Aosta.")
LABEL = "Dove operiamo · Courmayeur"
H1 = "Avvocato a Courmayeur, su appuntamento"
LEAD = ("L'Avv. Daniela Pernorio riceve anche a Courmayeur, nel centro del paese, su appuntamento. "
        "Per chi vive in Valle d'Aosta e per chi qui ha una casa, ma abita altrove.")

TEMI = [
    ("attivita-locazioni-comodato", "Affitti e affitti brevi", "contratti, affitti turistici, cauzioni, canoni non pagati"),
    ("attivita-condominio", "Condominio", "seconde case, spese, delibere, regolamenti che vietano gli affitti brevi"),
    ("attivita-successioni", "Eredità", "case in montagna ereditate, divisioni tra fratelli, testamenti"),
    ("attivita-sinistri-responsabilita", "Incidenti sulle piste e risarcimenti", "scontri tra sciatori, cadute, responsabilità del gestore"),
    ("attivita-lavoro", "Lavoro stagionale", "contratti a termine, diritto di precedenza, stipendi e TFR non pagati"),
    ("attivita-usucapione-diritti-reali", "Proprietà e confini", "servitù di passaggio, confini, usucapione di terreni e baite"),
    ("attivita-recupero-crediti", "Recupero crediti", "fatture non pagate di artigiani, strutture e fornitori"),
    ("attivita-separazione-divorzio", "Separazione e divorzio", "anche quando c'è una seconda casa da dividere"),
]

CORPO = """
<p><strong>In sintesi:</strong> oltre allo Studio di Vigevano, l'Avv. Daniela Pernorio riceve <strong>anche a Courmayeur</strong>, nel centro del paese, <strong>su appuntamento</strong>. Il luogo esatto viene indicato quando si fissa l'incontro. Si può scegliere dove fare il colloquio: a Courmayeur, a Vigevano oppure online.</p>

<h2>Per chi vive in Valle d'Aosta e per chi ha una casa qui</h2>
<p>A Courmayeur si rivolgono allo Studio sia residenti sia proprietari di seconde case che abitano in Lombardia, in Piemonte o altrove. Per questi ultimi è comodo poter seguire la stessa pratica da due posti: l'incontro si fa durante il soggiorno in montagna e gli aggiornamenti continuano a distanza o a Vigevano.</p>
<p>Si riceve anche da Pré-Saint-Didier, La Thuile, Morgex, La Salle e dagli altri comuni della Valdigne.</p>

<h2>Il tribunale competente</h2>
<p>Per le cause che riguardano immobili a Courmayeur o persone che vi risiedono, il tribunale di riferimento è di regola il <strong>Tribunale di Aosta</strong>, competente per tutta la Valle d'Aosta. L'appello va alla Corte d'Appello di Torino. In alcune materie la competenza dipende da altri criteri, come il luogo in cui si doveva eseguire un contratto: si verifica caso per caso nel primo colloquio.</p>

<h2>Le questioni che seguiamo a Courmayeur</h2>
<ul>__TEMI__</ul>

<h2>Come funziona</h2>
<ol>
<li><strong>Contatto</strong> per telefono, WhatsApp o con il modulo, indicando che si preferisce Courmayeur.</li>
<li><strong>Appuntamento</strong> nel centro del paese, nei giorni concordati. Se la data non coincide con il soggiorno, il primo colloquio si può fare online o a Vigevano.</li>
<li><strong>Preventivo scritto</strong> prima di iniziare. Nessuna sorpresa: <a href='/costi-avvocato'>come si forma il costo</a>.</li>
</ol>
"""

FAQ = [
    ("L'avvocato riceve a Courmayeur tutto l'anno?",
     "Su appuntamento, nei giorni concordati. Quando non è possibile incontrarsi a Courmayeur, il colloquio si fa online in videochiamata o nello Studio di Vigevano."),
    ("Qual è l'indirizzo a Courmayeur?",
     "Si riceve nel centro del paese. Il luogo esatto viene comunicato quando si fissa l'appuntamento."),
    ("Ho una seconda casa a Courmayeur ma vivo in Lombardia: quale tribunale è competente?",
     "Per le questioni sull'immobile, come confini, condominio o divisione ereditaria, è di regola competente il Tribunale di Aosta. Per altre questioni, come un contratto o un credito, può esserlo anche il tribunale di residenza. Lo Studio segue entrambe le sedi."),
    ("Posso seguire la pratica a distanza?",
     "Sì. Documenti, firme e aggiornamenti si gestiscono per email, PEC e videochiamata. Gli incontri di persona si fissano a Courmayeur o a Vigevano, quando servono."),
]

# Riquadro "Il suo caso" delle guide nuove
CTA = {
    "guida-incidente-sci-chi-paga": ("Ha avuto un incidente sulle piste?", "Con il referto, i dati dello skipass e quelli dell'altro sciatore si capisce in un colloquio chi risponde e come chiedere il risarcimento. Lo Studio riceve anche a Courmayeur, su appuntamento."),
    "guida-affitti-brevi-regole": ("Affitta o vuole affittare una casa per brevi periodi?", "Contratto, codice identificativo, regolamento di condominio e ospiti che non pagano: si chiarisce tutto in un colloquio. Lo Studio riceve a Vigevano e, su appuntamento, a Courmayeur."),
    "guida-lavoro-stagionale-diritti": ("Ha lavorato per una stagione e qualcosa non torna?", "Con il contratto e le buste paga si verifica se sono stati pagati stipendio, straordinari e TFR, e se spetta la precedenza per la prossima stagione."),
}

GUIDE = [
    {
        "slug": "guida-incidente-sci-chi-paga",
        "cat": "Sinistri",
        "titolo": "Incidente sulle piste da sci: chi paga i danni",
        "sommario": "Scontro tra sciatori, caduta per una pista mal tenuta, assicurazione obbligatoria: chi risponde, quali prove servono e in quanto tempo chiedere il risarcimento.",
        "min": 5,
        "materia": ("attivita-sinistri-responsabilita", "Sinistri e responsabilità"),
        "corpo": """
<p><strong>In sintesi:</strong> sulle piste valgono regole di comportamento precise, raccolte nel decreto legislativo 40 del 2021. In uno <strong>scontro tra sciatori</strong>, se non si prova come è andata, si presume che la colpa sia di entrambi in parti uguali. Chi scia in pista deve avere un'<strong>assicurazione di responsabilità civile</strong>. Se la caduta dipende dalla pista, ad esempio per un ostacolo non segnalato, può rispondere il <strong>gestore</strong> degli impianti.</p>

<h2>Subito dopo l'incidente</h2>
<ul>
<li>Chiamare il soccorso piste o il 112 se qualcuno è ferito. Chi è coinvolto in un incidente deve fermarsi e prestare assistenza.</li>
<li>Farsi dare nome, telefono e <strong>dati dell'assicurazione</strong> dell'altro sciatore. Se si allontana, annotare abbigliamento e attrezzatura e cercare testimoni.</li>
<li>Fotografare il punto, la segnaletica, le condizioni della neve e gli eventuali ostacoli.</li>
<li>Chiedere il <strong>verbale</strong> agli addetti al soccorso o alle forze dell'ordine presenti sulle piste.</li>
<li>Conservare lo <strong>skipass</strong>, il referto del pronto soccorso e le ricevute di tutte le spese.</li>
</ul>

<h2>Scontro tra due sciatori</h2>
<p>Lo sciatore a monte deve tenere una condotta che eviti di investire chi sta più in basso, che ha la precedenza. Valgono anche le regole su velocità, sorpasso, incroci e soste. Se non si riesce a ricostruire la dinamica, la legge presume che ciascuno abbia concorso <strong>in egual misura</strong> a causare lo scontro. Per questo testimoni, foto e verbale sono decisivi.</p>
<p>Il risarcimento si chiede all'altro sciatore e alla sua assicurazione di responsabilità civile, che per chi scia in pista è obbligatoria. Spesso è inclusa nello skipass o in polizze già possedute, come quella della casa o della famiglia.</p>

<h2>Caduta per colpa della pista</h2>
<p>Chi gestisce le piste deve tenerle in sicurezza: battitura, segnalazione dei pericoli, protezioni sugli ostacoli come piloni e cannoni da neve, chiusura dei tratti pericolosi. Con lo skipass si conclude un contratto con il gestore. Per questo, se la caduta dipende da un difetto della pista, può bastare dimostrare il danno e il collegamento con quel difetto: spetta al gestore provare di aver fatto tutto il necessario.</p>
<p>Non risponde invece dei rischi normali dello sci, come una caduta per un errore proprio o per la neve naturalmente variabile.</p>

<h2>Cosa si può ottenere</h2>
<ul>
<li>Spese mediche, fisioterapia, trasporti.</li>
<li>Danno alla salute, temporaneo e permanente, valutato da un medico legale.</li>
<li>Giorni di lavoro persi e danni all'attrezzatura.</li>
</ul>

<h2>I tempi</h2>
<p>Il diritto al risarcimento verso l'altro sciatore si prescrive di regola in <strong>cinque anni</strong>. Verso il gestore, se si agisce per il contratto di skipass, il termine è più lungo. Una richiesta scritta interrompe la prescrizione. Per richieste fino a 50.000 euro, prima della causa è obbligatorio un tentativo di accordo con la <a href='/attivita-negoziazione-assistita'>negoziazione assistita</a>.</p>

<blockquote>Sulle piste le prove spariscono in fretta: la neve cambia in poche ore. Foto, testimoni e verbale vanno raccolti il giorno stesso.</blockquote>
""",
        "faq": [
            ("L'assicurazione per sciare è obbligatoria?", "Sì, chi scia sulle piste deve avere un'assicurazione di responsabilità civile per i danni che può causare agli altri. Si può comprare con lo skipass o può essere già compresa in altre polizze."),
            ("Se non si sa di chi è la colpa dello scontro?", "La legge presume che entrambi gli sciatori abbiano concorso in egual misura, salvo prova contraria. Ciascuno risponde quindi per metà dei danni dell'altro."),
            ("Il gestore della pista risponde sempre delle cadute?", "No. Risponde se la caduta dipende da un difetto della pista, come un ostacolo non protetto o un pericolo non segnalato, non dai rischi normali dello sci."),
        ],
    },
    {
        "slug": "guida-affitti-brevi-regole",
        "cat": "Locazioni",
        "titolo": "Affitti brevi e case vacanza: le regole per chi affitta",
        "sommario": "Contratto, codice identificativo CIN, comunicazione degli ospiti, tasse, regolamento di condominio e danni: cosa deve fare chi affitta una casa per pochi giorni.",
        "min": 6,
        "materia": ("attivita-locazioni-comodato", "Locazioni e comodato"),
        "corpo": """
<p><strong>In sintesi:</strong> l'affitto breve è una locazione di una casa a uso abitativo per <strong>non più di 30 giorni</strong>, anche tramite piattaforme online. Non va registrato, ma il proprietario deve avere il <strong>codice identificativo nazionale (CIN)</strong> e indicarlo negli annunci, comunicare gli ospiti alla Questura, pagare le tasse sul canone e rispettare il regolamento di condominio.</p>

<h2>Cosa serve prima di affittare</h2>
<ul>
<li><strong>CIN</strong>: il codice identificativo nazionale si chiede online al Ministero del Turismo e va esposto all'esterno dell'immobile e in ogni annuncio. Senza codice sono previste sanzioni.</li>
<li><strong>Sicurezza</strong>: rilevatori di gas e di monossido di carbonio funzionanti ed estintori a norma.</li>
<li><strong>Regole del Comune e della Regione</strong>: tassa di soggiorno dove prevista ed eventuali comunicazioni regionali, diverse da un territorio all'altro.</li>
<li><strong>Regolamento di condominio</strong>: va letto prima. Se è un regolamento contrattuale, accettato da tutti nei rogiti, può vietare di destinare gli appartamenti ad attività ricettive.</li>
</ul>

<h2>Il contratto e gli ospiti</h2>
<p>Anche per pochi giorni conviene un contratto scritto, o condizioni chiare accettate sulla piattaforma: date, canone, cauzione, regole della casa, cosa succede in caso di danni o di partenza anticipata. Entro <strong>24 ore</strong> dall'arrivo gli ospiti vanno comunicati alla Questura con il servizio Alloggiati Web.</p>

<h2>Le tasse</h2>
<p>Il canone si può tassare con la <strong>cedolare secca</strong>, con un'aliquota più alta dal secondo immobile affittato in questo modo. Se passano da una piattaforma o da un intermediario, questi trattengono la ritenuta e la versano. Oltre un certo numero di appartamenti l'attività si considera d'impresa. Aliquote e soglie cambiano spesso con la legge di bilancio: conviene verificarle ogni anno con il commercialista.</p>

<h2>Quando qualcosa va storto</h2>
<ul>
<li><strong>Danni alla casa</strong>: foto all'ingresso e all'uscita, inventario firmato e cauzione rendono più semplice farsi risarcire. Le piattaforme hanno procedure di reclamo con tempi stretti.</li>
<li><strong>Ospite che non se ne va</strong> alla scadenza: non si cambia la serratura e non si tolgono le sue cose, perché sarebbe farsi giustizia da sé. Serve un intervento legale rapido.</li>
<li><strong>Lite con il condominio</strong> per rumori, uso delle parti comuni o divieti nel regolamento: spesso si risolve con un accordo, a volte serve impugnare una delibera.</li>
</ul>

<blockquote>Per un affitto di una settimana bastano poche regole, ma vanno messe per iscritto prima dell'arrivo: dopo è tardi.</blockquote>
""",
        "faq": [
            ("L'affitto breve va registrato all'Agenzia delle Entrate?", "No, se dura fino a 30 giorni. Restano però il CIN negli annunci, la comunicazione degli ospiti alla Questura e la dichiarazione del canone."),
            ("Il condominio può vietare gli affitti brevi?", "Sì, se lo prevede un regolamento di condominio contrattuale, accettato da tutti i proprietari. Una semplice delibera di maggioranza in genere non basta."),
            ("L'ospite ha rotto qualcosa: come mi faccio risarcire?", "Con le foto dello stato della casa, l'inventario e la cauzione. Se l'affitto è passato da una piattaforma, va aperto subito un reclamo nei tempi previsti."),
        ],
    },
    {
        "slug": "guida-lavoro-stagionale-diritti",
        "cat": "Lavoro",
        "titolo": "Lavoro stagionale: diritti, precedenza e TFR",
        "sommario": "Contratto a termine per la stagione, diritto di precedenza per quella successiva, straordinari, TFR e NASpI: i diritti di chi lavora negli alberghi, nei rifugi e sulle piste.",
        "min": 5,
        "materia": ("attivita-lavoro", "Lavoro"),
        "corpo": """
<p><strong>In sintesi:</strong> il lavoro stagionale si fa con un <strong>contratto a termine</strong> scritto, che per le attività stagionali ha regole più flessibili su durata e rinnovi. A fine stagione spettano lo stipendio dell'ultimo mese, le ferie non godute, i ratei di tredicesima e quattordicesima dove previste e il <strong>TFR</strong>. Chi ha lavorato per una stagione ha il <strong>diritto di precedenza</strong> nelle assunzioni stagionali successive dello stesso datore, se lo chiede per iscritto entro <strong>tre mesi</strong> dalla fine del rapporto.</p>

<h2>Il contratto</h2>
<ul>
<li>Deve essere <strong>scritto</strong> e indicare la data di fine, anche come fine della stagione.</li>
<li>Per le attività stagionali non valgono i limiti ordinari sulla durata massima complessiva e sulle pause tra un contratto e l'altro.</li>
<li>Il periodo di prova, se previsto, deve essere proporzionato alla durata del contratto.</li>
<li>Vitto e alloggio offerti dal datore vanno indicati: possono incidere sulla busta paga secondo il contratto collettivo.</li>
</ul>

<h2>Orari, straordinari e riposi</h2>
<p>Anche in alta stagione valgono i limiti di legge e del contratto collettivo: riposo giornaliero di 11 ore consecutive, riposo settimanale, straordinari pagati con la maggiorazione prevista. Conviene annotare ogni giorno gli orari effettivi: in caso di contestazione è una prova utile.</p>

<h2>A fine stagione</h2>
<ul>
<li>Ultima busta paga con ferie e permessi non goduti.</li>
<li>Ratei delle mensilità aggiuntive.</li>
<li><strong>TFR</strong> maturato, anche per pochi mesi di lavoro.</li>
<li>Domanda di <strong>NASpI</strong> all'INPS entro 68 giorni dalla fine del contratto, se ci sono i requisiti.</li>
</ul>

<h2>La precedenza per la stagione successiva</h2>
<p>Chi ha lavorato con un contratto stagionale ha diritto di essere preferito nelle nuove assunzioni stagionali dello stesso datore di lavoro per le stesse mansioni. Il diritto va esercitato con una <strong>comunicazione scritta entro tre mesi</strong> dalla fine del rapporto e vale per un anno. Il datore deve ricordarlo nel contratto.</p>

<h2>Se non pagano</h2>
<p>Prima si chiede per iscritto quanto manca, con PEC o raccomandata. I crediti di lavoro si prescrivono in cinque anni. Si possono recuperare con un decreto ingiuntivo basato sulle buste paga o, se mancano, con una causa davanti al giudice del lavoro. Un tentativo di conciliazione può accorciare i tempi.</p>

<blockquote>Buste paga, contratto e un'agenda degli orari: con questi tre documenti si recupera quasi tutto.</blockquote>
""",
        "faq": [
            ("Il contratto stagionale può essere rinnovato ogni anno?", "Sì. Per le attività stagionali i rinnovi non hanno i limiti ordinari dei contratti a termine e non serve indicare una causale."),
            ("Come esercito il diritto di precedenza?", "Con una comunicazione scritta al datore di lavoro entro tre mesi dalla fine del contratto. Il diritto vale per le assunzioni stagionali dell'anno successivo, per le stesse mansioni."),
            ("A fine stagione mi spetta il TFR?", "Sì, anche per pochi mesi. Va pagato alla fine del rapporto insieme alle ferie non godute e ai ratei delle mensilità aggiuntive."),
        ],
    },
]

# Fonti normative (link permanenti a Normattiva, come tools/fonti.py)
_R = "https://www.normattiva.it/uri-res/N2Ls?"
_CC = "urn:nir:stato:codice.civile:1942-03-16;262"
ATTI = {
    "urn:nir:stato:decreto.legislativo:2021-02-28;40": "D.Lgs. 28 febbraio 2021, n. 40 (sicurezza nelle discipline sportive invernali)",
    "urn:nir:stato:decreto.legge:2017-04-24;50": "D.L. 24 aprile 2017, n. 50 (locazioni brevi)",
    "urn:nir:stato:decreto.legge:2023-10-18;145": "D.L. 18 ottobre 2023, n. 145 (codice identificativo nazionale)",
    "urn:nir:stato:decreto.legislativo:2015-06-15;81": "D.Lgs. 15 giugno 2015, n. 81 (contratti di lavoro)",
    "urn:nir:stato:decreto.legislativo:2015-03-04;22": "D.Lgs. 4 marzo 2015, n. 22 (NASpI)",
}


def _f(etichetta, atto, art=None):
    urn = atto + (f"~art{art}" if art else "")
    return {"etichetta": etichetta, "urn": urn, "atto": atto, "url": _R + urn}


FONTI = {
    "guida-incidente-sci-chi-paga": [
        _f("D.Lgs. 40/2021, sicurezza sulle piste da sci", "urn:nir:stato:decreto.legislativo:2021-02-28;40"),
        _f("Art. 2043 c.c., risarcimento per fatto illecito", _CC, "2043"),
        _f("Art. 2947 c.c., prescrizione del risarcimento", _CC, "2947"),
    ],
    "guida-affitti-brevi-regole": [
        _f("Art. 4 D.L. 50/2017, locazioni brevi", "urn:nir:stato:decreto.legge:2017-04-24;50", "4"),
        _f("Art. 13-ter D.L. 145/2023, codice identificativo nazionale (CIN)", "urn:nir:stato:decreto.legge:2023-10-18;145", "13ter"),
        _f("Art. 1138 c.c., regolamento di condominio", _CC, "1138"),
    ],
    "guida-lavoro-stagionale-diritti": [
        _f("Art. 21 D.Lgs. 81/2015, proroghe e rinnovi", "urn:nir:stato:decreto.legislativo:2015-06-15;81", "21"),
        _f("Art. 24 D.Lgs. 81/2015, diritto di precedenza", "urn:nir:stato:decreto.legislativo:2015-06-15;81", "24"),
        _f("D.Lgs. 22/2015, NASpI", "urn:nir:stato:decreto.legislativo:2015-03-04;22"),
    ],
}

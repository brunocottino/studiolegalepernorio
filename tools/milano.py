# -*- coding: utf-8 -*-
"""Milano: l'avvocato riceve anche a Milano, su appuntamento (dicembre 2026).
Vigevano, Milano e Courmayeur: tre luoghi in cui l'avvocato riceve; a Milano e Courmayeur sono luoghi di ricevimento su appuntamento, senza indirizzo pubblicato."""

SLUG = "avvocato-milano"
NOME = "Milano"
WA_MSG = "Buongiorno Avvocato, vorrei fissare un appuntamento a Milano."

TITLE = "Avvocato civilista a Milano · Avv. Daniela Pernorio"
DESCRIPTION = ("Avvocato civilista a Milano, previo appuntamento: separazione e divorzio, figli, eredità, affitti e sfratti, "
               "debiti, lavoro. Tribunale di Milano.")
WIKI = "https://it.wikipedia.org/wiki/Milano"
LABEL = "Dove riceviamo · Milano"
H1 = "Avvocato a Milano"
LEAD = ("Ove necessario, l'Avv. Daniela Pernorio riceve a Milano, previo appuntamento telefonico, "
        "e presta assistenza davanti al Tribunale di Milano in materia di famiglia, successioni, locazioni, obbligazioni e lavoro.")

TEMI = [
    ("attivita-separazione-divorzio", "Separazione e divorzio", "consensuale, giudiziale, negoziazione assistita"),
    ("attivita-affidamento-minori", "Figli", "affidamento, mantenimento, modifica delle condizioni"),
    ("attivita-successioni", "Eredità", "testamenti, divisioni, eredità con debiti"),
    ("attivita-locazioni-comodato", "Affitti", "contratti, cauzioni, canoni non pagati"),
    ("attivita-sfratti", "Sfratti", "morosità e finita locazione"),
    ("attivita-condominio", "Condominio", "spese, delibere, liti tra condomini"),
    ("attivita-saldo-e-stralcio", "Debiti con banche e finanziarie", "saldo e stralcio, decreti ingiuntivi"),
    ("attivita-lavoro", "Lavoro", "licenziamenti, stipendi e TFR non pagati"),
    ("attivita-sinistri-responsabilita", "Incidenti e risarcimenti", "danni alla persona e alle cose"),
]

CORPO = """
<p>Lo Studio Legale Pernorio ha sede a Vigevano, in Via Egidio Sacchetti 14, e presta assistenza e consulenza in materia civile anche a clienti di Milano e dell'area metropolitana. Ove necessario, l'Avv. Daniela Pernorio riceve a Milano, previo appuntamento telefonico. Ogni pratica è seguita personalmente dall'avvocato, dal primo colloquio fino alla sua definizione.</p>

<h2>Appuntamenti</h2>
<p>Gli incontri si fissano, in giorni da concordare, contattando lo Studio al numero <a href="tel:+390381386276">0381 386276</a> oppure scrivendo all'indirizzo <a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a>. In alternativa, il colloquio può svolgersi presso la sede di <a href='/contatti'>Vigevano</a> oppure in <a href='/colloquio-online'>videoconferenza su Microsoft Teams</a>.</p>

<h2>Materie</h2>
<ul>__TEMI__</ul>
<p>L'elenco completo è consultabile nella pagina delle <a href='/attivita'>competenze</a>.</p>

<h2>Il tribunale competente</h2>
<p>Per chi risiede a Milano e nei comuni del circondario, le controversie civili sono di regola di competenza del <strong>Tribunale di Milano</strong>, con appello alla Corte d'Appello di Milano. Lo Studio patrocina abitualmente davanti al Tribunale di Milano, oltre che ai Tribunali di Pavia e di Novara. In alcune materie la competenza è determinata da criteri diversi, quali il luogo in cui si trova l'immobile o in cui doveva essere eseguito il contratto: la verifica avviene in sede di primo colloquio.</p>

<h2>Modalità dell'incarico</h2>
<ol>
<li><strong>Primo contatto</strong> telefonico o via mail, con una breve indicazione della questione.</li>
<li><strong>Primo colloquio</strong>, nel giorno concordato, con esame della documentazione.</li>
<li><strong>Preventivo scritto</strong>, consegnato prima del conferimento dell'incarico, come previsto dalla legge: <a href='/costi-avvocato'>come si determina il compenso</a>.</li>
</ol>
"""

FAQ = [
    ("Come si fissa un appuntamento a Milano?",
     "Previo appuntamento telefonico allo 0381 386276, oppure scrivendo a daniela.pernorio@gmail.com. La data dell'incontro viene concordata con il cliente."),
    ("Lo Studio patrocina davanti al Tribunale di Milano?",
     "Sì. L'Avv. Pernorio patrocina abitualmente davanti al Tribunale di Milano, oltre che ai Tribunali di Pavia e di Novara."),
    ("È possibile svolgere il primo colloquio a distanza?",
     "Sì, il primo colloquio può svolgersi in videoconferenza su Microsoft Teams. La documentazione e gli aggiornamenti sulla pratica possono essere gestiti tramite email e PEC."),
]

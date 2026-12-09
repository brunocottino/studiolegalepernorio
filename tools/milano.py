# -*- coding: utf-8 -*-
"""Milano: l'avvocato riceve anche a Milano, su appuntamento (dicembre 2026).
Vigevano, Milano e Courmayeur: tre luoghi in cui l'avvocato riceve; a Milano e Courmayeur sono luoghi di ricevimento su appuntamento, senza indirizzo pubblicato."""

SLUG = "avvocato-milano"
NOME = "Milano"
WA_MSG = "Buongiorno Avvocato, vorrei fissare un appuntamento a Milano."

TITLE = "Avvocato civilista a Milano · Avv. Daniela Pernorio"
DESCRIPTION = ("Avvocato civilista a Milano, su appuntamento: separazioni e figli, eredità, affitti e sfratti, condominio, "
               "debiti con banche, lavoro. Avv. Daniela Pernorio, Tribunale di Milano.")
LABEL = "Dove riceviamo · Milano"
H1 = "Avvocato a Milano"
LEAD = ("L'Avv. Daniela Pernorio riceve a Milano, previo appuntamento, e presta assistenza davanti al Tribunale di Milano "
        "in materia di famiglia, successioni, locazioni, obbligazioni e lavoro.")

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
<p>Lo Studio Legale Pernorio presta a Milano assistenza e consulenza in materia civile a privati e famiglie. Ogni pratica è seguita personalmente dall'Avv. Daniela Pernorio, dal primo colloquio fino alla sua definizione.</p>

<h2>Appuntamenti</h2>
<p>Gli incontri a Milano si fissano previo appuntamento, contattando lo Studio al numero <a href="tel:+390381386276">0381 386276</a> oppure all'indirizzo <a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a>, in giorni da concordare. L'Avv. Pernorio riceve inoltre a <a href='/contatti'>Vigevano</a> e a <a href='/avvocato-courmayeur'>Courmayeur</a>; il primo colloquio può svolgersi anche in <a href='/colloquio-online'>videoconferenza</a>.</p>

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
     "Contattando lo Studio al numero 0381 386276 oppure scrivendo a daniela.pernorio@gmail.com. La data dell'incontro viene concordata con il cliente."),
    ("Lo Studio patrocina davanti al Tribunale di Milano?",
     "Sì. L'Avv. Pernorio patrocina abitualmente davanti al Tribunale di Milano, oltre che ai Tribunali di Pavia e di Novara."),
    ("È possibile svolgere il primo colloquio a distanza?",
     "Sì, il primo colloquio può svolgersi in videoconferenza. La documentazione e gli aggiornamenti sulla pratica possono essere gestiti tramite email e PEC."),
]

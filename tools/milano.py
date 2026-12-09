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
LEAD = ("L'Avv. Daniela Pernorio riceve a Milano su appuntamento e assiste i clienti davanti al Tribunale di Milano: "
        "famiglia, eredità, casa, debiti e lavoro.")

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
<p>Lo Studio Legale Pernorio assiste a Milano persone e famiglie nelle questioni di diritto civile, con un unico avvocato che segue la pratica dal primo colloquio alla conclusione. Gli incontri si fissano su appuntamento, nei giorni più comodi per il cliente.</p>

<h2>Come fissare l'appuntamento</h2>
<p>Basta una <strong>telefonata</strong> allo <a href="tel:+390381386276">0381 386276</a> o una <strong>mail</strong> a <a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a>. L'avvocato riceve a Milano, a <a href='/contatti'>Vigevano</a> e a <a href='/avvocato-courmayeur'>Courmayeur</a>: si sceglie il luogo più comodo. Il primo colloquio si può fare anche <a href='/colloquio-online'>online</a>.</p>

<h2>Le materie</h2>
<ul>__TEMI__</ul>
<p>L'elenco completo è nella pagina delle <a href='/attivita'>competenze</a>.</p>

<h2>Il tribunale competente</h2>
<p>Per chi risiede a Milano e nei comuni del suo circondario, le cause civili si svolgono di regola davanti al <strong>Tribunale di Milano</strong>, con appello alla Corte d'Appello di Milano. Lo Studio vi segue abitualmente le udienze, come davanti ai Tribunali di Pavia e di Novara. In alcune materie la competenza dipende da altri criteri, come il luogo dell'immobile o del contratto: si verifica nel primo colloquio.</p>

<h2>Come funziona</h2>
<ol>
<li><strong>Telefonata o mail</strong> per fissare l'incontro a Milano, indicando brevemente la questione.</li>
<li><strong>Primo colloquio</strong> nel giorno concordato, con i documenti.</li>
<li><strong>Preventivo scritto</strong> prima di iniziare. Nessuna sorpresa: <a href='/costi-avvocato'>come si forma il costo</a>.</li>
</ol>
"""

FAQ = [
    ("Come si prende appuntamento a Milano?",
     "Con una telefonata allo 0381 386276 o con una mail a daniela.pernorio@gmail.com. Il giorno dell'incontro si concorda insieme."),
    ("Lo Studio segue cause al Tribunale di Milano?",
     "Sì, l'avvocato segue abitualmente udienze davanti al Tribunale di Milano, oltre che a Pavia e a Novara."),
    ("Se preferisco non spostarmi?",
     "Il primo colloquio si può fare online, in videochiamata. Documenti e aggiornamenti si gestiscono per email e PEC."),
]

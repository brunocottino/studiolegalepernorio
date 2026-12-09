# -*- coding: utf-8 -*-
"""Milano: l'avvocato riceve anche a Milano, su appuntamento (dicembre 2026).
Vigevano resta la sede principale; Milano e Courmayeur sono luoghi di ricevimento su appuntamento, senza indirizzo pubblicato."""

SLUG = "avvocato-milano"
NOME = "Milano"
WA_MSG = "Buongiorno Avvocato, vorrei fissare un appuntamento a Milano."

TITLE = "Avvocato a Milano su appuntamento · Avv. Daniela Pernorio"
DESCRIPTION = ("Avvocato civilista che riceve anche a Milano, su appuntamento: separazioni, figli, eredità, affitti e sfratti, "
               "debiti, lavoro. Avv. Daniela Pernorio, Tribunale di Milano e di Pavia.")
LABEL = "Dove riceviamo · Milano"
H1 = "Avvocato a Milano, su appuntamento"
LEAD = ("L'Avv. Daniela Pernorio, con sede principale a Vigevano, riceve anche a Milano previo appuntamento "
        "e segue cause davanti al Tribunale di Milano.")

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
<p>L'Avv. Daniela Pernorio riceve <strong>anche a Milano</strong>, previo appuntamento, per chi vive o lavora in città e nell'area metropolitana. La sede principale dello Studio resta a <a href='/contatti'>Vigevano</a>, in Via Egidio Sacchetti 14.</p>

<h2>Come fissare l'appuntamento</h2>
<p>L'incontro si fissa con una <strong>telefonata</strong> allo <a href="tel:+390381386276">0381 386276</a> o con una <strong>mail</strong> a <a href="mailto:daniela.pernorio@gmail.com">daniela.pernorio@gmail.com</a>, in giorni da concordare. In alternativa si può venire nello Studio di Vigevano o fare il primo colloquio <a href='/colloquio-online'>online</a>.</p>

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
     "Sì. L'avvocato segue abitualmente udienze davanti ai Tribunali di Milano, Pavia e Novara."),
    ("Se preferisco non spostarmi?",
     "Il primo colloquio si può fare online, in videochiamata. Documenti e aggiornamenti si gestiscono per email e PEC."),
]

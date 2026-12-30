# -*- coding: utf-8 -*-
"""Calcolo degli interessi legali nelle guide sul prestito e sul deposito cauzionale.

Art. 1284 c.c. Ogni dicembre: aggiungere il tasso dell'anno nuovo dal decreto del Ministero dell'Economia
(2027: D.M. 14 dicembre 2026, G.U. n. 291 del 15/12/2026). Interessi semplici, sui giorni effettivi.
"""
import json

TASSI = {2017: 0.10, 2018: 0.30, 2019: 0.80, 2020: 0.05, 2021: 0.01, 2022: 1.25,
         2023: 5.00, 2024: 2.50, 2025: 2.00, 2026: 1.60, 2027: 3.40}


def html(titolo, intro, somma, dal, nota):
    return f"""
<h2>{titolo}</h2>
<p>{intro}</p>
<div class="tool" id="interessi"><form id="il"><div class="tgrid">
<label>{somma}<input type="text" name="somma" inputmode="decimal" autocomplete="off" placeholder="es. 5.000"></label>
<label>{dal}<input type="date" name="dal" min="2017-01-01"></label></div></form><div id="il-out" aria-live="polite"></div></div>
<p>{nota} Il risultato è indicativo e i dati inseriti restano sul dispositivo.</p>
"""


PRESTITO = html(
    "Quanto spetta di interessi legali: il calcolo",
    "Il tasso legale cambia ogni anno: è dell'1,60% nel 2026 e del 3,40% dal 1° gennaio 2027.",
    "Somma da restituire (€)", "Interessi a partire dal",
    "In mancanza di accordi diversi, la data da indicare è di regola quella della richiesta scritta di restituzione. "
    "Dalla domanda in giudizio può applicarsi un tasso più alto (art. 1284, quarto comma, c.c.).")
DEPOSITO = html(
    "Quanto spetta di interessi sul deposito: il calcolo",
    "Il tasso legale cambia ogni anno: è dell'1,60% nel 2026 e del 3,40% dal 1° gennaio 2027.",
    "Importo del deposito (€)", "Deposito versato il",
    "Vanno tolti gli interessi già ricevuti. Quelli degli anni più lontani possono essere prescritti: è bene verificarlo.")

JS = """
<script>
(function(){
var f=document.getElementById('il');if(!f)return;
var T=""" + json.dumps({str(k): v for k, v in TASSI.items()}) + r""",G=86400000,ult=Math.max.apply(null,Object.keys(T).map(Number)),o=document.getElementById('il-out');
function num(v){v=String(v||'').replace(/[\s€]/g,'');if(!v)return null;
 if(v.indexOf(',')>-1)v=v.replace(/\./g,'').replace(',','.');
 else if(/^\d{1,3}(\.\d{3})+$/.test(v))v=v.replace(/\./g,'');
 return /^\d+(\.\d+)?$/.test(v)?parseFloat(v):NaN}
function eur(x){return x.toLocaleString('it-IT',{style:'currency',currency:'EUR',useGrouping:'always'})}
function run(){
 var n=num(f.somma.value),d=f.dal.value;if(n===null||!d){o.innerHTML='';return}
 if(isNaN(n)){o.innerHTML='<p>Inserisca un importo in cifre, per esempio 5.000 oppure 5.000,50.</p>';return}
 var p=d.split('-').map(Number),h=new Date(),da=Date.UTC(p[0],p[1]-1,p[2]),a=Date.UTC(h.getFullYear(),h.getMonth(),h.getDate());
 if(p[0]<2017){o.innerHTML='<p>Il calcolo è disponibile dal 1° gennaio 2017.</p>';return}
 if(da>a){o.innerHTML='<p>Inserisca una data passata.</p>';return}
 var tot=0,r='',fine=Math.min(a,Date.UTC(ult,11,31));
 for(var y=p[0];y<=Math.min(h.getFullYear(),ult);y++){
  var i=Math.max(da,Date.UTC(y-1,11,31)),e=Math.min(fine,Date.UTC(y,11,31)),g=Math.round((e-i)/G),b=new Date(y,1,29).getMonth()===1?366:365,x=n*T[y]/100*g/b;
  if(g<=0)continue;tot+=x;r+='<tr><td>'+y+'</td><td>'+T[y].toLocaleString('it-IT',{minimumFractionDigits:2})+'%</td><td>'+g+'</td><td>'+eur(x)+'</td></tr>'}
 o.innerHTML='<table class="qt"><thead><tr><th>Anno</th><th>Tasso</th><th>Giorni</th><th>Interessi</th></tr></thead><tbody>'+r+'<tr><td colspan="3"><b>Interessi maturati</b></td><td><b>'+eur(tot)+'</b></td></tr><tr><td colspan="3">Somma e interessi</td><td>'+eur(n+tot)+'</td></tr></tbody></table>'+(h.getFullYear()>ult?'<p>Calcolo fino al 31 dicembre '+ult+': il tasso dell\'anno in corso è in aggiornamento.</p>':'')}
f.addEventListener('submit',function(e){e.preventDefault()});f.addEventListener('input',run);f.addEventListener('change',run);
})();
</script>"""

LETTERA = """
<h2>La richiesta scritta: un modello</h2>
<p>Una richiesta scritta mette in mora il debitore e interrompe la prescrizione. Va inviata con raccomandata con ricevuta di ritorno o, se entrambi ne hanno una, con posta certificata. Un esempio da adattare:</p>
<blockquote>Gentile [nome e cognome],<br>in data [data] Le ho consegnato a titolo di prestito la somma di [importo] euro, con bonifico [riferimenti], da restituire entro il [data concordata]. Ad oggi la somma non risulta restituita.<br>La invito a versare [importo residuo] euro, oltre agli interessi legali, entro 15 giorni dal ricevimento della presente, sul conto [IBAN]. La presente vale come costituzione in mora e interrompe la prescrizione. In mancanza, mi riservo di agire per il recupero del credito.<br>[Luogo, data, firma]</blockquote>
<p>Se non era stata fissata una scadenza, il termine può essere stabilito dal giudice (art. 1817 c.c.): in questo caso è meglio far controllare la lettera prima di inviarla. Se il termine passa senza risposta, il passo successivo è di regola il decreto ingiuntivo, quando c'è una prova scritta.</p>
"""

# -*- coding: utf-8 -*-
"""Calcolo "Quanto possono pignorare?" nella guida sul pignoramento.

Regole: art. 545 c.p.c. (commi 3-9) e art. 72-ter D.P.R. 602/1973, letti su Normattiva il 23/12/2026.
Ogni gennaio: aggiungere qui il nuovo assegno sociale dopo la circolare INPS. Finché manca,
lo strumento dichiara da solo che i valori sono dell'anno precedente.
Dal 1/1/2027 l'art. 72-ter è abrogato e sostituito, con gli stessi limiti, dall'art. 171 D.Lgs. 33/2025 (letto il 30/12/2026).
"""
import json

ASSEGNO_SOCIALE = {2026: 546.24, 2027: 563.72}  # importo mensile, INPS (2027: circolare 134 del 30/12/2026)
ANNO = max(ASSEGNO_SOCIALE)
AS = ASSEGNO_SOCIALE[ANNO]


def eur(x):
    t = f"{x:,.2f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return t + " €"


def pensione(n):
    return max(0, n - max(1000, 2 * AS)) / 5


HTML = f"""
<h2>Quanto possono pignorare: il calcolo</h2>
<div class="tool" id="calcolo"><form id="pg" onsubmit="return false">
<div class="tgrid"><label>Che cosa viene pignorato<select name="cosa"><option value="stipendio">Stipendio</option><option value="pensione">Pensione</option><option value="conto">Somme già sul conto</option></select></label>
<label>Chi chiede il pagamento<select name="chi"><option value="ordinario">Banca, privato o altri</option><option value="ader">Agenzia delle Entrate Riscossione</option><option value="alimenti">Mantenimento o alimenti</option></select></label>
<label><span id="pg-l">Importo netto al mese (€)</span><input type="text" name="importo" inputmode="decimal" autocomplete="off" placeholder="es. 1.500"></label></div>
<label class="tchk" id="pg-o" hidden><input type="checkbox" name="lavoro" checked> <span>Le somme sul conto provengono da stipendio o pensione</span></label>
</form><div id="pg-out" aria-live="polite"></div></div>
<p>Il risultato è il limite massimo previsto dalla legge, non la somma che verrà effettivamente trattenuta. Il calcolo non considera più pignoramenti insieme, cessioni del quinto e deleghe in corso, assegni di mantenimento, TFR, tredicesima e arretrati, prestazioni impignorabili per legge e regole particolari. La verifica va fatta sull'atto ricevuto. I dati inseriti restano sul dispositivo.</p>

<h2>Soglie ed esempi con i valori {ANNO}</h2>
<p>Le soglie dipendono dall'assegno sociale, che dal 1° gennaio {ANNO} è di {eur(AS)} al mese (nel {ANNO - 1} era di {eur(ASSEGNO_SOCIALE[ANNO - 1])}) e viene aggiornato ogni anno dall'INPS.</p>
<table class="qt"><thead><tr><th>Caso, creditore ordinario</th><th>Quota massima</th></tr></thead><tbody>
<tr><td>Stipendio netto di 1.500 €</td><td>{eur(1500 / 5)} al mese</td></tr>
<tr><td>Stipendio netto di 2.000 €</td><td>{eur(2000 / 5)} al mese</td></tr>
<tr><td>Pensione fino a {eur(2 * AS)}</td><td>Nessuna</td></tr>
<tr><td>Pensione di 1.300 €</td><td>{eur(pensione(1300))} al mese</td></tr>
<tr><td>Pensione di 1.800 €</td><td>{eur(pensione(1800))} al mese</td></tr>
<tr><td>Conto con 3.000 € di stipendi o pensioni già accreditati</td><td>{eur(3000 - 3 * AS)}, una sola volta</td></tr>
</tbody></table>
"""

JS = """
<script>
(function(){
var f=document.getElementById('pg');if(!f)return;
var V=""" + json.dumps({str(k): v for k, v in ASSEGNO_SOCIALE.items()}) + r""";
var oggi=new Date().getFullYear(),anno=V[oggi]?oggi:Math.max.apply(null,Object.keys(V).map(Number)),A=V[anno];
var R=oggi<2027?'Art. 72-ter D.P.R. 602/1973':'Art. 171 D.Lgs. 33/2025 (già art. 72-ter D.P.R. 602/1973)';
var o=document.getElementById('pg-out'),opz=document.getElementById('pg-o'),lab=document.getElementById('pg-l');
function num(v){v=String(v||'').replace(/[\s€]/g,'');if(!v)return null;
 if(v.indexOf(',')>-1)v=v.replace(/\./g,'').replace(',','.');
 else if(/^\d{1,3}(\.\d{3})+$/.test(v))v=v.replace(/\./g,'');
 return /^\d+(\.\d+)?$/.test(v)?parseFloat(v):NaN}
function eur(x){return x.toLocaleString('it-IT',{style:'currency',currency:'EUR',useGrouping:'always'})}
function riga(a,b,forte){return '<tr><td>'+(forte?'<b>'+a+'</b>':a)+'</td><td>'+(forte?'<b>'+b+'</b>':b)+'</td></tr>'}
function run(){
 var cosa=f.cosa.value,chi=f.chi.value,conto=cosa==='conto';
 opz.hidden=!conto;lab.textContent=conto?'Saldo del conto (€)':'Importo netto al mese (€)';
 if(chi==='alimenti'){o.innerHTML='<p>Per i crediti alimentari non c\'è una quota fissa: la misura è autorizzata dal giudice (art. 545, terzo comma, c.p.c.).</p>';return}
 if(conto&&!f.lavoro.checked){o.innerHTML='<p>La protezione del triplo dell\'assegno sociale vale solo per stipendi e pensioni accreditati sul conto. Per somme di altra provenienza non si applica.</p>';return}
 if(conto&&chi==='ader'){o.innerHTML='<p>Per l\'Agenzia delle Entrate Riscossione valgono regole proprie: gli obblighi della banca non si estendono all\'ultimo stipendio accreditato ('+(oggi<2027?'art. 72-ter, comma 2-bis, D.P.R. 602/1973':'art. 171, comma 3, D.Lgs. 33/2025')+'). L\'importo va verificato sull\'atto.</p>';return}
 var n=num(f.importo.value);
 if(n===null){o.innerHTML='';return}
 if(isNaN(n)){o.innerHTML='<p>Inserisca un importo in cifre, per esempio 1.500 oppure 1.500,50.</p>';return}
 var q,come,norma;
 if(cosa==='stipendio'){
  if(chi==='ader'&&n<=5000){var d=n<=2500?10:7;q=n/d;come=d===10?'Un decimo del netto (fino a 2.500 €)':'Un settimo del netto (oltre 2.500 e fino a 5.000 €)';norma=R}
  else{q=n/5;come='Un quinto del netto';norma=chi==='ader'?R+' e art. 545, quarto comma, c.p.c.':'Art. 545, quarto comma, c.p.c.'}
 }else if(cosa==='pensione'){var p=Math.max(1000,2*A);q=Math.max(0,n-p)/5;come='Un quinto della parte oltre '+eur(p)+(chi==='ader'?'. Per la Riscossione la quota può essere inferiore: va verificata':'');norma='Art. 545, settimo comma, c.p.c.'}
 else{q=Math.max(0,n-3*A);come='La parte del saldo oltre '+eur(3*A);norma='Art. 545, ottavo comma, c.p.c.'}
 q=Math.round(q*100+1e-7)/100;
 var h='<table class="qt"><tbody>'+riga(conto?'Importo massimo, una sola volta':'Quota massima al mese',eur(q),1)+riga(conto?'Somma che resta sul conto':'Somma che resta al mese',eur(n-q))+riga('Come si calcola',come)+riga('Norma',norma)+riga('Valori',anno===oggi?'Anno '+anno:'Anno '+anno+', in aggiornamento')+'</tbody></table>';
 o.innerHTML=h}
f.addEventListener('input',run);f.addEventListener('change',run);run();
})();
</script>"""

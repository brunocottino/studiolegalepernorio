// Funzione Netlify della misura senza cookie (copiata in functions/ da tools/build.py).
// POST /api/conta          registra un evento (ingresso, chiama, whatsapp, email, modulo, bot)
// GET  /api/statistiche?k= totali per fonte e per giorno, protetti da chiave
// GET  /api/dove           distanza approssimata (Vigevano o zona di Courmayeur) di chi visita dallo Studio, per i messaggi della pagina (non registra nulla)
// Un blob per evento: nessun contatore da aggiornare, quindi nessuna scrittura persa.
import { getStore } from "@netlify/blobs";
import { createHash, randomUUID } from "node:crypto";

const HASH_CHIAVE = "__HASH_CHIAVE__";
const EVENTI = new Set(["ingresso", "chiama", "whatsapp", "email", "modulo", "indicazioni", "bot"]);
const negozio = () => getStore({ name: "misura", consistency: "strong" });
const pulisci = (s, n) => String(s || "").replace(/[^\p{L}\p{N} ./_()-]/gu, "").slice(0, n);
const giorno = (d) => d.toISOString().slice(0, 10);

// Regione di chi visita, ricavata da Netlify dall'indirizzo IP al momento della richiesta.
// L'indirizzo IP non viene letto né conservato da questa funzione: resta solo il nome della regione.
const REGIONI = { 21: "Piemonte", 23: "Valle d'Aosta", 25: "Lombardia", 32: "Trentino-Alto Adige", 34: "Veneto", 36: "Friuli-Venezia Giulia",
  42: "Liguria", 45: "Emilia-Romagna", 52: "Toscana", 55: "Umbria", 57: "Marche", 62: "Lazio", 65: "Abruzzo", 67: "Molise", 72: "Campania",
  75: "Puglia", 77: "Basilicata", 78: "Calabria", 82: "Sicilia", 88: "Sardegna" };
const ZONA = new Set(["vigevano", "mortara", "gambolo", "garlasco", "cassolnovo", "cilavegna", "abbiategrasso", "parona", "robbio", "tromello",
  "dorno", "mede", "gravellona lomellina", "sannazzaro de burgondi", "sartirana lomellina", "ozzero", "morimondo", "cassinetta di lugagnano"]);
const piano = (s) => String(s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f']/g, "").trim();
// Distanza dallo Studio (Via Egidio Sacchetti 14) in linea d'aria, dalla posizione approssimata della connessione.
// 17 km in linea d'aria corrispondono a circa 22 km di strada (calcolo del 19/11/2026 sui comuni vicini).
const STUDIO = [45.3141, 8.8486];
// Courmayeur: l'avvocato riceve anche lì, su appuntamento (centro del paese). Zona: Valle d'Aosta e dintorni entro 40 km.
const COURMAYEUR = [45.7966, 6.9694];
export function km(geo, da = STUDIO) {
  const la = Number(geo && geo.latitude), lo = Number(geo && geo.longitude);
  if (!isFinite(la) || !isFinite(lo) || (la === 0 && lo === 0)) return null;
  const r = Math.PI / 180, dla = (la - da[0]) * r, dlo = (lo - da[1]) * r;
  const a = Math.sin(dla / 2) ** 2 + Math.cos(da[0] * r) * Math.cos(la * r) * Math.sin(dlo / 2) ** 2;
  return 6371 * 2 * Math.asin(Math.sqrt(a));
}
const regione = (geo) => String((geo && geo.subdivision && geo.subdivision.code) || "").replace(/^IT-/, "");
export function courmayeur(geo) {
  if (geo && geo.country && geo.country.code === "IT" && regione(geo) === "23") return true;
  const d = km(geo, COURMAYEUR);
  return d !== null && d <= 40 && !!(geo.city || regione(geo));
}
// Posizione precisa solo se la rete indica almeno la regione o la città: con il solo Paese le coordinate
// sono il centro dell'Italia, e chi è a Vigevano col telefono risulterebbe "oltre 50 km".
const incerta = (geo) => !(geo && (geo.city || (geo.subdivision && geo.subdivision.code)));
export function fascia(geo) {
  const d = km(geo);
  if (d === null) return "";
  if (incerta(geo)) return "Non rilevabile";
  if (courmayeur(geo)) return "Zona Courmayeur";
  if (d <= 17) return "Entro 22 km";
  if (d <= 40) return "22-50 km";
  return "Oltre 50 km";
}
// Comuni con una pagina sul sito: nome normalizzato -> [nome, indirizzo della pagina, minuti]. Scritto dalla build.
const COMUNI = "__COMUNI__";
export function dove(geo) {
  const d = km(geo), c = piano(geo && geo.city);
  const out = { fascia: fascia(geo) };
  // Con il telefono la rete fa spesso risultare Milano, Pavia o Novara anche a chi è in zona: per Lombardia e Piemonte
  // fuori dai 22 km la pagina mostra un messaggio valido sia per chi è vicino sia per chi è lontano.
  const reg = regione(geo);
  if (out.fascia === "Zona Courmayeur") { out.courmayeur = true; return out; }
  if (out.fascia === "Non rilevabile" || (out.fascia && out.fascia !== "Entro 22 km" && (reg === "25" || reg === "21"))) out.incerta = true;
  if (c === "vigevano") out.vigevano = true;
  else if (typeof COMUNI === "object" && COMUNI[c] && d !== null && d <= 30) out.comune = { nome: COMUNI[c][0], url: COMUNI[c][1], min: COMUNI[c][2] };
  return out;
}
export function zona(geo) {
  if (!geo || !geo.country || !geo.country.code) return "";
  if (geo.country.code !== "IT") return "Estero";
  const cod = String((geo.subdivision && geo.subdivision.code) || "").replace(/^IT-/, "");
  const reg = REGIONI[cod] || (geo.subdivision && geo.subdivision.name) || "Italia";
  if (reg !== "Lombardia") return reg;
  const c = piano(geo.city);
  if (ZONA.has(c)) return "Lombardia - Vigevano e Lomellina";
  if (c === "pavia") return "Lombardia - Pavia";
  return "Lombardia";
}

// Programmi automatici che eseguono la pagina come un browser: non sono visite.
// Il 24/12/2026 quello di Meta (meta-externalads) ha aperto quasi tutte le pagine: 110 falsi ingressi.
const AUTOMATICI = /(?<!cu)bot\b|crawler|spider|externalads|externalagent|externalfetcher|facebookexternalhit|headless|lighthouse|google-agent|googleother/i;
const FALSI_DAL = "2026-12-23T23:21:00Z", FALSI_AL = "2026-12-24T02:42:00Z";
export const falso = (ev) => ev.p === "/__verifica-tecnica"  // prove tecniche nostre
  || (ev.e === "modulo" && (ev.p === "/cerca" || ev.p === "/guide"))  // ricerche nel sito contate per errore fino al 23/12
  || ev.e === "ingresso" && ev.z === "Estero" && ev.f === "Diretto o app"
  && Date.parse(ev.t) >= Date.parse(FALSI_DAL) && Date.parse(ev.t) <= Date.parse(FALSI_AL);

async function registra(req, context) {
  let d;
  try { d = JSON.parse(await req.text()); } catch { return new Response("", { status: 400 }); }
  if (!EVENTI.has(d.e)) return new Response("", { status: 400 });
  if (d.e === "bot" && req.headers.get("x-misura") !== "edge") return new Response("", { status: 403 });
  if (d.e !== "bot" && AUTOMATICI.test(req.headers.get("user-agent") || "")) return new Response(null, { status: 204 });
  const ora = new Date();
  const ev = { e: d.e, p: pulisci(d.p, 120), f: pulisci(d.f, 40), t: ora.toISOString() };
  if (d.e !== "bot") {
    try { ev.z = pulisci(zona(context && context.geo), 40); ev.d = fascia(context && context.geo); } catch { ev.z = ""; ev.d = ""; }
    if (d.e !== "ingresso") ev.i = pulisci(d.i, 120);
  }
  // I dati stanno anche nella chiave: le statistiche si leggono con un solo elenco, senza aprire ogni evento
  const enc = encodeURIComponent;
  const chiave = `ev/${giorno(ora)}/${ora.getTime()}-${randomUUID().slice(0, 8)}~${enc(ev.e)}~${enc(ev.f)}~${enc(ev.p)}~${enc(ev.z || "")}~${enc(ev.i || "")}~${enc(ev.d || "")}`;
  await negozio().setJSON(chiave.slice(0, 590), ev);
  return new Response(null, { status: 204 });
}

async function statistiche(url) {
  const k = url.searchParams.get("k") || "";
  if (createHash("sha256").update(k).digest("hex") !== HASH_CHIAVE) return new Response("Chiave non valida", { status: 403 });
  const giorni = Math.min(Math.max(parseInt(url.searchParams.get("giorni") || "30", 10) || 30, 1), 240);
  const st = negozio();
  const oggi = new Date();
  const date = [];
  for (let i = giorni - 1; i >= 0; i--) date.push(giorno(new Date(oggi.getTime() - i * 864e5)));
  const out = { giorni, dal: date[0], al: date[date.length - 1], eventi: [] };
  const leggi = async (g) => {
    const pre = `ev/${g}/`;
    const { blobs } = await st.list({ prefix: pre });
    const dec = (x) => { try { return decodeURIComponent(x || ""); } catch { return x || ""; } };
    return Promise.all(blobs.map(async (b) => {
      // nome dopo il prefisso del giorno (non dopo l'ultima "/": una pagina può contenerne)
      const parti = b.key.slice(pre.length).split("~");
      const ms = parseInt(parti[0], 10);
      if (parti.length >= 4 && isFinite(ms)) {
        // dal 15/11/2026 anche regione (z) e pagina d'ingresso (i), dal 19/11 fascia di distanza (d)
        return { e: dec(parti[1]), f: dec(parti[2]), p: dec(parti[3]), z: dec(parti[4]), i: dec(parti[5]), d: dec(parti[6]), t: new Date(ms).toISOString() };
      }
      try { return await st.get(b.key, { type: "json" }); } catch { return null; } // eventi salvati prima del 08/11/2026
    }));
  };
  for (let i = 0; i < date.length; i += 15) {
    const lotti = await Promise.all(date.slice(i, i + 15).map(leggi));
    for (const l of lotti) for (const ev of l) if (ev && !falso(ev)) out.eventi.push(ev);
  }
  return Response.json(out, { headers: { "cache-control": "no-store" } });
}

export default async (req, context) => {
  const url = new URL(req.url);
  if (req.method === "POST" && url.pathname === "/api/conta") return registra(req, context);
  if (req.method === "GET" && url.pathname === "/api/statistiche") return statistiche(url);
  if (req.method === "GET" && url.pathname === "/api/dove") {
    let d = {};
    try { d = dove(context && context.geo); } catch { d = {}; }
    return Response.json(d, { headers: { "cache-control": "private, no-store" } });
  }
  return new Response("", { status: 405 });
};

export const config = { path: ["/api/conta", "/api/statistiche", "/api/dove"] };

/* Misura senza cookie dello Studio Legale Pernorio.
   Conta solo: da dove arriva chi entra nel sito (Google, ChatGPT, Gemini, ...)
   e i clic su Chiama, WhatsApp e invio dei moduli, con la pagina da cui la
   visita era entrata. Nessun identificativo,
   nessun cookie, nessun dato personale: solo totali giornalieri. */
(function () {
  function misura() {
  if (navigator.webdriver || !navigator.sendBeacon) return;
  try { if (localStorage.getItem("slp_escludi") === "1") return; } catch (x) {} // dispositivo dello Studio
  var FONTI = [
    [/chatgpt\.com|chat\.openai\.com|openai/, "ChatGPT"],
    [/perplexity/, "Perplexity"],
    [/gemini\.google|bard\.google/, "Gemini"],
    [/claude\.ai|anthropic/, "Claude"],
    [/copilot\.microsoft|copilot\.cloud|edgeservices\.bing/, "Copilot"],
    [/deepseek|mistral|you\.com|meta\.ai|grok|x\.ai|phind|kagi/, "Altre IA"],
    [/^gbp$|business\.google|maps\.google|google\.[a-z.]+\/maps/, "Scheda Google"],
    [/google\./, "Google"],
    [/bing\./, "Bing"],
    [/duckduckgo|ecosia|yahoo|qwant|brave/, "Altri motori"],
    [/instagram/, "Instagram"],
    [/facebook|fb\.com|whatsapp|linkedin|t\.co$|tiktok/, "Social"],
    [/dequo|lawzana|virgilio|paginebianche|paginegialle|avvocati|ordineavvocati/, "Elenchi"]
  ];
  function fonte() {
    var q = new URLSearchParams(location.search);
    var u = (q.get("utm_source") || "").toLowerCase();
    var r = "";
    try { r = document.referrer ? new URL(document.referrer).hostname.toLowerCase() : ""; } catch (e) {}
    if (r === location.hostname) return null; // navigazione interna
    var t = u || r;
    if (!t) return "Diretto o app";
    for (var i = 0; i < FONTI.length; i++) if (FONTI[i][0].test(t)) return FONTI[i][1];
    return "Altri siti";
  }
  function invia(e, f) {
    try {
      navigator.sendBeacon("/api/conta", JSON.stringify({ e: e, p: location.pathname, f: f || "", i: e === "ingresso" ? "" : ing }));
    } catch (x) {}
  }
  var f = fonte(), mem = null, ing = ""; // ing: pagina da cui è entrata la visita
  try { mem = sessionStorage.getItem("slp_fonte"); ing = sessionStorage.getItem("slp_ingresso") || ""; } catch (x) {}
  // Pagina ricaricata o ritrovata con "indietro": è la stessa visita, non un nuovo ingresso
  var nav = (performance.getEntriesByType && performance.getEntriesByType("navigation")[0]) || {};
  if (f && mem && (nav.type === "reload" || nav.type === "back_forward")) {
    f = mem;
  } else if (f) {
    ing = location.pathname;
    invia("ingresso", f);
    try { sessionStorage.setItem("slp_fonte", f); sessionStorage.setItem("slp_ingresso", ing); } catch (x) {}
  } else {
    f = mem || "Sconosciuta";
  }
  document.addEventListener("click", function (ev) {
    var a = ev.target.closest && ev.target.closest("a[href]");
    if (!a) return;
    var h = a.getAttribute("href");
    if (/^tel:/.test(h)) invia("chiama", f);
    else if (/wa\.me|whatsapp/.test(h)) invia("whatsapp", f);
    else if (/^mailto:/.test(h)) invia("email", f);
    else if (/google\.[a-z.]+\/maps\/dir/.test(h)) invia("indicazioni", f);
  }, true);
  // solo i moduli di contatto (POST); la ricerca interna non è un contatto
  document.addEventListener("submit", function (ev) {
    var m = ev.target;
    if (m && (m.getAttribute("method") || "").toUpperCase() === "POST") invia("modulo", f);
  }, true);

  // Messaggio sulla distanza dallo Studio, dove la pagina lo prevede (data-dove).
  // La posizione è quella approssimata della connessione: si usa solo per questo testo e non viene registrata.
  var box = document.querySelectorAll("[data-dove]");
  if (box.length && window.fetch) {
    fetch("/api/dove", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : {}; }).then(function (d) {
      var t = "";
      var home = location.pathname === "/";  // in home niente Courmayeur e Milano
      if (d.courmayeur && home) t = "";
      else if (d.courmayeur) t = location.pathname === "/avvocato-courmayeur" ? "" : "L'Avv. Pernorio riceve a Courmayeur, in centro, in Via Roma, previo appuntamento telefonico. <a href=\"/avvocato-courmayeur\">Appuntamenti a Courmayeur</a>";
      else if (d.vigevano) t = "È a Vigevano: lo Studio è in Via Egidio Sacchetti 14, vicino al centro storico. <a href=\"https://www.google.com/maps/dir/?api=1&destination=Via+Egidio+Sacchetti+14%2C+27029+Vigevano+PV\" target=\"_blank\" rel=\"noopener\">Indicazioni stradali</a>";
      else if (d.comune && location.pathname !== d.comune.url) t = "Da " + d.comune.nome + " allo Studio: " + d.comune.min + " in auto. <a href=\"" + d.comune.url + "\">Avvocato per chi vive a " + d.comune.nome + "</a>";
      else if (d.comune) t = "";
      else if (d.fascia === "Entro 22 km") t = "Lo Studio di Vigevano dista meno di mezz'ora. <a href=\"/contatti\">Indirizzo e orari</a>";
      else if (d.incerta && home) t = "";
      else if (d.incerta) t = "L'Avv. Pernorio riceve a Vigevano, in Via Egidio Sacchetti 14 (<a href=\"https://www.google.com/maps/dir/?api=1&destination=Via+Egidio+Sacchetti+14%2C+27029+Vigevano+PV\" target=\"_blank\" rel=\"noopener\">indicazioni</a>), e, ove necessario, a <a href=\"/avvocato-milano\">Milano</a>, previo appuntamento telefonico. Il primo colloquio può svolgersi anche in videoconferenza su Microsoft Teams. <a href=\"/colloquio-online\">Colloquio online</a>";
      else if (d.fascia) t = "Per chi risiede lontano da Vigevano, il primo colloquio può svolgersi in videoconferenza su Microsoft Teams, previo appuntamento e invio della documentazione. <a href=\"/colloquio-online\">Colloquio online</a>";
      if (!t) return;
      for (var i = 0; i < box.length; i++) { box[i].innerHTML = t; box[i].hidden = false; }
    }).catch(function () {});
  }
  }
  // Pagina preparata in anticipo dal browser: si conta solo quando viene davvero aperta
  if (document.prerendering) document.addEventListener("prerenderingchange", misura, { once: true });
  else misura();
})();

// Fuori dalla misura: vale anche sui dispositivi esclusi dal conteggio.
(function () {
  // Barra in basso: nascosta finché si vedono i pulsanti in testa alla pagina e mentre si scorre
  // in giù per leggere; ricompare risalendo o dopo una breve pausa.
  var dock = document.querySelector(".dock");
  if (dock) {
    var testa = document.querySelector(".phero .azioni, .phero .actions");
    var inVista = false, moduli = 0, ultimo = window.scrollY, pausa;
    var aggiorna = function (giu) {
      dock.classList.toggle("via", inVista || moduli > 0 || !!giu);
    };
    if (testa && "IntersectionObserver" in window) {
      var oss = new IntersectionObserver(function (e) { inVista = e[0].isIntersecting; aggiorna(false); });
      oss.observe(testa);
    }
    // Mai sopra un modulo di contatto: coprirebbe il pulsante di invio.
    if ("IntersectionObserver" in window) {
      var visti = [];
      var ossM = new IntersectionObserver(function (e) {
        e.forEach(function (x) {
          var k = visti.indexOf(x.target);
          if (x.isIntersecting && k < 0) visti.push(x.target);
          if (!x.isIntersecting && k >= 0) visti.splice(k, 1);
        });
        moduli = visti.length; aggiorna(false);
      });
      [].forEach.call(document.forms, function (m) {
        if ((m.getAttribute("method") || "").toUpperCase() === "POST") ossM.observe(m);
      });
    }
    window.addEventListener("scroll", function () {
      var y = window.scrollY, giu = y > ultimo + 4;
      if (Math.abs(y - ultimo) > 4) { aggiorna(giu); ultimo = y; }
      clearTimeout(pausa);
      pausa = setTimeout(function () { aggiorna(false); }, 900);
    }, { passive: true });
  }
})();

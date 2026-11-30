/* Ice Swim — dodatki strony pod telefony: przycisk sklepu i link do aplikacji Connect IQ, kod QR na komputerze,
   pasek „pobierz” na telefonie, zwijanie długich sekcji, formularz „Powiadom mnie / beta”, kopiowanie, udostępnianie,
   pętla wideo, opcjonalny licznik GoatCounter. Przełączniki: assets/js/config.js (domyślnie wszystko wyłączone). */
(function () {
  "use strict";
  var cfg = window.ICESWIM_CONFIG || {};
  var SELF = document.currentScript && document.currentScript.src;
  var LANG = (document.documentElement.lang || "pl").slice(0, 2) === "en" ? "en" : "pl";
  var TX = {
    pl: { barStore: "Pobierz — Connect IQ Store", barSoon: "Powiadom mnie o premierze", copied: "Skopiowano ✓", copyLink: "Kopiuj link", sharedCopy: "Link skopiowany ✓",
      email: "Podaj poprawny adres e-mail.", pick: "Wybierz rodzinę zegarka.", want: "Zaznacz, o co chodzi (powiadomienie lub beta).", sending: "Wysyłam…",
      ok: "Dziękuję! Odezwę się, gdy będzie premiera lub beta.", err: "Nie udało się wysłać. Spróbuj ponownie albo napisz na ",
      mailto: "Otworzyłem Twój program pocztowy z gotową wiadomością — wystarczy ją wysłać. (Formularz nie wysyła danych na żaden serwer.)",
      qrAlt: "Kod QR: otwórz Ice Swim w Connect IQ Store na telefonie", subjN: "Ice Swim — powiadom mnie / beta", more: " ▾" },
    en: { barStore: "Get it — Connect IQ Store", barSoon: "Notify me at launch", copied: "Copied ✓", copyLink: "Copy link", sharedCopy: "Link copied ✓",
      email: "Please enter a valid email address.", pick: "Please pick a watch family.", want: "Tick what you want (a notification or the beta).", sending: "Sending…",
      ok: "Thank you! I will write when the release or the beta is ready.", err: "Could not send. Try again or write to ",
      mailto: "I opened your mail app with a ready message — just send it. (The form does not send any data to a server.)",
      qrAlt: "QR code: open Ice Swim in the Connect IQ Store on your phone", subjN: "Ice Swim — notify me / beta", more: " ▾" }
  }[LANG];
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  var mm = $("a[href^='mailto:']");
  var EMAIL = mm ? mm.getAttribute("href").replace(/^mailto:/i, "").split("?")[0] : "lukasz.pszenny@gmail.com";
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- urządzenie ---------- */
  var UA = navigator.userAgent || "";
  var isPhone = /Android|iPhone|iPod|iPad/i.test(UA) || (/Macintosh/i.test(UA) && navigator.maxTouchPoints > 1);
  document.documentElement.classList.add(isPhone ? "is-phone" : "is-desktop");

  /* ---------- sklep Connect IQ: jedna stała w config.js ---------- */
  var UUID = /[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i;
  function storeInfo() {
    var raw = String(cfg.storeUrl || "").trim();
    if (!raw) return null;
    var m = UUID.exec(raw);
    if (m && (/^[0-9a-f-]{36}$/i.test(raw) || /^https?:\/\/apps\.garmin\.com\//i.test(raw))) {
      var id = m[0].toLowerCase();
      /* adres bez prefiksu języka otwiera się na telefonie od razu w aplikacji Connect IQ Store, w języku użytkownika */
      return { id: id, phone: "https://apps.garmin.com/apps/" + id, desktop: "https://apps.garmin.com/" + (LANG === "pl" ? "pl-PL" : "en-US") + "/apps/" + id };
    }
    if (/^https:\/\//i.test(raw)) return { id: "", phone: raw, desktop: raw };
    return null;
  }
  var STORE = storeInfo();
  var storeHref = STORE ? (isPhone ? STORE.phone : STORE.desktop) : "";
  $$("[data-store]").forEach(function (a) {
    if (!STORE) { a.hidden = true; return; }
    a.hidden = false; a.href = storeHref; a.target = "_blank"; a.rel = "noopener";
  });
  $$("[data-store-soon]").forEach(function (e) { e.hidden = !!STORE; });
  $$("[data-store-note]").forEach(function (e) { e.hidden = !STORE; });
  $$("[data-store-phone]").forEach(function (e) { e.hidden = !(STORE && isPhone); });
  $$("[data-store-desktop]").forEach(function (box) {
    if (!STORE || isPhone) { box.hidden = true; return; }
    box.hidden = false;
    var s = document.createElement("script");
    s.src = SELF ? new URL("qr.js", SELF).href : "assets/js/qr.js";
    s.onload = function () {
      try {
        var q = window.qrcodegen.QrCode.encodeText(STORE.phone, window.qrcodegen.QrCode.Ecc.MEDIUM), n = q.size, b = 3, d = "";
        for (var y = 0; y < n; y++) for (var x = 0; x < n; x++) if (q.getModule(x, y)) d += "M" + (x + b) + "," + (y + b) + "h1v1h-1z";
        var t = n + 2 * b;
        $(".qr-img", box).innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + t + " " + t + '" role="img" aria-label="' + TX.qrAlt + '" shape-rendering="crispEdges"><rect width="' + t + '" height="' + t + '" fill="#fff"/><path d="' + d + '" fill="#04101d"/></svg>';
      } catch (e) { box.hidden = true; }
    };
    document.body.appendChild(s);
  });
  $$("[data-copy-store]").forEach(function (b) { b.addEventListener("click", function () { copy(STORE ? STORE.phone : "", b, TX.copyLink); }); });

  function copy(value, btn, label) {
    function done() { var o = btn.textContent; btn.textContent = TX.copied; setTimeout(function () { btn.textContent = label || o; }, 1700); }
    function fb() { var ta = document.createElement("textarea"); ta.value = value; ta.setAttribute("readonly", ""); ta.style.cssText = "position:fixed;left:-9999px"; document.body.appendChild(ta); ta.select(); try { if (document.execCommand("copy")) done(); } catch (e) {} document.body.removeChild(ta); }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(value).then(done, fb); else fb();
  }
  $$("[data-copy-target]").forEach(function (b) { var o = b.textContent; b.addEventListener("click", function () { var s = document.getElementById(b.getAttribute("data-copy-target")); if (s) copy(s.value || s.textContent, b, o); }); });

  /* ---------- pasek „pobierz” na telefonach (po zniknięciu przycisku z hero) ---------- */
  (function () {
    var row = $(".hero .cta-row");
    if (!row || !("IntersectionObserver" in window)) return;
    var bar = document.createElement("aside"), a = document.createElement("a");
    bar.className = "mobile-cta-bar"; bar.setAttribute("aria-hidden", "true");
    if (STORE) { a.href = storeHref; a.target = "_blank"; a.rel = "noopener"; a.textContent = TX.barStore; a.setAttribute("data-gc-event", "klik-sklep-pasek"); }
    else { a.href = "#notify"; a.textContent = TX.barSoon; a.setAttribute("data-gc-event", "klik-pasek-powiadom"); }
    a.tabIndex = -1; bar.appendChild(a); document.body.appendChild(bar); document.body.classList.add("has-mobile-cta");
    var heroSeen = true, formSeen = false;
    function upd() { var on = !heroSeen && !formSeen; bar.classList.toggle("is-on", on); a.tabIndex = on ? 0 : -1; bar.setAttribute("aria-hidden", on ? "false" : "true"); }
    new IntersectionObserver(function (es) { es.forEach(function (e) { heroSeen = e.isIntersecting || e.boundingClientRect.top > 0; }); upd(); }).observe(row);
    var nf = $("#notify .notify-form");
    if (nf && !STORE) new IntersectionObserver(function (es) { es.forEach(function (e) { formSeen = e.isIntersecting; }); upd(); }).observe(nf);
  })();

  /* ---------- wybór języka zapamiętujemy tylko po kliknięciu przełącznika ---------- */
  $$(".lang-switch a").forEach(function (a) { a.addEventListener("click", function () { try { localStorage.setItem("iceswim-lang", a.getAttribute("hreflang")); } catch (e) {} }); });

  /* ---------- e-mail: kopiuj adres + Gmail (na telefonach bez programu pocztowego mailto nic nie robi) ---------- */
  function parseMailto(h) {
    var raw = String(h).replace(/^mailto:/i, ""), q = raw.indexOf("?"), p = {};
    var email = (q < 0 ? raw : raw.slice(0, q)).trim();
    if (q >= 0) raw.slice(q + 1).split("&").forEach(function (kv) { var i = kv.indexOf("="); try { p[kv.slice(0, i).toLowerCase()] = decodeURIComponent(kv.slice(i + 1)); } catch (e) {} });
    return { email: email || EMAIL, subject: p.subject || "", body: p.body || "" };
  }
  function gmail(i) { var u = "https://mail.google.com/mail/?view=cm&fs=1&to=" + encodeURIComponent(i.email); if (i.subject) u += "&su=" + encodeURIComponent(i.subject); if (i.body) u += "&body=" + encodeURIComponent(i.body); return u; }
  $$("a[data-mail-alt]").forEach(function (a) {
    var info = parseMailto(a.getAttribute("href")), box = document.createElement("span"), c = document.createElement("button"), g = document.createElement("a");
    box.className = "mail-alt"; c.type = "button"; c.className = "mail-copy"; c.textContent = LANG === "pl" ? "Kopiuj adres" : "Copy address";
    c.addEventListener("click", function () { copy(info.email, c, c.textContent); });
    g.className = "mail-gmail"; g.href = gmail(info); g.target = "_blank"; g.rel = "noopener noreferrer"; g.textContent = LANG === "pl" ? "Napisz przez Gmail" : "Write via Gmail";
    box.appendChild(c); box.appendChild(g); a.parentNode.insertBefore(box, a.nextSibling);
  });

  /* ---------- udostępnianie (Web Share API; bez niego kopiuje link) ---------- */
  $$("[data-share]").forEach(function (b) {
    var o = b.textContent;
    b.addEventListener("click", function () {
      var link = ($("link[rel=canonical]") || {}).href || location.href.split("#")[0];
      var data = { title: document.title, text: b.getAttribute("data-share-text") || "", url: link };
      if (navigator.share) navigator.share(data).catch(function () {});
      else copy(link, b, o);
    });
  });

  /* ---------- pętla wideo w hero (tylko telefony/wąskie ekrany; nie ładuje się na komputerze) ---------- */
  (function () {
    var v = $("video.loop-video");
    if (!v || !window.matchMedia) return;
    var mq = window.matchMedia("(max-width: 899px)");
    function load() {
      if (!mq.matches || v.getAttribute("src")) return;
      v.src = v.getAttribute("data-src");
      if (reduce) { v.removeAttribute("autoplay"); v.controls = true; return; }
      if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { var p = v.play(); if (p && p.catch) p.catch(function () {}); } else v.pause(); }); }, { threshold: 0.25 }).observe(v);
      else v.play();
    }
    load(); if (mq.addEventListener) mq.addEventListener("change", load);
  })();

  /* ---------- zwijanie długich sekcji na telefonach ---------- */
  (function () {
    if (!(window.matchMedia && window.matchMedia("(max-width: 599px)").matches)) return;
    var secs = [];
    function add(id, pick, after) {
      var s = document.getElementById(id), label = s && s.getAttribute("data-mfold");
      if (!s || !label) return;
      var items = pick(s); if (!items.length) return;
      items.forEach(function (e) { e.classList.add("mfold-item"); });
      s.classList.add("mfold-on");
      var b = document.createElement("button"); b.type = "button"; b.className = "btn btn-ghost mfold-btn"; b.setAttribute("aria-expanded", "false"); b.textContent = label + TX.more;
      b.addEventListener("click", function () { open(s); });
      var ref = after(s); ref.parentNode.insertBefore(b, ref.nextSibling); s._mb = b; secs.push(s);
    }
    function open(s) { s.classList.remove("mfold-on"); if (s._mb && s._mb.parentNode) s._mb.parentNode.removeChild(s._mb); s._mb = null; }
    function sel(q) { return function (s) { return $$(q, s); }; }
    function rest(s) { var w = $(".wrap", s), out = [], on = false; $$(":scope > *", w).forEach(function (e) { if (on) out.push(e); if (e.classList.contains("sec-lead")) on = true; }); return out; }
    add("features", sel(".features > .card:nth-child(n+7)"), function (s) { return $(".features", s); });
    add("how", sel("ol.steps"), function (s) { return $("ol.steps", s); });
    add("rules", rest, function (s) { var w = $(".wrap", s); return w.lastElementChild; });
    add("limits", sel(".features > .card:nth-child(n+4)"), function (s) { return $(".features", s); });
    add("status", sel("ol.timeline"), function (s) { return $("ol.timeline", s); });
    add("faq", sel(".faq > details:nth-child(n+7)"), function (s) { return $(".faq", s); });
    function openFor(id) { var t = id && document.getElementById(id); if (t) secs.forEach(function (s) { if (s === t || s.contains(t)) open(s); }); }
    document.addEventListener("click", function (e) { var a = e.target.closest && e.target.closest('a[href*="#"]'); if (a) { var h = a.getAttribute("href"); openFor(h.slice(h.indexOf("#") + 1)); } }, true);
    window.addEventListener("hashchange", function () { openFor(location.hash.slice(1)); var t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); });
    if (location.hash) { openFor(location.hash.slice(1)); var t0 = document.getElementById(location.hash.slice(1)); if (t0) setTimeout(function () { t0.scrollIntoView(); }, 0); }
  })();

  /* ---------- blok „postaw kawę” (wyłączony, dopóki config.js go nie włączy) ---------- */
  $$("[data-flag]").forEach(function (e) {
    var k = e.getAttribute("data-flag"), on = !!cfg[k];
    if (k === "showSupport") on = on && !!cfg.supportUrl;
    e.hidden = !on;
  });
  var sl = $("#support-link"); if (sl && cfg.supportUrl) { sl.href = cfg.supportUrl; sl.target = "_blank"; sl.rel = "noopener"; }

  /* ---------- GoatCounter (opcjonalny, bez ciasteczek) ---------- */
  var code = String(cfg.goatcounterCode || "").trim().toLowerCase();
  if (/^[a-z0-9-]+$/.test(code)) {
    var gc = document.createElement("script"); gc.async = true; gc.src = "//gc.zgo.at/count.js";
    gc.setAttribute("data-goatcounter", "https://" + code + ".goatcounter.com/count"); document.body.appendChild(gc);
    $$("[data-counter-text]").forEach(function (p) { var sp = $("[data-privacy-site]", p); if (sp) sp.textContent = p.getAttribute("data-counter-text"); });
  }
  function gcEvent(name, where) { if (!window.goatcounter || typeof window.goatcounter.count !== "function") return; try { window.goatcounter.count({ path: name, title: location.pathname + (where ? " " + where : ""), event: true }); } catch (e) {} }
  function clickName(el) {
    if (el.closest(".mail-copy")) return "klik-kopiuj-mail";
    if (el.closest("[data-copy-target]")) return "klik-kopiuj-tekst-klub";
    if (el.closest("[data-copy-store]")) return "klik-kopiuj-link-sklepu";
    if (el.closest("[data-share]")) return "klik-udostepnij";
    if (el.closest(".mfold-btn")) return null;
    var t = el.closest("[data-gc-event]"); if (t) return t.getAttribute("data-gc-event");
    if (el.closest("[data-store]")) return "klik-sklep-" + LANG;
    if (el.closest(".tab")) return "klik-demo-" + (el.closest(".tab").id || "");
    if (el.closest(".shot button")) return "klik-galeria";
    if (el.closest(".player-big,.player-btn")) return "klik-wideo";
    var a = el.closest("a[href]"); if (!a) return null;
    var h = a.getAttribute("href") || "";
    if (a.hasAttribute("download")) return "klik-pobierz-grafike";
    if (a.classList.contains("mail-gmail")) return "klik-mail-gmail";
    if (/^mailto:/i.test(h)) return "klik-mail";
    if (a.closest(".lang-switch")) return "klik-jezyk-" + (a.getAttribute("hreflang") || "");
    if (/colddip/i.test(h)) return "klik-colddip";
    if (/poradnik|guides/i.test(h)) return "klik-poradnik";
    return null;
  }
  document.addEventListener("click", function (ev) {
    var n = ev.target && ev.target.closest ? clickName(ev.target) : null; if (!n) return;
    var s = ev.target.closest("section[id], header, footer, aside"); gcEvent(n, s ? (s.id ? "#" + s.id : s.tagName.toLowerCase()) : "");
  }, true);

  /* ---------- formularz „Powiadom mnie / beta” ---------- */
  var UTMK = "iceswim-utm";
  function utm() {
    if (!cfg.notifyUrl) return "";
    try {
      var q = location.search.replace(/^\?/, "").split("&").filter(function (p) { return /^utm_[a-z]+=/i.test(p); }).join("&");
      if (q) sessionStorage.setItem(UTMK, q);
      return sessionStorage.getItem(UTMK) || "";
    } catch (e) { return ""; }
  }
  utm();
  $$("form[data-ice-form]").forEach(function (form) {
    var status = $(".nf-status", form), btn = $(".nf-submit", form);
    function say(m, ok) { status.textContent = m; status.classList.toggle("is-ok", !!ok); status.classList.toggle("is-err", !ok); }
    form.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var email = (form.email.value || "").trim();
      var fam = $('input[name="family"]:checked', form);
      var wants = $$('input[name="want"]:checked', form).map(function (c) { return c.value; });
      if (!wants.length) { say(TX.want, false); return; }
      if (!fam) { say(TX.pick, false); return; }
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 254) { say(TX.email, false); form.email.focus(); return; }
      if (form.website && form.website.value) { say(TX.ok, true); form.reset(); return; }
      var model = (form.model.value || "").trim().slice(0, 120), msg = (form.message.value || "").trim().slice(0, 2000);
      var row = { email: email, family: fam.value, want: wants.join(","), model: model || null, message: msg || null, lang: LANG, utm: utm().slice(0, 300) || null, page: location.pathname.slice(0, 200) };
      if (cfg.notifyUrl && cfg.notifyKey && window.fetch) {
        btn.disabled = true; say(TX.sending, true);
        fetch(cfg.notifyUrl, { method: "POST", headers: { apikey: cfg.notifyKey, "Content-Type": "application/json", Prefer: "return=minimal" }, body: JSON.stringify(row) })
          .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); say(TX.ok, true); form.reset(); gcEvent("klik-formularz-powiadom", "#notify"); })
          .catch(function () { say(TX.err + EMAIL + ".", false); })
          .then(function () { btn.disabled = false; });
        return;
      }
      /* bez konta: zwykły e-mail z wypełnioną treścią */
      var body = (LANG === "pl" ? "Cześć Łukasz,\n\nChcę: " : "Hi Łukasz,\n\nI want: ") + wants.join(", ") + "\n" + (LANG === "pl" ? "Zegarek: " : "Watch: ") + fam.value + (model ? " — " + model : "") + "\nE-mail: " + email + (msg ? "\n\n" + msg : "") + "\n";
      var href = "mailto:" + EMAIL + "?subject=" + encodeURIComponent(TX.subjN) + "&body=" + encodeURIComponent(body);
      form.setAttribute("data-last-mailto", href);
      var a = document.createElement("a"); a.href = href; a.style.display = "none"; document.body.appendChild(a); a.click(); document.body.removeChild(a);
      say(TX.mailto, true); gcEvent("klik-formularz-powiadom", "#notify");
    });
  });
  $$("[data-want]").forEach(function (a) { a.addEventListener("click", function () { var c = $('.notify-form input[name="want"][value="' + a.getAttribute("data-want") + '"]'); if (c) c.checked = true; }); });
})();

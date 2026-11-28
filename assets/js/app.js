/* Ice Swim — skrypty strony. Czysty JS, bez bibliotek i trackerów. Nic nie jest zapisywane w przeglądarce. */
(function () {
  "use strict";
  var LANG = (document.documentElement.lang || "pl").slice(0, 2) === "en" ? "en" : "pl";
  var T = {
    pl: {
      dec: ",", cat: { A: "Woda lodowa", B: "Woda mroźna", C: "Woda zimna" },
      dists: "Dystanse IWSA w tej kategorii: ", dist450: " (450 m opcjonalnie)", dist1000: " (1000 m opcjonalnie)",
      cats: "Kategoria ", border: "Na granicy kategorii (", borderTail: ") — o przypisaniu decyduje regulamin imprezy.",
      below: "Poniżej −2 °C — poza zakresem kategorii IWSA.", above: "Powyżej +10 °C — poza zakresem kategorii IWSA.",
      sprint: "Sprint (do 100 m)", endurance: "Endurance (od 101 m)", pace: "Tempo", per100: " /100 m",
      limitOk: "Mieści się w limicie 25:00 w wodzie (zasady ICP, skrót).", limitOver: "Powyżej limitu 25:00 w wodzie z zasad ICP (skrót).",
      noTime: "Wpisz czas, np. 3:48.", badTime: "Nie rozumiem tego czasu. Wpisz mm:ss, np. 3:48.", diff: "Różnica względem dystansu z listy: ",
      best: "Najlepszy czas na tym dystansie", inRange: "Najlepszy w ±1 °C od wybranego", none: "brak wyników w tym zakresie",
      pick: "Dotknij punktu, żeby zobaczyć szczegóły.", sampleNote: "Przykładowe dane demonstracyjne.",
      axisT: "temperatura wody, °C", on: "wyniki", copyOk: "Skopiowano", copy: "Kopiuj adres",
      nomatch: "Nie ma takiego modelu na liście planowanych. Napisz, a sprawdzę, czy da się dodać.",
      none2: "Zacznij wpisywać nazwę modelu, np. Venu 3 albo fēnix 7.", of: " z ", play: "Odtwórz", pause: "Pauza",
      close: "Zamknij", prev: "Poprzedni", next: "Następny"
    },
    en: {
      dec: ".", cat: { A: "Ice water", B: "Freezing water", C: "Cold water" },
      dists: "IWSA distances in this category: ", dist450: " (450 m optional)", dist1000: " (1000 m optional)",
      cats: "Category ", border: "On the category border (", borderTail: ") — the event rules decide which one applies.",
      below: "Below −2 °C — outside the IWSA categories.", above: "Above +10 °C — outside the IWSA categories.",
      sprint: "Sprint (up to 100 m)", endurance: "Endurance (from 101 m)", pace: "Pace", per100: " /100 m",
      limitOk: "Within the 25:00 in-water limit (ICP rules, summary).", limitOver: "Over the 25:00 in-water limit from the ICP rules (summary).",
      noTime: "Enter a time, e.g. 3:48.", badTime: "I can't read that time. Use mm:ss, e.g. 3:48.", diff: "Difference from the list distance: ",
      best: "Best time at this distance", inRange: "Best within ±1 °C of the selection", none: "no results in this range",
      pick: "Tap a point to see details.", sampleNote: "Sample demo data.",
      axisT: "water temperature, °C", on: "results", copyOk: "Copied", copy: "Copy address",
      nomatch: "That model is not on the planned list. Write to me and I will check whether it can be added.",
      none2: "Start typing a model name, e.g. Venu 3 or fēnix 7.", of: " of ", play: "Play", pause: "Pause",
      close: "Close", prev: "Previous", next: "Next"
    }
  }[LANG];
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function fmtNum(n, d) { return n.toFixed(d).replace(".", T.dec); }
  function fmtTime(sec) { sec = Math.round(sec); var m = Math.floor(sec / 60), s = sec % 60; return m + ":" + (s < 10 ? "0" : "") + s; }

  /* menu mobilne: zamknij po kliknięciu linku */
  $$(".menu-panel a").forEach(function (a) { a.addEventListener("click", function () { var d = a.closest("details"); if (d) d.open = false; }); });

  /* zakładki demo */
  var tabs = $$(".tab");
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () { select(tab); });
    tab.addEventListener("keydown", function (e) {
      var i = tabs.indexOf(tab);
      if (e.key === "ArrowRight") { select(tabs[(i + 1) % tabs.length]); tabs[(i + 1) % tabs.length].focus(); }
      if (e.key === "ArrowLeft") { select(tabs[(i + tabs.length - 1) % tabs.length]); tabs[(i + tabs.length - 1) % tabs.length].focus(); }
    });
  });
  function select(tab) {
    tabs.forEach(function (t) { var on = t === tab; t.setAttribute("aria-selected", on); t.tabIndex = on ? 0 : -1; $("#" + t.getAttribute("aria-controls")).hidden = !on; });
    if (tab.id === "tab-stats") drawChart();
  }

  /* 1) kategoria IWSA wg temperatury */
  var tRange = $("#temp-range"), tNum = $("#temp-num"), tOut = $("#temp-out"), tBig = $("#temp-big");
  function iwsa() {
    var v = parseFloat(String(tNum.value).replace(",", "."));
    if (isNaN(v)) return;
    v = Math.round(v * 10) / 10;
    tBig.textContent = fmtNum(v, 1) + " °C";
    var html = "";
    if (v < -2) html = '<span class="cat cat-X">?</span><h3>' + T.below + "</h3>";
    else if (v > 10) html = '<span class="cat cat-X">?</span><h3>' + T.above + "</h3>";
    else {
      var c = v <= 0 ? "A" : v <= 5 ? "B" : "C";
      var border = (v === 0) ? "A / B" : (v === 5) ? "B / C" : "";
      var d = c === "A" ? "25, 50, 100, 200 m" : c === "B" ? "25, 50, 100, 200 m" + T.dist450 : "25, 50, 100, 200, 450 m" + T.dist1000;
      html = '<span class="cat cat-' + c + '">' + (border || c) + "</span><h3>" + T.cats + (border || c) + " — " + T.cat[c] + "</h3><p>" + T.dists + d + ".</p>" +
        (border ? "<p>" + T.border + border + T.borderTail + "</p>" : "");
    }
    tOut.innerHTML = html;
  }
  if (tRange) {
    tRange.addEventListener("input", function () { tNum.value = tRange.value; iwsa(); });
    tNum.addEventListener("input", function () { var v = parseFloat(String(tNum.value).replace(",", ".")); if (!isNaN(v)) tRange.value = Math.max(-2.5, Math.min(11, v)); iwsa(); });
    iwsa();
  }

  /* 2) dystans ICP i tempo */
  var dist = 250, dBtns = $$("#dist-chips button");
  function parseTime(s) {
    s = String(s).trim().replace(",", ".");
    if (!s) return null;
    var m = s.match(/^(\d+):(\d{1,2})(?:\.(\d+))?$/);
    if (m) { var secs = +m[1] * 60 + +m[2] + (m[3] ? parseFloat("0." + m[3]) : 0); return +m[2] < 60 ? secs : NaN; }
    if (/^\d+(\.\d+)?$/.test(s)) return parseFloat(s);
    return NaN;
  }
  function pace() {
    var out = $("#pace-out"), t = parseTime($("#pace-time").value), real = parseFloat(String($("#pace-real").value).replace(",", "."));
    var use = isNaN(real) || real <= 0 ? dist : real;
    var cls = dist <= 100 ? T.sprint : T.endurance;
    var h = '<h3>' + dist + " m — " + cls + "</h3>";
    if (t === null) h += "<p>" + T.noTime + "</p>";
    else if (isNaN(t) || t <= 0) h += "<p>" + T.badTime + "</p>";
    else {
      h += '<div class="bigstat">' + fmtTime(t / use * 100) + T.per100 + "</div><p>" + T.pace + ": " + fmtTime(t) + " / " + use + " m" + "</p>";
      if (use !== dist) h += "<p>" + T.diff + (use - dist > 0 ? "+" : "") + (use - dist) + " m.</p>";
      h += "<p>" + (t > 1500 ? T.limitOver : T.limitOk) + "</p>";
    }
    out.innerHTML = h;
  }
  dBtns.forEach(function (b) {
    b.addEventListener("click", function () { dist = +b.dataset.d; dBtns.forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); $("#pace-real").value = ""; pace(); });
  });
  if ($("#pace-time")) { $("#pace-time").addEventListener("input", pace); $("#pace-real").addEventListener("input", pace); pace(); }

  /* 3) statystyki: czas vs temperatura (PRZYKŁADOWE dane demonstracyjne) */
  // DEMO DATA: wymyślone punkty [temp °C, sekundy, data, miejsce] — nie są prawdziwymi wynikami.
  var DATA = {
    100: [[0.6, 99, "12.12", "A"], [1.4, 96, "19.12", "A"], [2.2, 94, "02.01", "B"], [3.0, 95, "16.01", "B"], [3.8, 91, "30.01", "B"], [4.6, 90, "13.02", "B"], [5.9, 88, "06.03", "C"], [7.2, 86, "20.03", "C"]],
    250: [[1.0, 252, "05.12", "A"], [1.8, 247, "14.12", "A"], [2.4, 228, "28.12", "B"], [3.1, 236, "11.01", "B"], [4.0, 229, "25.01", "B"], [4.6, 221, "08.02", "B"], [5.8, 216, "01.03", "C"], [6.7, 213, "15.03", "C"]],
    500: [[0.8, 566, "07.12", "A"], [1.6, 548, "21.12", "A"], [2.5, 531, "04.01", "B"], [3.4, 524, "18.01", "B"], [4.2, 512, "01.02", "B"], [5.3, 503, "22.02", "C"], [6.1, 497, "08.03", "C"], [7.0, 489, "22.03", "C"]]
  };
  var PLACES = { pl: { A: "Zalew – plaża", B: "Jezioro – pomost", C: "Basen miejski" }, en: { A: "Lake – beach", B: "Lake – jetty", C: "City pool" } };
  var cDist = 250, cSel = -1;
  function drawChart() {
    var svg = $("#chart"); if (!svg) return;
    var pts = DATA[cDist], W = 640, H = 320, L = 58, R = 18, Tp = 18, B = 46;
    var ys = pts.map(function (p) { return p[1]; }), y0 = Math.floor((Math.min.apply(0, ys) - 8) / 10) * 10, y1 = Math.ceil((Math.max.apply(0, ys) + 8) / 10) * 10;
    var x0 = 0, x1 = 8;
    function X(v) { return L + (v - x0) / (x1 - x0) * (W - L - R); }
    function Y(v) { return H - B - (v - y0) / (y1 - y0) * (H - B - Tp); }
    var s = "";
    for (var i = 0; i <= 4; i++) { var yy = y0 + (y1 - y0) * i / 4; s += '<line x1="' + L + '" x2="' + (W - R) + '" y1="' + Y(yy) + '" y2="' + Y(yy) + '" stroke="rgba(111,216,255,.14)"/><text x="' + (L - 8) + '" y="' + (Y(yy) + 4) + '" text-anchor="end">' + fmtTime(yy) + "</text>"; }
    for (var t = 0; t <= 8; t += 2) s += '<text x="' + X(t) + '" y="' + (H - B + 20) + '" text-anchor="middle">' + t + "</text>";
    s += '<text x="' + (L + (W - L - R) / 2) + '" y="' + (H - 6) + '" text-anchor="middle">' + T.axisT + "</text>";
    s += '<line x1="' + X(0) + '" x2="' + X(0) + '" y1="' + Tp + '" y2="' + (H - B) + '" stroke="rgba(111,216,255,.35)" stroke-dasharray="4 4"/><line x1="' + X(5) + '" x2="' + X(5) + '" y1="' + Tp + '" y2="' + (H - B) + '" stroke="rgba(111,216,255,.35)" stroke-dasharray="4 4"/>';
    var col = { A: "#bff0ff", B: "#6fd8ff", C: "#2a9fd6" };
    pts.forEach(function (p, i) {
      var c = p[0] <= 0 ? "A" : p[0] <= 5 ? "B" : "C";
      s += '<circle data-i="' + i + '" tabindex="0" role="button" aria-label="' + fmtNum(p[0], 1) + " °C, " + fmtTime(p[1]) + '" cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="' + (i === cSel ? 9 : 6) + '" fill="' + col[c] + '"' + (i === cSel ? ' class="sel" stroke="#fff" stroke-width="2"' : "") + "/>";
    });
    svg.innerHTML = s;
    $$("circle", svg).forEach(function (c) { function go() { cSel = +c.dataset.i; drawChart(); info(); } c.addEventListener("click", go); c.addEventListener("keydown", function (e) { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); go(); } }); });
    info();
  }
  function info() {
    var pts = DATA[cDist], out = $("#chart-out"), best = pts.reduce(function (a, b) { return b[1] < a[1] ? b : a; });
    var h = "";
    if (cSel >= 0) { var p = pts[cSel]; h += '<div class="bigstat">' + fmtTime(p[1]) + "</div><p>" + cDist + " m · " + fmtNum(p[0], 1) + " °C · " + p[2] + " · " + PLACES[LANG][p[3]] + "</p>";
      var near = pts.filter(function (q, i) { return i !== cSel && Math.abs(q[0] - p[0]) <= 1; });
      h += "<p>" + T.inRange + ": " + (near.length ? fmtTime(Math.min.apply(0, near.map(function (q) { return q[1]; }))) : T.none) + ".</p>"; }
    else h += "<p>" + T.pick + "</p>";
    h += "<p>" + T.best + ": <b>" + fmtTime(best[1]) + "</b> (" + fmtNum(best[0], 1) + " °C).</p>";
    out.innerHTML = h;
  }
  $$("#chart-dist button").forEach(function (b) { b.addEventListener("click", function () { cDist = +b.dataset.d; cSel = -1; $$("#chart-dist button").forEach(function (x) { x.setAttribute("aria-pressed", x === b); }); drawChart(); }); });

  /* galeria + lightbox */
  var kind = "venu", shots = $$(".shot img"), lb = $("#lightbox"), idx = 0;
  $$("[data-bezel]").forEach(function (b) {
    b.addEventListener("click", function () {
      kind = b.dataset.bezel; $$("[data-bezel]").forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      shots.forEach(function (im) { im.src = im.dataset.base + "-" + kind + "-" + LANG + ".webp"; });
    });
  });
  function show(i) {
    idx = (i + shots.length) % shots.length;
    var im = shots[idx]; $("#lb-img").src = im.src; $("#lb-img").alt = im.alt; $("#lb-cap").textContent = (idx + 1) + T.of + shots.length + " — " + im.closest("figure").querySelector("figcaption").textContent;
  }
  if (lb) {
    $$(".shot button").forEach(function (b, i) { b.addEventListener("click", function () { show(i); if (lb.showModal) lb.showModal(); else lb.setAttribute("open", ""); }); });
    $("#lb-prev").addEventListener("click", function () { show(idx - 1); });
    $("#lb-next").addEventListener("click", function () { show(idx + 1); });
    $("#lb-close").addEventListener("click", function () { lb.close(); });
    lb.addEventListener("click", function (e) { if (e.target === lb || e.target.classList.contains("lb")) lb.close(); });
    lb.addEventListener("keydown", function (e) { if (e.key === "ArrowLeft") show(idx - 1); if (e.key === "ArrowRight") show(idx + 1); });
    var sx = null;
    lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1)); sx = null; });
  }

  /* lekki odtwarzacz wideo */
  $$(".player").forEach(function (p) {
    var v = $("video", p), btn = $(".player-btn", p), big = $(".player-big", p), bar = $(".player-bar", p), fill = $(".player-bar i", p), tm = $(".player-time", p);
    var PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>', PAUSE = '<svg viewBox="0 0 24 24"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>';
    v.controls = false; p.classList.add("paused");
    function toggle() { if (v.paused) v.play(); else v.pause(); }
    v.addEventListener("play", function () { p.classList.remove("paused"); p.classList.add("started"); btn.innerHTML = PAUSE; btn.setAttribute("aria-label", T.pause); });
    v.addEventListener("pause", function () { p.classList.add("paused"); btn.innerHTML = PLAY; btn.setAttribute("aria-label", T.play); });
    v.addEventListener("timeupdate", function () { if (v.duration) { fill.style.width = (v.currentTime / v.duration * 100) + "%"; tm.textContent = fmtTime(v.currentTime) + " / " + fmtTime(v.duration); } });
    v.addEventListener("loadedmetadata", function () { tm.textContent = "0:00 / " + fmtTime(v.duration); });
    btn.addEventListener("click", toggle); big.addEventListener("click", toggle); v.addEventListener("click", toggle);
    bar.addEventListener("click", function (e) { var r = bar.getBoundingClientRect(); if (v.duration) v.currentTime = (e.clientX - r.left) / r.width * v.duration; });
    bar.addEventListener("keydown", function (e) { if (e.key === "ArrowRight") v.currentTime += 2; if (e.key === "ArrowLeft") v.currentTime -= 2; });
  });

  /* sprawdzanie modelu zegarka */
  var MODELS = [
    ["Venu", "tbc"], ["Venu 2", "plan"], ["Venu 2 Plus", "plan"], ["Venu 2S", "plan"], ["Venu 3", "plan"], ["Venu 3S", "plan"], ["Venu 4", "plan"], ["Venu Sq", "plan"], ["Venu Sq 2", "plan"], ["Venu X1", "plan"],
    ["Forerunner 55", "tbc"], ["Forerunner 165", "plan"], ["Forerunner 255", "plan"], ["Forerunner 265", "plan"], ["Forerunner 955", "plan"], ["Forerunner 965", "plan"], ["Forerunner 170", "plan"], ["Forerunner 570", "plan"], ["Forerunner 970", "plan"],
    ["fēnix 6", "plan"], ["fēnix 6S", "plan"], ["fēnix 6X Pro", "plan"], ["fēnix 7", "plan"], ["fēnix 7S", "plan"], ["fēnix 7X", "plan"], ["fēnix 8", "plan"],
    ["Swim 2", "no"]
  ];
  var ST = { pl: { plan: "Planowany", tbc: "Do potwierdzenia", no: "Nieobsługiwany" }, en: { plan: "Planned", tbc: "To be confirmed", no: "Not supported" } }[LANG];
  var NOTE = { pl: { no: "Swim 2 obsługuje tylko tarcze, nie aplikacje.", tbc: "Starszy model bez wybierania tekstu — wejdzie, jeśli pozwolą testy." }, en: { no: "Swim 2 only supports watch faces, not apps.", tbc: "Older model without text picker — included if testing allows." } }[LANG];
  function norm(s) { return s.toLowerCase().replace(/ē/g, "e").replace(/[^a-z0-9]+/g, ""); }
  var q = $("#model-q"), ql = $("#model-list");
  function renderModels() {
    var n = norm(q.value), res = MODELS.filter(function (m) { return !n || norm(m[0]).indexOf(n) !== -1; });
    var out = $("#model-out");
    out.textContent = !n ? T.none2 : (res.length ? "" : T.nomatch);
    ql.innerHTML = res.map(function (m) { return '<li><span>' + m[0] + '</span><span class="st st-' + m[1] + '" title="' + (NOTE[m[1]] || "") + '">' + ST[m[1]] + "</span></li>"; }).join("");
  }
  if (q) { q.addEventListener("input", renderModels); renderModels(); }

  /* kopiowanie adresu e-mail */
  $$("[data-copy]").forEach(function (b) {
    b.addEventListener("click", function () {
      var txt = b.dataset.copy;
      (navigator.clipboard ? navigator.clipboard.writeText(txt) : Promise.reject()).then(function () { b.textContent = T.copyOk; }, function () { window.prompt("", txt); });
      setTimeout(function () { b.textContent = T.copy; }, 1800);
    });
  });
})();

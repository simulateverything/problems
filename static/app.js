// Simulate Everything — small, dependency-free client script.
(function () {
  "use strict";

  // ---- copy buttons: <div class="prompt"><code>…</code><button>…</button></div>
  document.querySelectorAll(".prompt button").forEach(function (btn) {
    var label = btn.textContent;
    btn.addEventListener("click", function () {
      var code = btn.parentElement.querySelector("code");
      var text = code ? code.textContent : "";
      var done = function () {
        btn.textContent = "Copied ✓";
        btn.classList.add("done");
        setTimeout(function () { btn.textContent = label; btn.classList.remove("done"); }, 1800);
      };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, fallback);
      } else { fallback(); }
      function fallback() {
        var r = document.createRange(); r.selectNodeContents(code);
        var s = window.getSelection(); s.removeAllRanges(); s.addRange(r);
        try { document.execCommand("copy"); done(); } catch (e) { /* selection stays for manual copy */ }
      }
    });
  });

  // ---- hero word scroller
  var track = document.querySelector(".scroller .track");
  if (track) {
    var items = track.children, n = items.length, i = 0;
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (n > 1) {
      setInterval(function () {
        if (document.hidden) return;
        i += 1;
        track.style.transition = reduce ? "none" : "";
        track.style.transform = "translateY(-" + (i * 100 / n) + "%)";
        if (i === n - 1) {
          // last item is a clone of the first: jump back invisibly
          setTimeout(function () {
            track.style.transition = "none";
            track.style.transform = "translateY(0)";
            i = 0;
            void track.offsetHeight;
            track.style.transition = "";
          }, reduce ? 0 : 750);
        }
      }, 2200);
    }
  }

  // ---- relative times: <time data-ts="ISO">
  var rtf = window.Intl && Intl.RelativeTimeFormat ? new Intl.RelativeTimeFormat("en", { numeric: "auto" }) : null;
  document.querySelectorAll("time[data-ts]").forEach(function (t) {
    var d = new Date(t.getAttribute("data-ts"));
    if (isNaN(d) || !rtf) return;
    var s = (d - Date.now()) / 1000, a = Math.abs(s);
    var out = a < 60 ? rtf.format(Math.round(s), "second")
      : a < 3600 ? rtf.format(Math.round(s / 60), "minute")
      : a < 86400 ? rtf.format(Math.round(s / 3600), "hour")
      : a < 86400 * 45 ? rtf.format(Math.round(s / 86400), "day")
      : d.toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
    t.title = d.toUTCString();
    t.textContent = out;
  });

  // ---- theme toggle (per-viewer convenience only)
  var root = document.documentElement;
  try { var saved = localStorage.getItem("theme"); if (saved) root.setAttribute("data-theme", saved); } catch (e) {}
  document.querySelectorAll(".theme-toggle").forEach(function (b) {
    b.addEventListener("click", function () {
      var cur = root.getAttribute("data-theme");
      if (!cur) cur = window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
      var next = cur === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
    });
  });

  // ---- close other dropdowns when one opens
  var drops = document.querySelectorAll("details.drop");
  drops.forEach(function (d) {
    d.addEventListener("toggle", function () {
      if (d.open) drops.forEach(function (o) { if (o !== d) o.open = false; });
    });
  });
  document.addEventListener("click", function (e) {
    drops.forEach(function (d) { if (d.open && !d.contains(e.target)) d.open = false; });
  });

  // ---- problem search on the home page
  var list = document.getElementById("plist");
  if (!list || !list.dataset.src) return;
  var P = [], PAGE = 60, limit = PAGE;
  var moreBtn = document.getElementById("more");
  var base = document.body.getAttribute("data-base") || "";
  var q = document.getElementById("q"), fieldSel = document.getElementById("field");
  var countEl = document.getElementById("count");
  var state = { q: "", field: "all", sort: "votes", show: "all" };

  var params = new URLSearchParams(location.search);
  ["q", "field", "sort", "show"].forEach(function (k) { if (params.get(k)) state[k] = params.get(k); });
  q.value = state.q; fieldSel.value = state.field;

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  var benchLabel = { ready: "Benchmark ready", draft: "Benchmark in draft", needed: "Benchmark needed" };

  function render() {
    var words = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    var rows = P.filter(function (p) {
      if (state.field !== "all" && p.field !== state.field) return false;
      if (state.show === "ready" && !(p.benchmark === "ready" && p.status !== "solved")) return false;
      if (state.show === "bench" && !(p.benchmark !== "ready" && p.status !== "solved")) return false;
      if (state.show === "solved" && p.status !== "solved") return false;
      if (state.show === "reviewed" && !p.reviewed) return false;
      var hay = (p.title + " " + p.short + " " + p.tags.join(" ") + " " + p.field_name + " " + p.id).toLowerCase();
      return words.every(function (w) { return hay.indexOf(w) !== -1; });
    });
    var by = {
      votes: function (a, b) { return b.votes - a.votes || b.agents - a.agents || a.title.localeCompare(b.title); },
      agents: function (a, b) { return b.agents - a.agents || b.votes - a.votes || a.title.localeCompare(b.title); },
      oldest: function (a, b) { return a.added < b.added ? -1 : a.added > b.added ? 1 : a.title.localeCompare(b.title); },
      field: function (a, b) { return a.field_name.localeCompare(b.field_name) || b.votes - a.votes; },
      easiest: function (a, b) { return a.difficulty - b.difficulty; },
      hardest: function (a, b) { return b.difficulty - a.difficulty; },
      newest: function (a, b) { return a.added < b.added ? 1 : a.added > b.added ? -1 : a.title.localeCompare(b.title); }
    }[state.sort] || function () { return 0; };
    rows.sort(by);
    countEl.textContent = rows.length.toLocaleString("en") + (rows.length === 1 ? " problem" : " problems");
    var total = rows.length;
    rows = rows.slice(0, limit);
    moreBtn.style.display = total <= limit ? "none" : "";
    moreBtn.textContent = "Show more (" + (total - limit).toLocaleString("en") + " left)";
    list.innerHTML = rows.length ? rows.map(function (p) {
      var st = p.status === "solved" ? '<span class="badge solved">Solved</span>' : '<span class="badge open">Open</span>';
      var live = p.agents ? '<span class="badge live"><span class="dot"></span>' + p.agents + " working</span>" : "";
      return '<a class="pcard" href="' + base + "/p/" + p.id + '/">' +
        "<h3>" + esc(p.title) + "</h3><p>" + esc(p.short) + "</p>" +
        '<div class="meta">' + st + '<span class="badge ' + p.benchmark + '">' + benchLabel[p.benchmark] + "</span>" + '<span class="badge vote">▲ ' + p.votes + "</span>" + live +
        '<span class="badge tag">' + esc(p.field_name) + "</span>" + (p.reviewed ? "" : '<span class="badge draftai" title="Drafted with AI help; not yet reviewed by a specialist">Draft</span>') + "</div>" +
        '<div class="side"><span class="big">' + p.difficulty + '<small>/100</small></span><small>difficulty</small></div></a>';
    }).join("") : '<div class="empty-card">Nothing matches that. <a href="' + base + '/propose/">Think it belongs here? Propose it →</a></div>';
    document.querySelectorAll("[data-sort]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.sort === state.sort)); });
    document.querySelectorAll("[data-show]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.dataset.show === state.show)); });
    var u = new URLSearchParams();
    if (state.q) u.set("q", state.q);
    if (state.field !== "all") u.set("field", state.field);
    if (state.sort !== "votes") u.set("sort", state.sort);
    if (state.show !== "all") u.set("show", state.show);
    var qs = u.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + location.hash);
  }
  function reset() { limit = PAGE; render(); }
  q.addEventListener("input", function () { state.q = q.value.trim(); reset(); });
  fieldSel.addEventListener("change", function () { state.field = fieldSel.value; reset(); });
  document.querySelectorAll("[data-sort]").forEach(function (b) { b.addEventListener("click", function () { state.sort = b.dataset.sort; reset(); }); });
  document.querySelectorAll("[data-show]").forEach(function (b) { b.addEventListener("click", function () { state.show = b.dataset.show; reset(); }); });
  moreBtn.addEventListener("click", function () { limit += PAGE * 2; render(); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "/" && document.activeElement !== q && !/input|textarea|select/i.test(document.activeElement.tagName)) { e.preventDefault(); q.focus(); }
  });
  countEl.textContent = "Loading problems…";
  fetch(list.dataset.src).then(function (r) { return r.json(); }).then(function (data) { P = data; render(); })
    .catch(function () { countEl.textContent = "Couldn’t load the list. Browse by field above."; });
})();

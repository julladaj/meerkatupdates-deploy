/* Meerkat Updates — site JS: lightweight search + theme toggle.
   No dependencies, no frameworks; ~3 KB minified. Deferred. */
(function () {
  "use strict";

  /* ---------- Theme toggle ---------- */
  var root = document.documentElement;
  var toggle = document.querySelector("[data-theme-toggle]");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("mu-theme", next); } catch (e) { /* private mode */ }
    });
  }

  /* ---------- Search ---------- */
  var form = document.querySelector("[data-part='search']");
  if (!form) return;
  var input = form.querySelector("[data-search-input]");
  var list = form.querySelector("[data-search-results]");
  var idxUrl = form.getAttribute("data-search-index");
  var noResults = form.getAttribute("data-no-results") || "No results";
  var data = null;
  var loading = false;
  var active = -1;
  var results = [];

  function load() {
    if (data || loading) return;
    loading = true;
    fetch(idxUrl, { credentials: "same-origin" })
      .then(function (r) { return r.json(); })
      .then(function (d) { data = d; loading = false; render(input.value); })
      .catch(function () { data = []; loading = false; });
  }

  function norm(s) { return (s || "").toLowerCase(); }

  function score(item, q) {
    var t = norm(item.title);
    var sum = norm(item.summary);
    var cats = (item.categories || []).map(norm).join(" ");
    var tags = (item.tags || []).map(norm).join(" ");
    var sc = 0;
    if (t.indexOf(q) !== -1) sc += 100 - t.indexOf(q);
    if (cats.indexOf(q) !== -1) sc += 40;
    if (tags.indexOf(q) !== -1) sc += 30;
    if (sum.indexOf(q) !== -1) sc += 10;
    return sc;
  }

  function fmtDate(iso) {
    try {
      var d = new Date(iso + "T00:00:00");
      return d.toLocaleDateString(undefined, { day: "numeric", month: "short", year: "numeric" });
    } catch (e) { return iso; }
  }

  function close() {
    list.hidden = true;
    active = -1;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
  }

  function render(q) {
    q = norm(q.trim());
    list.textContent = "";
    active = -1;
    if (!q) { close(); results = []; return; }
    if (!data) { load(); close(); return; }
    results = data
      .map(function (it) { return { it: it, sc: score(it, q) }; })
      .filter(function (x) { return x.sc > 0; })
      .sort(function (a, b) { return b.sc - a.sc; })
      .slice(0, 8)
      .map(function (x) { return x.it; });
    input.setAttribute("aria-expanded", "true");
    if (!results.length) {
      var none = document.createElement("li");
      none.setAttribute("role", "presentation");
      none.className = "search-none";
      none.textContent = noResults;
      list.appendChild(none);
      list.hidden = false;
      return;
    }
    results.forEach(function (it, i) {
      var li = document.createElement("li");
      li.setAttribute("role", "option");
      li.id = "search-opt-" + i;
      var a = document.createElement("a");
      a.href = it.url;
      var cat = document.createElement("span");
      cat.className = "search-cat";
      cat.textContent = (it.categories || [])[0] || "";
      var title = document.createElement("span");
      title.className = "search-title";
      title.textContent = it.title;
      var time = document.createElement("time");
      time.className = "search-date";
      time.textContent = fmtDate(it.date);
      a.appendChild(cat);
      a.appendChild(title);
      a.appendChild(time);
      li.appendChild(a);
      list.appendChild(li);
    });
    list.hidden = false;
  }

  input.addEventListener("input", function () { render(input.value); });
  input.addEventListener("focus", function () { if (input.value.trim()) render(input.value); });

  input.addEventListener("keydown", function (e) {
    var opts = list.querySelectorAll("li[role='option']");
    if (e.key === "ArrowDown" || e.key === "ArrowUp") {
      if (!opts.length) return;
      e.preventDefault();
      active = e.key === "ArrowDown"
        ? (active + 1) % opts.length
        : (active - 1 + opts.length) % opts.length;
      for (var i = 0; i < opts.length; i++) {
        opts[i].classList.toggle("active", i === active);
      }
      input.setAttribute("aria-activedescendant", opts[active].id);
    } else if (e.key === "Enter") {
      e.preventDefault();
      var target = null;
      if (active >= 0 && opts[active]) target = opts[active].querySelector("a").href;
      else if (results.length) target = results[0].url;
      if (target) window.location.href = target;
    } else if (e.key === "Escape") {
      close();
    }
  });

  document.addEventListener("click", function (e) {
    if (!form.contains(e.target)) close();
  });
})();
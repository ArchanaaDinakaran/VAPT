/* PenPath: offline VAPT learning app. Vanilla JS, no dependencies. */
(function () {
  "use strict";
  const DATA = window.VAPT_DATA;
  const Q = DATA.questions;
  const QBY = Object.fromEntries(Q.map(q => [q.id, q]));
  const MODS = DATA.modules;
  const MOD = Object.fromEntries(MODS.map(m => [m.id, m]));
  const UNIT = Object.fromEntries(DATA.units.map(u => [u.id, u]));
  const UCOL = { u1: "var(--u1)", u2: "var(--u2)", u3: "var(--u3)" };
  const TYPE_LABEL = { mcq: "Multiple choice", multi: "Select all", order: "Put in order", match: "Match pairs", term: "Terminal", output: "Read the output", spot: "Spot the vuln" };
  const TYPE_ICON = { mcq: "◉", multi: "☑", order: "⇅", match: "⇄", term: ">_", output: "▤", spot: "🐞" };
  const $view = document.getElementById("view");

  /* ---------------- storage ---------------- */
  const KEY = "penpath.v1";
  const blank = () => ({ q: {}, cards: {}, mistakes: [], bookmarks: [], days: {}, best: {}, settings: { light: false, goal: 20 }, topics: {} });
  let S; let MISTAKE_MODE = false;
  try { S = Object.assign(blank(), JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { S = blank(); }
  let saveT;
  function save() { clearTimeout(saveT); saveT = setTimeout(() => { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }, 150); }

  /* ---------------- helpers ---------------- */
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const today = () => { const d = new Date(); return d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); };
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const pct = (a, b) => b ? Math.round(100 * a / b) : 0;
  function toast(msg) { const t = document.getElementById("toast"); t.textContent = msg; t.hidden = false; clearTimeout(t._t); t._t = setTimeout(() => t.hidden = true, 1800); }
  function setDayActivity(n) { const d = today(); S.days[d] = (S.days[d] || 0) + n; save(); }
  function streak() {
    let n = 0; const d = new Date();
    if (!S.days[today()]) d.setDate(d.getDate() - 1); // streak survives until end of today
    for (;;) { const k = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); if (S.days[k]) { n++; d.setDate(d.getDate() - 1); } else break; }
    return n;
  }
  function refreshChrome() { document.getElementById("streakChip").textContent = "🔥 " + streak(); document.body.classList.toggle("light", !!S.settings.light); }

  /* mastery = questions whose latest attempt was correct */
  function modStats(mid) {
    const qs = Q.filter(q => q.module === mid); let seen = 0, mastered = 0;
    qs.forEach(q => { const r = S.q[q.id]; if (r) { seen++; if (r.last) mastered++; } });
    return { total: qs.length, seen, mastered, p: pct(mastered, qs.length) };
  }
  function record(q, ok) {
    const r = S.q[q.id] || { s: 0, c: 0 };
    r.s++; if (ok) r.c++; r.last = ok ? 1 : 0; r.t = Date.now(); S.q[q.id] = r;
    const tk = q.module + "|" + q.topic; const t = S.topics[tk] || { s: 0, c: 0 }; t.s++; if (ok) t.c++; S.topics[tk] = t;
    const mi = S.mistakes.indexOf(q.id);
    if (!ok && mi < 0) S.mistakes.push(q.id);
    if (ok && mi >= 0 && r.last && MISTAKE_MODE) S.mistakes.splice(mi, 1);
    setDayActivity(1); save();
  }

  /* ---------------- SRS (SM-2 variant) ---------------- */
  const DAY = 86400000;
  function allCards() {
    const list = [];
    MODS.forEach(m => m.cards.forEach((c, i) => list.push({ id: m.id + "#" + i, front: c[0], back: c[1], mod: m.id })));
    return list;
  }
  const CARDS = allCards();
  function mistakeCards() {
    return S.mistakes.filter(id => QBY[id]).map(id => { const q = QBY[id]; return { id: "q:" + id, front: q.q, back: answerText(q) + "\n\n" + q.exp, mod: q.module, isQ: true }; });
  }
  function grade(cardId, g) { // g: 0 again, 1 hard, 2 good, 3 easy
    const c = S.cards[cardId] || { ef: 2.5, iv: 0, reps: 0, due: 0 };
    const qv = [1, 3, 4, 5][g];
    if (qv < 3) { c.reps = 0; c.iv = 0; c.due = Date.now() + 10 * 60000; }
    else {
      c.reps++;
      if (c.reps === 1) c.iv = g === 3 ? 3 : 1; else if (c.reps === 2) c.iv = g === 1 ? 3 : 6; else c.iv = Math.round(c.iv * (g === 1 ? 1.2 : c.ef) * (g === 3 ? 1.3 : 1));
      c.ef = Math.max(1.3, c.ef + 0.1 - (5 - qv) * (0.08 + (5 - qv) * 0.02));
      c.due = Date.now() + c.iv * DAY;
    }
    S.cards[cardId] = c; setDayActivity(1); save();
  }
  const isDue = id => S.cards[id] && S.cards[id].due <= Date.now();
  const isNew = id => !S.cards[id];
  function dueCount() { return CARDS.filter(c => isDue(c.id)).length + mistakeCards().filter(c => isDue(c.id) || isNew(c.id)).length; }

  function answerText(q) {
    switch (q.type) {
      case "mcq": case "output": return "✔ " + q.opts[q.a];
      case "multi": return q.a.map(i => "✔ " + q.opts[i]).join("\n");
      case "order": return q.items.map((x, i) => (i + 1) + ". " + x).join("\n");
      case "match": return q.pairs.map(p => p[0] + " → " + p[1]).join("\n");
      case "term": return "$ " + q.answers[0];
      case "spot": return q.a.map(i => "Line " + (i + 1) + ": " + q.lines[i].trim()).join("\n");
    }
    return "";
  }

  /* ---------------- router ---------------- */
  let cleanup = null;
  const routes = [
    [/^#?\/?$/, home], [/^#\/module\/(\w+)(?:\/(\w+))?$/, moduleView], [/^#\/quiz$/, quizView],
    [/^#\/review$/, reviewHub], [/^#\/cards\/([\w:]+)$/, cardsView], [/^#\/arena$/, arena], [/^#\/match\/(\w+)$/, matchGame],
    [/^#\/boss\/(\w+)$/, bossIntro], [/^#\/cvss$/, cvssLab], [/^#\/bank$/, bank], [/^#\/progress$/, progress], [/^#\/about$/, about]
  ];
  const TOP = ["", "#/", "#/review", "#/arena", "#/bank", "#/progress"];
  function go(h) { if (location.hash === h) route(); else location.hash = h; }
  function route() {
    if (cleanup) { try { cleanup(); } catch (e) {} cleanup = null; }
    const h = location.hash || "#/";
    document.getElementById("backBtn").hidden = TOP.includes(h);
    const tabMap = { "#/": "home", "": "home", "#/review": "review", "#/arena": "arena", "#/bank": "bank", "#/progress": "progress" };
    const tab = tabMap[h] || (h.startsWith("#/module") ? "home" : h.startsWith("#/cards") ? "review" : (h.startsWith("#/boss") || h.startsWith("#/match") || h.startsWith("#/cvss")) ? "arena" : "");
    document.querySelectorAll(".tabbar a").forEach(a => a.classList.toggle("on", a.dataset.tab === tab));
    for (const [re, fn] of routes) { const m = h.match(re); if (m) { $view.innerHTML = ""; $view.classList.remove("fade"); void $view.offsetWidth; $view.classList.add("fade"); fn(...m.slice(1)); refreshChrome(); window.scrollTo(0, 0); return; } }
    go("#/");
  }
  window.addEventListener("hashchange", route);
  document.getElementById("backBtn").onclick = () => history.length > 1 ? history.back() : go("#/");
  document.getElementById("brand").onclick = () => go("#/");

  /* ---------------- HOME ---------------- */
  function home() {
    const ans = S.days[today()] || 0, goal = S.settings.goal;
    const totalM = Q.filter(q => S.q[q.id] && S.q[q.id].last).length;
    const next = MODS.find(m => modStats(m.id).p < 70) || MODS[0];
    let html = `<section class="hero">
      <div class="row wrap"><div class="spacer"><div class="muted small">24CYS335 · Vulnerability Assessment & Penetration Testing</div>
      <h1>Think like a pentester.</h1></div></div>
      <div class="grid g3" style="margin:12px 0 14px">
        <div class="stat"><span class="muted small">Today</span><b>${ans}/${goal}</b><div class="bar"><i style="width:${Math.min(100, pct(ans, goal))}%"></i></div></div>
        <div class="stat"><span class="muted small">Cards due</span><b>${dueCount()}</b></div>
        <div class="stat"><span class="muted small">Mastered</span><b>${totalM}<span class="muted small"> / ${Q.length}</span></b></div>
      </div>
      <div class="row wrap">
        <a class="btn pri" href="#/module/${next.id}">▶ Continue: ${esc(next.title.split(":")[0].split("&")[0].trim())}</a>
        <button class="btn" id="daily">⚡ Daily 10</button>
        ${S.mistakes.length ? `<button class="btn" id="mist">↺ Fix ${S.mistakes.length} mistakes</button>` : ""}
      </div></section>
      <h2>Your engagement path</h2>
      <p class="muted small" style="margin-top:-4px">Follows your syllabus: Unit 1 → Unit 2 → Unit 3. Each module has a briefing, flashcards, practice and a match game.</p>`;
    DATA.units.forEach(u => {
      html += `<div class="unit-h"><span class="dot" style="background:${UCOL[u.id]}"></span><b>${u.name}</b><span class="muted">· ${esc(u.title)}</span></div><div class="chain">`;
      MODS.filter(m => m.unit === u.id).forEach(m => {
        const st = modStats(m.id);
        html += `<a class="mod" href="#/module/${m.id}"><div class="ic" style="box-shadow:inset 0 0 0 1px ${UCOL[u.id]}">${m.icon}</div>
          <div class="spacer"><div class="t">${esc(m.title)}</div><div class="s">${st.total} questions · ${m.cards.length} cards · ${st.seen ? st.seen + " attempted" : "not started"}</div></div>
          <div class="ring" style="--p:${st.p}" data-v="${st.p}%"></div></a>`;
      });
      html += `</div>`;
    });
    html += `<p class="muted small" style="margin-top:26px;text-align:center"><a href="#/about">About PenPath · how it works</a></p>`;
    $view.innerHTML = html;
    document.getElementById("daily").onclick = () => startQuiz(adaptivePick(Q, 10), { title: "Daily 10", source: "daily" });
    const mb = document.getElementById("mist"); if (mb) mb.onclick = () => startQuiz(shuffle(S.mistakes.map(id => QBY[id]).filter(Boolean)).slice(0, 15), { title: "Fix my mistakes", mistakeMode: true });
  }

  function adaptivePick(pool, n) {
    // unseen first, then wrong-last, then oldest correct
    const score = q => { const r = S.q[q.id]; if (!r) return 0 + Math.random(); if (!r.last) return 1 + Math.random(); return 2 + (r.t || 0) / 1e13 + Math.random() * 0.5; };
    return pool.slice().sort((a, b) => score(a) - score(b)).slice(0, n).sort(() => Math.random() - .5);
  }

  /* ---------------- MODULE ---------------- */
  function moduleView(mid, tab) {
    const m = MOD[mid]; if (!m) return go("#/");
    tab = tab || "brief";
    const st = modStats(mid); const u = UNIT[m.unit];
    const qs = Q.filter(q => q.module === mid);
    let html = `<div class="row"><div class="ic" style="font-size:30px">${m.icon}</div><div class="spacer"><div class="tag" style="color:${UCOL[m.unit]}">${u.name}</div><h1 style="margin-top:4px">${esc(m.title)}</h1></div><div class="ring" style="--p:${st.p}" data-v="${st.p}%"></div></div>
      <p class="muted small">📘 Syllabus: ${esc(m.syllabus)}</p>
      <div class="tabs">${[["brief", "Briefing"], ["practice", "Practice"], ["cards", "Flashcards"], ["topics", "Topics"]].map(([k, l]) => `<button class="chip ${tab === k ? "on" : ""}" data-t="${k}">${l}</button>`).join("")}</div><div id="mbody"></div>`;
    $view.innerHTML = html;
    $view.querySelectorAll("[data-t]").forEach(b => b.onclick = () => { history.replaceState(null, "", "#/module/" + mid + "/" + b.dataset.t); moduleView(mid, b.dataset.t); });
    const body = document.getElementById("mbody");
    if (tab === "brief") {
      body.innerHTML = `<div class="card"><h3>Key ideas before you practise</h3><ol class="brief">${m.brief.map(b => `<li>${esc(b)}</li>`).join("")}</ol></div>
        <div class="row wrap" style="margin-top:14px"><button class="btn pri" id="go1">Start practice →</button><a class="btn" href="#/cards/${mid}">Study ${m.cards.length} flashcards</a><a class="btn" href="#/match/${mid}">⏱ Match game</a></div>`;
      document.getElementById("go1").onclick = () => moduleView(mid, "practice");
    } else if (tab === "practice") {
      const cnt = { all: qs.length };
      const types = [...new Set(qs.map(q => q.type))];
      body.innerHTML = `<div class="card">
        <h3>Build your session</h3>
        <div class="muted small">Mode</div><div class="row wrap" style="margin:6px 0 12px" id="fMode">
          <button class="chip on" data-v="smart">🧠 Smart (unseen & wrong first)</button><button class="chip" data-v="random">🎲 Random</button><button class="chip" data-v="wrong">↺ Only my mistakes</button></div>
        <div class="muted small">Difficulty</div><div class="row wrap" style="margin:6px 0 12px" id="fDiff">
          <button class="chip on" data-v="0">All</button><button class="chip" data-v="1"><span class="d1">●</span> Easy</button><button class="chip" data-v="2"><span class="d2">●</span> Medium</button><button class="chip" data-v="3"><span class="d3">●</span> Hard</button></div>
        <div class="muted small">Question types</div><div class="row wrap" style="margin:6px 0 12px" id="fType">
          <button class="chip on" data-v="all">All types</button>${types.map(t => `<button class="chip" data-v="${t}">${TYPE_ICON[t]} ${TYPE_LABEL[t]} (${qs.filter(q => q.type === t).length})</button>`).join("")}</div>
        <div class="muted small">How many</div><div class="row wrap" style="margin:6px 0 12px" id="fN">
          <button class="chip" data-v="5">5</button><button class="chip on" data-v="10">10</button><button class="chip" data-v="20">20</button><button class="chip" data-v="9999">All (${cnt.all})</button></div>
        <div class="row"><span class="muted small" id="avail"></span><span class="spacer"></span><button class="btn pri" id="startP">Start ▶</button></div></div>`;
      const sel = { mode: "smart", d: "0", t: "all", n: "10" };
      const bind = (id, key) => document.querySelectorAll("#" + id + " .chip").forEach(c => c.onclick = () => { document.querySelectorAll("#" + id + " .chip").forEach(x => x.classList.remove("on")); c.classList.add("on"); sel[key] = c.dataset.v; upd(); });
      const pool = () => qs.filter(q => (sel.d === "0" || String(q.d) === sel.d) && (sel.t === "all" || q.type === sel.t) && (sel.mode !== "wrong" || S.mistakes.includes(q.id)));
      const upd = () => { const n = pool().length; document.getElementById("avail").textContent = n + " questions match"; document.getElementById("startP").disabled = !n; };
      bind("fMode", "mode"); bind("fDiff", "d"); bind("fType", "t"); bind("fN", "n"); upd();
      document.getElementById("startP").onclick = () => {
        const p = pool(), n = +sel.n;
        const list = sel.mode === "smart" ? adaptivePick(p, n) : shuffle(p).slice(0, n);
        startQuiz(list, { title: m.title, source: mid, mistakeMode: sel.mode === "wrong" });
      };
    } else if (tab === "cards") {
      const due = m.cards.filter((c, i) => isDue(mid + "#" + i)).length, nw = m.cards.filter((c, i) => isNew(mid + "#" + i)).length;
      body.innerHTML = `<div class="card"><div class="row"><div class="spacer"><h3>Flashcard deck</h3><div class="muted small">${m.cards.length} cards · ${nw} new · ${due} due</div></div><a class="btn pri" href="#/cards/${mid}">Study</a></div></div>
        <h2>All cards</h2>${m.cards.map(c => `<details class="qi"><summary><b>${esc(c[0])}</b></summary><div class="ans">${esc(c[1])}</div></details>`).join("")}`;
    } else if (tab === "topics") {
      const topics = [...new Set(qs.map(q => q.topic))];
      body.innerHTML = topics.map(t => {
        const tq = qs.filter(q => q.topic === t); const ms = tq.filter(q => S.q[q.id] && S.q[q.id].last).length;
        return `<div class="card" style="margin-bottom:10px"><div class="row"><div class="spacer"><b>${esc(t)}</b><div class="muted small">${tq.length} questions · ${ms} mastered</div></div><button class="btn" data-topic="${esc(t)}">Practise</button></div><div class="bar" style="margin-top:10px"><i style="width:${pct(ms, tq.length)}%"></i></div></div>`;
      }).join("");
      body.querySelectorAll("[data-topic]").forEach(b => b.onclick = () => startQuiz(adaptivePick(qs.filter(q => q.topic === b.dataset.topic), 10), { title: m.title + " · " + b.dataset.topic, source: mid }));
    }
  }

  /* ---------------- QUIZ ENGINE ---------------- */
  let SESSION = null;
  function startQuiz(list, opts) {
    if (!list.length) return toast("No questions to practise here yet");
    SESSION = Object.assign({ list: list.map(q => ({ q, view: prepView(q) })), i: 0, results: [], started: Date.now(), timer: 0 }, opts || {});
    MISTAKE_MODE = !!SESSION.mistakeMode;
    go("#/quiz");
  }
  function prepView(q) {
    if (q.type === "mcq" || q.type === "output" || q.type === "multi") return { perm: q.tf ? q.opts.map((_, i) => i) : shuffle(q.opts.map((_, i) => i)) };
    if (q.type === "order") return { pool: shuffle(q.items.map((_, i) => i)) };
    if (q.type === "match") return { right: shuffle(q.pairs.map((_, i) => i)) };
    return {};
  }
  function normCmd(s) {
    return String(s).replace(/[\u2018\u2019]/g, "'").replace(/[\u201c\u201d]/g, '"').trim().replace(/^[$#]\s+/, "").replace(/^(dz>|msf\d?>|meterpreter >)\s*/i, "")
      .replace(/\s+/g, " ").replace(/\s*(==|=|,)\s*/g, "$1").replace(/;$/, "").toLowerCase();
  }
  function termOK(q, input) {
    const n = normCmd(input); if (!n) return false;
    const variants = x => [x, x.replace(/^sudo /, ""), x.replace(/["']/g, "")];
    const inV = variants(n);
    return q.answers.some(a => { const an = normCmd(a); return variants(an).some(v => inV.includes(v)); });
  }

  function quizView() {
    if (!SESSION) return go("#/");
    const sess = SESSION;
    let tick = null;
    if (sess.timeLimit) {
      tick = setInterval(() => {
        const left = Math.max(0, sess.timeLimit - Math.floor((Date.now() - sess.started) / 1000));
        const el = document.getElementById("clock"); if (el) el.textContent = "⏱ " + Math.floor(left / 60) + ":" + String(left % 60).padStart(2, "0");
        if (left <= 0) { clearInterval(tick); while (sess.results.length < sess.list.length) sess.results.push({ q: sess.list[sess.results.length].q, ok: false, timeout: true }); sess.i = sess.list.length; renderQ(); }
      }, 500);
    }
    cleanup = () => { clearInterval(tick); document.onkeydown = null; };
    renderQ();

    function renderQ() {
      if (sess.i >= sess.list.length) return summary();
      const { q, view } = sess.list[sess.i];
      const m = MOD[q.module];
      let html = `<div class="qhead"><span class="muted small">${sess.i + 1}/${sess.list.length}</span><div class="progress"><i style="width:${pct(sess.i, sess.list.length)}%"></i></div>${sess.timeLimit ? `<span class="tag" id="clock">⏱</span>` : ""}<button class="icon-btn" id="quit" title="End session">✕</button></div>
        <div class="row wrap" style="gap:6px"><span class="tag">${TYPE_ICON[q.type]} ${TYPE_LABEL[q.type]}</span><span class="tag d${q.d}">${["", "Easy", "Medium", "Hard"][q.d]}</span><span class="tag">${m.icon} ${esc(q.topic)}</span>
        <button class="chip" id="bm" style="margin-left:auto">${S.bookmarks.includes(q.id) ? "★ Saved" : "☆ Save"}</button></div>
        <div class="qtext">${esc(q.q)}</div><div id="qbody"></div><div id="fb"></div>
        <div class="qfoot"><button class="btn pri wide" id="act" disabled>Check</button></div>`;
      $view.innerHTML = html;
      document.getElementById("quit").onclick = () => { if (sess.results.length) { sess.list = sess.list.slice(0, sess.results.length); sess.i = sess.list.length; renderQ(); } else go(sess.source && MOD[sess.source] ? "#/module/" + sess.source : "#/"); };
      document.getElementById("bm").onclick = e => { const k = S.bookmarks.indexOf(q.id); if (k < 0) S.bookmarks.push(q.id); else S.bookmarks.splice(k, 1); save(); e.target.textContent = k < 0 ? "★ Saved" : "☆ Save"; };
      const body = document.getElementById("qbody"), act = document.getElementById("act");
      const R = RENDER[q.type](q, view, body, ready => act.disabled = !ready);
      let checked = false;
      act.onclick = () => {
        if (!checked) {
          checked = true; const ok = R.check(); record(q, ok); sess.results.push({ q, ok });
          const fb = document.getElementById("fb");
          fb.innerHTML = `<div class="feedback ${ok ? "good" : "bad"}"><h3>${ok ? "✅ Correct" : "❌ Not quite"}</h3>
            ${ok ? "" : `<div class="block" style="margin:8px 0">${esc(answerText(q))}</div>`}<div>${esc(q.exp)}</div>
            ${!ok ? `<div class="hint">Added to your Mistakes deck for spaced review.</div>` : ""}</div>`;
          act.textContent = sess.i + 1 >= sess.list.length ? "See results" : "Next →"; act.disabled = false;
          fb.scrollIntoView({ behavior: "smooth", block: "nearest" });
        } else { sess.i++; renderQ(); }
      };
      document.onkeydown = e => {
        if (e.target.tagName === "INPUT") { if (e.key === "Enter" && !act.disabled) { e.preventDefault(); act.click(); } return; }
        if (e.key === "Enter" && !act.disabled) { e.preventDefault(); act.click(); }
        else if (/^[1-9]$/.test(e.key) && !checked) { const b = body.querySelectorAll("[data-k]")[+e.key - 1]; if (b) b.click(); }
      };
      const inp = body.querySelector("input"); if (inp) inp.focus();
    }

    function summary() {
      clearInterval(tick);
      const ok = sess.results.filter(r => r.ok).length, n = sess.results.length, p = pct(ok, n), secs = Math.round((Date.now() - sess.started) / 1000);
      let gradeTxt = "";
      if (sess.boss) {
        const g = p >= 90 ? "S" : p >= 75 ? "A" : p >= 60 ? "B" : p >= 40 ? "C" : "D";
        const key = "boss_" + sess.boss; const prev = S.best[key];
        if (prev === undefined || p > prev) { S.best[key] = p; save(); }
        gradeTxt = `<div class="tag" style="font-size:14px">Rank ${g}</div><div class="muted small" style="margin-top:6px">Personal best: ${Math.max(p, prev || 0)}%</div>`;
      }
      const wrongs = sess.results.filter(r => !r.ok);
      const tcount = {}; wrongs.forEach(r => { const k = MOD[r.q.module].icon + " " + r.q.topic; tcount[k] = (tcount[k] || 0) + 1; });
      $view.innerHTML = `<div class="card" style="text-align:center">
          <div class="muted small">${esc(sess.title || "Session")} complete</div>
          <div class="result-big ${p >= 75 ? "d1" : p >= 50 ? "d2" : "d3"}">${p}%</div>
          <div>${ok} of ${n} correct · ${Math.floor(secs / 60)}m ${secs % 60}s</div>${gradeTxt}
          <p class="muted">${p >= 90 ? "Excellent. You clearly understand this." : p >= 70 ? "Solid work. Review the misses below and you'll lock it in." : p >= 40 ? "Good start. The explanations below are where the learning happens." : "Every miss is now a flashcard. Revisit the briefing, then try again."}</p></div>
        ${Object.keys(tcount).length ? `<h2>Focus next on</h2><div class="card"><ul class="tiny-list">${Object.entries(tcount).sort((a, b) => b[1] - a[1]).map(([k, v]) => `<li>${esc(k)} (${v} missed)</li>`).join("")}</ul></div>` : ""}
        <div class="row wrap" style="margin:16px 0">
          ${wrongs.length ? `<button class="btn pri" id="retry">↺ Retry the ${wrongs.length} I missed</button>` : ""}
          ${wrongs.length ? `<a class="btn" href="#/cards/mistakes">🃏 Study mistakes as flashcards</a>` : ""}
          <button class="btn" id="again">New session</button></div>
        ${wrongs.length ? `<h2>Review</h2>` + wrongs.map(r => `<details class="qi"><summary>❌ ${esc(r.q.q)}</summary><div class="ans"><div class="block">${esc(answerText(r.q))}</div>${esc(r.q.exp)}</div></details>`).join("") : ""}`;
      const rb = document.getElementById("retry"); if (rb) rb.onclick = () => startQuiz(wrongs.map(r => r.q), { title: "Retry misses", source: sess.source, mistakeMode: true });
      document.getElementById("again").onclick = () => go(sess.boss ? "#/arena" : sess.source && MOD[sess.source] ? "#/module/" + sess.source + "/practice" : "#/");
      MISTAKE_MODE = false;
    }
  }

  /* ----- per-type renderers: return {check()} ----- */
  const RENDER = {
    mcq(q, v, el, ready) { return choice(q, v, el, ready, false); },
    output(q, v, el, ready) { el.innerHTML = `<div class="block">${esc(q.block)}</div><div id="oc"></div>`; return choice(q, v, el.querySelector("#oc"), ready, false); },
    multi(q, v, el, ready) { return choice(q, v, el, ready, true); },
    term(q, v, el, ready) {
      el.innerHTML = `<div class="term"><span class="pr">$</span><input autocapitalize="off" autocomplete="off" spellcheck="false" placeholder="type the command / answer"></div>${q.hint ? `<div class="hint">💡 Hint: <span class="mono">${esc(q.hint)}</span></div>` : ""}`;
      const inp = el.querySelector("input"); inp.oninput = () => ready(inp.value.trim().length > 0);
      return { check() { inp.disabled = true; const ok = termOK(q, inp.value); inp.parentElement.style.borderColor = ok ? "var(--acc)" : "var(--bad)"; return ok; } };
    },
    order(q, v, el, ready) {
      let placed = [];
      const draw = (res) => {
        el.innerHTML = `<div class="muted small">Tap items in the correct order. Tap a placed item to remove it.</div>
          <div class="slot"><div class="ord-list" id="ans">${placed.map((i, k) => `<div class="ord-item ${res ? (res[k] ? "ok" : "no") : ""}" data-p="${k}"><span class="n">${k + 1}</span>${esc(q.items[i])}</div>`).join("") || `<div class="muted small">Your order appears here…</div>`}</div></div>
          <div class="ord-list">${v.pool.filter(i => !placed.includes(i)).map(i => `<div class="ord-item" data-k="${i}" data-i="${i}"><span class="n">+</span>${esc(q.items[i])}</div>`).join("")}</div>`;
        if (res) return;
        el.querySelectorAll("[data-i]").forEach(d => d.onclick = () => { placed.push(+d.dataset.i); draw(); ready(placed.length === q.items.length); });
        el.querySelectorAll("[data-p]").forEach(d => d.onclick = () => { placed.splice(+d.dataset.p, 1); draw(); ready(false); });
      };
      draw();
      return { check() { const res = placed.map((i, k) => i === k); draw(res); return res.every(Boolean); } };
    },
    match(q, v, el, ready) {
      const pair = {}; let selL = null; const colors = ["#5aa9ff", "#ffb347", "#b48cff", "#3ddc97", "#ff8a5c", "#ff5d9e", "#7fd8ff"];
      const draw = (res) => {
        const used = Object.values(pair);
        el.innerHTML = `<div class="muted small" style="margin-bottom:8px">Tap a left item, then its match on the right.</div><div class="match"><div class="col">${q.pairs.map((p, i) => {
          const k = Object.keys(pair).indexOf(String(i)); const c = pair[i] !== undefined ? colors[Object.keys(pair).map(Number).indexOf(i) % colors.length] : null;
          return `<div class="mt ${selL === i ? "sel" : ""} ${res ? (res[i] ? "ok" : "no") : ""}" data-l="${i}" ${c ? `style="border-color:${c}"` : ""}>${esc(p[0])}${c ? `<span class="pn" style="background:${c}">${k + 1}</span>` : ""}</div>`; }).join("")}</div>
          <div class="col">${v.right.map(j => { const li = Object.keys(pair).find(k => pair[k] === j); const c = li !== undefined ? colors[Object.keys(pair).indexOf(li) % colors.length] : null;
            return `<div class="mt" data-r="${j}" ${c ? `style="border-color:${c}"` : ""}>${esc(q.pairs[j][1])}${c ? `<span class="pn" style="background:${c}">${Object.keys(pair).indexOf(li) + 1}</span>` : ""}</div>`; }).join("")}</div></div>
          ${res ? `` : ""}`;
        if (res) return;
        el.querySelectorAll("[data-l]").forEach(d => d.onclick = () => { const i = +d.dataset.l; if (pair[i] !== undefined) { delete pair[i]; } selL = i; draw(); ready(Object.keys(pair).length === q.pairs.length); });
        el.querySelectorAll("[data-r]").forEach(d => d.onclick = () => { if (selL === null) return toast("Pick a left item first"); const j = +d.dataset.r; Object.keys(pair).forEach(k => { if (pair[k] === j) delete pair[k]; }); pair[selL] = j; selL = null; draw(); ready(Object.keys(pair).length === q.pairs.length); });
      };
      draw();
      return { check() { const res = q.pairs.map((_, i) => pair[i] === i); draw(res); return res.every(Boolean); } };
    },
    spot(q, v, el, ready) {
      const sel = new Set();
      el.innerHTML = `<div class="muted small" style="margin-bottom:8px">Tap the vulnerable line(s). <span class="tag">${esc(q.lang || "code")}</span></div><div class="code">${q.lines.map((l, i) => `<div class="ln" data-k="${i}" data-i="${i}"><b>${i + 1}</b><span>${esc(l)}</span></div>`).join("")}</div>`;
      el.querySelectorAll(".ln").forEach(d => d.onclick = () => { if (d.classList.contains("ok") || d.classList.contains("no")) return; const i = +d.dataset.i; sel.has(i) ? sel.delete(i) : sel.add(i); d.classList.toggle("sel"); ready(sel.size > 0); });
      return { check() { el.querySelectorAll(".ln").forEach(d => { const i = +d.dataset.i; d.classList.remove("sel"); if (q.a.includes(i) && sel.has(i)) d.classList.add("ok"); else if (sel.has(i)) d.classList.add("no"); else if (q.a.includes(i)) d.classList.add("miss"); }); return q.a.length === sel.size && q.a.every(i => sel.has(i)); } };
    }
  };
  function choice(q, v, el, ready, multi) {
    const sel = new Set();
    el.innerHTML = `${multi ? `<div class="muted small" style="margin-bottom:8px">Select ALL that apply.</div>` : ""}<div class="opts">${v.perm.map((oi, k) => `<button class="opt" data-k="${k}" data-o="${oi}"><span class="k">${multi ? "☐" : String.fromCharCode(65 + k)}</span><span>${esc(q.opts[oi])}</span></button>`).join("")}</div>`;
    const btns = [...el.querySelectorAll(".opt")]; let locked = false;
    btns.forEach(b => b.onclick = () => {
      if (locked) return; const o = +b.dataset.o;
      if (multi) { sel.has(o) ? sel.delete(o) : sel.add(o); b.classList.toggle("sel"); b.querySelector(".k").textContent = sel.has(o) ? "☑" : "☐"; }
      else { sel.clear(); sel.add(o); btns.forEach(x => x.classList.remove("sel")); b.classList.add("sel"); }
      ready(sel.size > 0);
    });
    return { check() {
      locked = true; const correct = multi ? q.a : [q.a];
      btns.forEach(b => { const o = +b.dataset.o; b.classList.remove("sel"); if (correct.includes(o) && sel.has(o)) b.classList.add("ok"); else if (sel.has(o)) b.classList.add("no"); else if (correct.includes(o)) b.classList.add(multi ? "miss" : "ok"); });
      return correct.length === sel.size && correct.every(o => sel.has(o));
    } };
  }

  /* ---------------- FLASHCARDS ---------------- */
  function reviewHub() {
    const mc = mistakeCards();
    const dueAll = CARDS.filter(c => isDue(c.id)).length + mc.filter(c => isDue(c.id) || isNew(c.id)).length;
    let html = `<h1>Review</h1><p class="muted">Spaced repetition: cards you find hard come back sooner, easy ones fade out. A few minutes a day beats cramming.</p>
      <div class="grid g2">
        <a class="card" href="#/cards/due" style="text-decoration:none;color:inherit"><div class="muted small">Smart review</div><div class="big" style="font-size:28px;font-weight:800">${dueAll}</div><div class="muted small">due now + new mistakes</div></a>
        <a class="card" href="#/cards/mistakes" style="text-decoration:none;color:inherit"><div class="muted small">Mistakes deck</div><div class="big" style="font-size:28px;font-weight:800">${mc.length}</div><div class="muted small">auto-built from wrong answers</div></a>
      </div>
      <div class="row wrap" style="margin-top:12px"><a class="btn" href="#/cards/bookmarks">★ Saved questions (${S.bookmarks.length})</a><a class="btn" href="#/cards/all">🔀 Shuffle all ${CARDS.length} cards</a></div>
      <h2>Decks by module</h2>`;
    DATA.units.forEach(u => {
      html += `<div class="unit-h"><span class="dot" style="background:${UCOL[u.id]}"></span><b>${u.name}</b></div>`;
      MODS.filter(m => m.unit === u.id).forEach(m => {
        const ids = m.cards.map((_, i) => m.id + "#" + i); const learned = ids.filter(id => S.cards[id] && S.cards[id].reps > 0).length; const due = ids.filter(isDue).length;
        html += `<a class="mod" href="#/cards/${m.id}" style="margin-bottom:8px"><div class="ic">${m.icon}</div><div class="spacer"><div class="t">${esc(m.title)}</div><div class="s">${m.cards.length} cards · ${learned} learned${due ? ` · <b style="color:var(--warn)">${due} due</b>` : ""}</div></div><span class="muted">›</span></a>`;
      });
    });
    $view.innerHTML = html;
  }
  function cardsView(deck) {
    let list, title;
    if (deck === "due") { title = "Smart review"; list = CARDS.filter(c => isDue(c.id)).concat(mistakeCards().filter(c => isDue(c.id) || isNew(c.id))); if (list.length < 5) list = list.concat(shuffle(CARDS.filter(c => isNew(c.id))).slice(0, 10)); }
    else if (deck === "mistakes") { title = "Mistakes deck"; list = mistakeCards(); }
    else if (deck === "bookmarks") { title = "Saved questions"; list = S.bookmarks.filter(id => QBY[id]).map(id => ({ id: "q:" + id, front: QBY[id].q, back: answerText(QBY[id]) + "\n\n" + QBY[id].exp, isQ: true })); }
    else if (deck === "all") { title = "All cards"; list = shuffle(CARDS); }
    else { const m = MOD[deck]; if (!m) return go("#/review"); title = m.title; const all = CARDS.filter(c => c.mod === deck); list = all.filter(c => isDue(c.id)).concat(all.filter(c => isNew(c.id))); if (!list.length) list = shuffle(all); }
    list = deck === "all" ? list : shuffle(list);
    if (!list.length) { $view.innerHTML = `<h1>${esc(title)}</h1><div class="empty">Nothing here yet. ${deck === "mistakes" ? "Wrong answers from practice land here automatically." : deck === "bookmarks" ? "Tap ☆ Save on any question to keep it here." : ""}</div>`; return; }
    let i = 0, flipped = false, reverse = false; const queue = list.slice(); let done = 0;
    function draw() {
      if (i >= queue.length) { $view.innerHTML = `<div class="card" style="text-align:center"><div class="result-big">🎉</div><h2>Deck complete</h2><p class="muted">${done} reviews done. Come back tomorrow for the cards that are due.</p><a class="btn pri" href="#/review">Back to Review</a></div>`; return; }
      const c = queue[i]; flipped = false;
      const front = reverse && !c.isQ ? c.back : c.front, back = reverse && !c.isQ ? c.front : c.back;
      $view.innerHTML = `<div class="row"><b class="spacer">${esc(title)}</b><span class="muted small">${i + 1} / ${queue.length}</span></div>
        <div class="progress" style="margin:8px 0"><i style="width:${pct(i, queue.length)}%"></i></div>
        <div class="row wrap" style="gap:6px"><button class="chip ${reverse ? "on" : ""}" id="rev">⇄ ${reverse ? "Definition → Term" : "Term → Definition"}</button>${c.mod ? `<span class="tag">${MOD[c.mod].icon} ${esc(MOD[c.mod].title.split(",")[0])}</span>` : ""}</div>
        <div class="fc-wrap"><div class="fc" id="fc"><div class="face"><span class="lbl">${c.isQ ? "Question" : reverse ? "Definition" : "Term"}</span><div class="${c.isQ ? "back-t" : "front-t"}" style="white-space:pre-wrap">${esc(front)}</div><div class="muted small" style="margin-top:16px">Tap to flip · Space</div></div>
        <div class="face back"><span class="lbl">Answer</span><div class="back-t" style="white-space:pre-wrap;text-align:${c.isQ ? "left" : "center"}">${esc(back)}</div></div></div></div>
        <div class="grades" id="grades" style="visibility:hidden">
          <button class="btn" data-g="0" style="border-color:var(--bad)">Again<small>&lt;10m</small></button><button class="btn" data-g="1" style="border-color:var(--warn)">Hard<small>1</small></button>
          <button class="btn" data-g="2" style="border-color:var(--info)">Good<small>2</small></button><button class="btn" data-g="3" style="border-color:var(--acc)">Easy<small>3</small></button></div>`;
      const fc = document.getElementById("fc");
      const flip = () => { flipped = !flipped; fc.classList.toggle("flip", flipped); if (flipped) document.getElementById("grades").style.visibility = "visible"; };
      fc.onclick = flip;
      document.getElementById("rev").onclick = () => { reverse = !reverse; draw(); };
      document.querySelectorAll("[data-g]").forEach(b => b.onclick = () => rate(+b.dataset.g));
      function rate(g) { grade(c.id, g); done++; if (g === 0) queue.push(c); i++; draw(); }
      document.onkeydown = e => { if (e.key === " ") { e.preventDefault(); flip(); } else if (flipped && "1234".includes(e.key)) rate(+e.key - 1); };
    }
    cleanup = () => document.onkeydown = null;
    draw();
  }

  /* ---------------- ARENA ---------------- */
  function arena() {
    $view.innerHTML = `<h1>Arena</h1><p class="muted">Challenge yourself. Only your own personal bests are tracked: no rankings, no comparisons.</p>
      <h2>⚔ Boss fights</h2><p class="muted small" style="margin-top:-4px">A timed mock exam per unit: 20 mixed questions in 15 minutes, every question type, graded S–D.</p>
      <div class="grid">${DATA.units.map(u => `<a class="mod" href="#/boss/${u.id}"><div class="ic" style="box-shadow:inset 0 0 0 1px ${UCOL[u.id]}">👾</div><div class="spacer"><div class="t">${u.name} Boss: ${esc(u.title)}</div><div class="s">Personal best: ${S.best["boss_" + u.id] !== undefined ? S.best["boss_" + u.id] + "%" : "-"}</div></div><span>›</span></a>`).join("")}
      <a class="mod" href="#/boss/all"><div class="ic">🐉</div><div class="spacer"><div class="t">Final Boss: whole syllabus</div><div class="s">30 questions · 25 minutes · Personal best: ${S.best.boss_all !== undefined ? S.best.boss_all + "%" : "-"}</div></div><span>›</span></a></div>
      <h2>⏱ Match rush</h2><p class="muted small" style="margin-top:-4px">Quizlet-style: clear the board by matching terms to definitions as fast as you can.</p>
      <div class="row wrap">${MODS.map(m => `<a class="chip" href="#/match/${m.id}">${m.icon} ${esc(m.title.split(/[,&:]/)[0].trim())}${S.best["match_" + m.id] ? ` · ${S.best["match_" + m.id]}s` : ""}</a>`).join("")}</div>
      <h2>🧮 CVSS lab</h2><a class="mod" href="#/cvss"><div class="ic">🧮</div><div class="spacer"><div class="t">Score vulnerabilities like a real tester</div><div class="s">Interactive CVSS v3.1 calculator + scenario challenges</div></div><span>›</span></a>`;
  }
  function bossIntro(uid) {
    const isAll = uid === "all"; const u = UNIT[uid];
    if (!isAll && !u) return go("#/arena");
    const pool = isAll ? Q : Q.filter(q => MOD[q.module].unit === uid);
    const n = isAll ? 30 : 20, mins = isAll ? 25 : 15;
    $view.innerHTML = `<div class="card" style="text-align:center"><div style="font-size:54px">${isAll ? "🐉" : "👾"}</div><h1>${isAll ? "Final Boss" : u.name + " Boss"}</h1><p class="muted">${isAll ? "The entire syllabus." : esc(u.title)}</p>
      <p>${n} mixed questions · ${mins} minute timer · harder questions weighted in.<br><span class="muted small">Unanswered questions when time runs out count as wrong.</span></p>
      <button class="btn pri" id="fight">Start the fight ⚔</button></div>`;
    document.getElementById("fight").onclick = () => {
      // stratified: spread across modules, prefer medium/hard, include hands-on types
      const byMod = {}; shuffle(pool).forEach(q => (byMod[q.module] = byMod[q.module] || []).push(q));
      const pick = []; const mods = Object.keys(byMod);
      while (pick.length < n) { let added = false; for (const mid of mods) { const arr = byMod[mid]; if (!arr.length) continue; arr.sort((a, b) => (b.d + (b.type !== "mcq" ? 0.5 : 0) + Math.random()) - (a.d + (a.type !== "mcq" ? 0.5 : 0) + Math.random())); pick.push(arr.shift()); added = true; if (pick.length >= n) break; } if (!added) break; }
      startQuiz(shuffle(pick), { title: isAll ? "Final Boss" : u.name + " Boss", boss: uid, timeLimit: mins * 60 });
    };
  }
  function matchGame(mid) {
    const m = MOD[mid]; if (!m) return go("#/arena");
    const pairs = shuffle(m.cards).slice(0, 6);
    let tiles = shuffle(pairs.flatMap((p, i) => [{ k: i, t: p[0], s: "a" }, { k: i, t: p[1], s: "b" }]));
    let sel = null, left = pairs.length, start = 0, tick, penalty = 0;
    $view.innerHTML = `<div class="row"><div class="spacer"><b>${m.icon} Match rush</b><div class="muted small">${esc(m.title)}</div></div><span class="tag" id="mt" style="font-size:16px">0.0s</span></div>
      <p class="muted small">Tap a term and its definition. Wrong pair = +2s penalty. Best: ${S.best["match_" + mid] ? S.best["match_" + mid] + "s" : "-"}</p><div class="mg" id="mg"></div>`;
    const mg = document.getElementById("mg");
    mg.innerHTML = tiles.map((t, i) => `<div class="tile" data-i="${i}">${esc(t.t)}</div>`).join("");
    const clock = () => { document.getElementById("mt").textContent = ((Date.now() - start) / 1000 + penalty).toFixed(1) + "s"; };
    cleanup = () => clearInterval(tick);
    mg.querySelectorAll(".tile").forEach(el => el.onclick = () => {
      if (!start) { start = Date.now(); tick = setInterval(clock, 100); }
      const t = tiles[+el.dataset.i];
      if (sel === null) { sel = el; el.classList.add("sel"); return; }
      if (sel === el) { el.classList.remove("sel"); sel = null; return; }
      const a = tiles[+sel.dataset.i];
      if (a.k === t.k && a.s !== t.s) { sel.classList.add("done"); el.classList.add("done"); left--; setDayActivity(1); }
      else { penalty += 2; sel.classList.add("wrong"); el.classList.add("wrong"); const s2 = sel; setTimeout(() => { s2.classList.remove("wrong"); el.classList.remove("wrong"); }, 350); }
      sel.classList.remove("sel"); sel = null;
      if (!left) {
        clearInterval(tick); const tme = +((Date.now() - start) / 1000 + penalty).toFixed(1); const key = "match_" + mid; const pb = !S.best[key] || tme < S.best[key]; if (pb) { S.best[key] = tme; save(); }
        setTimeout(() => { mg.innerHTML = `<div class="card" style="grid-column:1/-1;text-align:center"><div class="result-big">${tme}s</div><p>${pb ? "🏅 New personal best!" : "Personal best: " + S.best[key] + "s"}</p><div class="row" style="justify-content:center"><button class="btn pri" id="ag">Play again</button><a class="btn" href="#/cards/${mid}">Study the deck</a></div></div>`; document.getElementById("ag").onclick = () => matchGame(mid); }, 300);
      }
    });
  }

  /* ---------------- CVSS LAB ---------------- */
  const CV = {
    AV: { name: "Attack Vector", help: "Where must the attacker be?", o: { N: ["Network", .85], A: ["Adjacent", .62], L: ["Local", .55], P: ["Physical", .2] } },
    AC: { name: "Attack Complexity", help: "Conditions outside the attacker's control?", o: { L: ["Low", .77], H: ["High", .44] } },
    PR: { name: "Privileges Required", help: "Access needed before attacking", o: { N: ["None", .85], L: ["Low", .62], H: ["High", .27] } },
    UI: { name: "User Interaction", help: "Must a victim do something?", o: { N: ["None", .85], R: ["Required", .62] } },
    S: { name: "Scope", help: "Does impact cross into another component?", o: { U: ["Unchanged"], C: ["Changed"] } },
    C: { name: "Confidentiality", help: "Data disclosure impact", o: { N: ["None", 0], L: ["Low", .22], H: ["High", .56] } },
    I: { name: "Integrity", help: "Data modification impact", o: { N: ["None", 0], L: ["Low", .22], H: ["High", .56] } },
    A: { name: "Availability", help: "Service disruption impact", o: { N: ["None", 0], L: ["Low", .22], H: ["High", .56] } }
  };
  function roundup(x) { const i = Math.round(x * 100000); return i % 10000 === 0 ? i / 100000 : (Math.floor(i / 10000) + 1) / 10; }
  function cvss(v) {
    const ch = v.S === "C";
    const pr = v.PR === "N" ? .85 : v.PR === "L" ? (ch ? .68 : .62) : (ch ? .5 : .27);
    const iss = 1 - (1 - CV.C.o[v.C][1]) * (1 - CV.I.o[v.I][1]) * (1 - CV.A.o[v.A][1]);
    const imp = ch ? 7.52 * (iss - 0.029) - 3.25 * Math.pow(iss - 0.02, 15) : 6.42 * iss;
    const ex = 8.22 * CV.AV.o[v.AV][1] * CV.AC.o[v.AC][1] * pr * CV.UI.o[v.UI][1];
    if (imp <= 0) return 0;
    return ch ? roundup(Math.min(1.08 * (imp + ex), 10)) : roundup(Math.min(imp + ex, 10));
  }
  const sev = s => s === 0 ? "None" : s < 4 ? "Low" : s < 7 ? "Medium" : s < 9 ? "High" : "Critical";
  const vstr = v => "CVSS:3.1/" + Object.keys(CV).map(k => k + ":" + v[k]).join("/");
  const SCEN = [
    { t: "Unauthenticated remote code execution in a public web server (like Log4Shell). No user action needed; the attacker fully controls the server.", v: "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:H" },
    { t: "Reflected XSS: the attacker sends a victim a crafted link. When clicked, script runs in the victim's browser on the site and can read/alter limited data.", v: "AV:N/AC:L/PR:N/UI:R/S:C/C:L/I:L/A:N" },
    { t: "SQL injection in a public search page lets anyone read the entire customer database (no modification).", v: "AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N" },
    { t: "A logged-in normal user can change the account ID in an API call (IDOR) to read any other user's private data.", v: "AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N" },
    { t: "A local low-privileged Linux user can exploit a misconfigured SUID binary to become root.", v: "AV:L/AC:L/PR:L/UI:N/S:U/C:H/I:H/A:H" },
    { t: "An attacker on the same Wi-Fi/LAN uses ARP poisoning to sniff cleartext login credentials from an internal HTTP app.", v: "AV:A/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N" },
    { t: "A crafted network packet from anyone on the internet crashes the service (denial of service), no data exposed.", v: "AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:H" },
    { t: "A malicious app installed on the same Android phone queries an exported content provider and reads all of the target app's saved notes.", v: "AV:L/AC:L/PR:N/UI:N/S:U/C:H/I:N/A:N" }
  ];
  function cvssLab() {
    const parse = s => Object.fromEntries(s.split("/").map(x => x.split(":")));
    let v = parse("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"), scen = null, revealed = false;
    function draw() {
      const s = cvss(v), sv = sev(s);
      let tgt = scen !== null ? parse(SCEN[scen].v) : null;
      $view.innerHTML = `<h1>CVSS v3.1 lab</h1><p class="muted">Pick each base metric and watch the score update. Then try the scenarios: can you score them like a professional?</p>
        <div class="card" style="position:sticky;top:64px;z-index:3"><div class="row"><div class="score sev-${sv}">${s.toFixed(1)}</div><div class="spacer"><b class="sev-${sv}">${sv}</b><div class="mono small muted" style="word-break:break-all">${vstr(v)}</div></div></div></div>
        ${scen !== null ? `<div class="card" style="margin-top:12px;border-color:var(--info)"><div class="muted small">Scenario ${scen + 1} of ${SCEN.length}</div><p style="margin:6px 0 10px">${esc(SCEN[scen].t)}</p>
          <div class="row wrap"><button class="btn pri" id="chk">Check my vector</button><button class="btn" id="nx">Next scenario</button></div><div id="sres"></div></div>` : `<div class="row" style="margin-top:12px"><button class="btn pri" id="st">🎯 Start scenario challenges</button></div>`}
        <div style="margin-top:14px">${Object.entries(CV).map(([k, m]) => `<div class="metric"><b>${m.name} (${k})</b> <span class="muted small">${m.help}</span><div class="seg">${Object.entries(m.o).map(([ok, ov]) => `<button class="chip ${v[k] === ok ? "on" : ""} ${revealed && tgt && tgt[k] === ok ? "tgt" : ""}" data-m="${k}" data-v="${ok}" ${revealed && tgt && tgt[k] === ok ? `style="box-shadow:0 0 0 2px var(--acc)"` : ""}>${ov[0]}</button>`).join("")}</div></div>`).join("")}</div>
        <div class="card"><h3>How the score works</h3><p class="small muted">Exploitability = 8.22 × AV × AC × PR × UI. Impact comes from C/I/A (and Scope). Base score = roundup(min(Impact + Exploitability, 10)), or ×1.08 if Scope changes. Ratings: 0.1–3.9 Low · 4.0–6.9 Medium · 7.0–8.9 High · 9.0–10 Critical.</p></div>`;
      $view.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { v[b.dataset.m] = b.dataset.v; draw(); });
      const st = document.getElementById("st"); if (st) st.onclick = () => { scen = 0; revealed = false; draw(); };
      const nx = document.getElementById("nx"); if (nx) nx.onclick = () => { scen = (scen + 1) % SCEN.length; revealed = false; v = parse("AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:N/A:N"); draw(); };
      const ck = document.getElementById("chk"); if (ck) ck.onclick = () => {
        revealed = true; const t = parse(SCEN[scen].v); const wrong = Object.keys(CV).filter(k => t[k] !== v[k]);
        const ts = cvss(t); setDayActivity(1); draw();
        document.getElementById("sres").innerHTML = `<div class="feedback ${wrong.length ? "bad" : "good"}"><h3>${wrong.length ? `${8 - wrong.length}/8 metrics right` : "✅ Perfect vector!"}</h3>
          <div class="mono small" style="word-break:break-all">${esc("CVSS:3.1/" + SCEN[scen].v)} = <b class="sev-${sev(ts)}">${ts.toFixed(1)} ${sev(ts)}</b></div>
          ${wrong.length ? `<div class="small" style="margin-top:6px">Check: ${wrong.map(k => CV[k].name + " → " + CV[k].o[t[k]][0]).join(", ")}. The correct choices are outlined in green.</div>` : ""}</div>`;
      };
    }
    draw();
  }

  /* ---------------- BANK ---------------- */
  function bank() {
    const f = { s: "", m: "", t: "", d: "", only: "" }; let shown = 40;
    $view.innerHTML = `<h1>Question bank</h1><p class="muted">All ${Q.length} questions with answers and explanations. Search, filter, save.</p>
      <input class="search" id="s" placeholder="Search: e.g. nmap, ARP, drozer, onPause…">
      <div class="row wrap" style="margin:10px 0">
        <select id="m"><option value="">All modules</option>${MODS.map(m => `<option value="${m.id}">${m.icon} ${esc(m.title)}</option>`).join("")}</select>
        <select id="t"><option value="">All types</option>${Object.keys(TYPE_LABEL).map(t => `<option value="${t}">${TYPE_LABEL[t]}</option>`).join("")}</select>
        <select id="d"><option value="">Any difficulty</option><option value="1">Easy</option><option value="2">Medium</option><option value="3">Hard</option></select>
        <select id="o"><option value="">Everything</option><option value="bm">★ Saved</option><option value="wrong">↺ My mistakes</option><option value="new">Not attempted</option></select>
      </div><div class="row"><span class="muted small" id="cnt"></span><span class="spacer"></span><button class="btn" id="prac">Practise these</button></div><div id="list" style="margin-top:10px"></div>`;
    const filt = () => {
      const s = f.s.toLowerCase();
      return Q.filter(q => (!f.m || q.module === f.m) && (!f.t || q.type === f.t) && (!f.d || String(q.d) === f.d)
        && (!f.only || (f.only === "bm" ? S.bookmarks.includes(q.id) : f.only === "wrong" ? S.mistakes.includes(q.id) : !S.q[q.id]))
        && (!s || (q.q + " " + q.exp + " " + q.topic + " " + (q.opts || []).join(" ") + " " + (q.answers || []).join(" ") + " " + (q.block || "")).toLowerCase().includes(s)));
    };
    const draw = () => {
      const list = filt(); document.getElementById("cnt").textContent = list.length + " questions";
      document.getElementById("list").innerHTML = list.slice(0, shown).map(q => { const r = S.q[q.id];
        return `<details class="qi"><summary><span class="tag d${q.d}">${TYPE_ICON[q.type]}</span> ${r ? (r.last ? "✅ " : "❌ ") : ""}${esc(q.q)}</summary><div class="ans">${q.block ? `<div class="block">${esc(q.block)}</div>` : ""}${q.lines ? `<div class="block">${esc(q.lines.map((l, i) => (i + 1) + "  " + l).join("\n"))}</div>` : ""}<div class="block">${esc(answerText(q))}</div><div>${esc(q.exp)}</div>
          <div class="row" style="margin-top:8px"><span class="muted small">${MOD[q.module].icon} ${esc(q.topic)} · ${q.id}</span><span class="spacer"></span><button class="chip" data-bm="${q.id}">${S.bookmarks.includes(q.id) ? "★ Saved" : "☆ Save"}</button></div></div></details>`; }).join("")
        + (list.length > shown ? `<button class="btn wide" id="more">Show more (${list.length - shown} left)</button>` : "") + (list.length ? "" : `<div class="empty">No matches.</div>`);
      document.querySelectorAll("[data-bm]").forEach(b => b.onclick = () => { const id = b.dataset.bm, k = S.bookmarks.indexOf(id); if (k < 0) S.bookmarks.push(id); else S.bookmarks.splice(k, 1); save(); b.textContent = k < 0 ? "★ Saved" : "☆ Save"; });
      const mo = document.getElementById("more"); if (mo) mo.onclick = () => { shown += 60; draw(); };
    };
    let deb; document.getElementById("s").oninput = e => { clearTimeout(deb); deb = setTimeout(() => { f.s = e.target.value; shown = 40; draw(); }, 150); };
    ["m", "t", "d"].forEach(k => document.getElementById(k).onchange = e => { f[k] = e.target.value; shown = 40; draw(); });
    document.getElementById("o").onchange = e => { f.only = e.target.value; shown = 40; draw(); };
    document.getElementById("prac").onclick = () => startQuiz(shuffle(filt()).slice(0, 20), { title: "Custom practice", mistakeMode: f.only === "wrong" });
    draw();
  }

  /* ---------------- PROGRESS ---------------- */
  function progress() {
    const att = Object.values(S.q); const seen = att.length, tot = att.reduce((a, r) => a + r.s, 0), cor = att.reduce((a, r) => a + r.c, 0);
    const mastered = att.filter(r => r.last).length; const learned = Object.values(S.cards).filter(c => c.reps > 0).length;
    // heatmap: last 18 weeks
    const days = []; const d = new Date(); d.setDate(d.getDate() - (18 * 7 - 1) - d.getDay());
    for (let i = 0; i < 18 * 7; i++) { const k = d.getFullYear() + "-" + String(d.getMonth() + 1).padStart(2, "0") + "-" + String(d.getDate()).padStart(2, "0"); const n = S.days[k] || 0; days.push(`<i class="${n >= 30 ? "l3" : n >= 12 ? "l2" : n > 0 ? "l1" : ""}" title="${k}: ${n}"></i>`); d.setDate(d.getDate() + 1); }
    const weak = Object.entries(S.topics).filter(([, t]) => t.s >= 3).map(([k, t]) => ({ k, p: pct(t.c, t.s), s: t.s })).sort((a, b) => a.p - b.p).slice(0, 5);
    $view.innerHTML = `<h1>Your progress</h1><p class="muted">Just you vs. yesterday's you. Nothing here is shared or ranked.</p>
      <div class="grid g3">
        <div class="card stat"><span class="muted small">Mastered</span><b>${mastered} / ${Q.length}</b><div class="bar"><i style="width:${pct(mastered, Q.length)}%"></i></div></div>
        <div class="card stat"><span class="muted small">Accuracy</span><b>${pct(cor, tot)}%</b><span class="muted small">${tot} answers</span></div>
        <div class="card stat"><span class="muted small">Flashcards learned</span><b>${learned}</b><span class="muted small">🔥 ${streak()} day streak</span></div></div>
      <h2>Activity</h2><div class="card"><div class="heat">${days.join("")}</div></div>
      <h2>Mastery by module</h2><div class="card">${MODS.map(m => { const st = modStats(m.id); return `<a href="#/module/${m.id}" style="display:block;text-decoration:none;color:inherit;margin-bottom:12px"><div class="row small"><span>${m.icon} ${esc(m.title)}</span><span class="spacer"></span><b>${st.p}%</b></div><div class="bar" style="margin-top:5px"><i style="width:${st.p}%;background:${UCOL[m.unit]}"></i></div></a>`; }).join("")}</div>
      ${weak.length ? `<h2>Weakest topics</h2><div class="card">${weak.map(w => { const [mid, tp] = w.k.split("|"); return `<div class="row" style="margin-bottom:10px"><span class="spacer">${MOD[mid].icon} ${esc(tp)} <span class="muted small">(${w.s} tries)</span></span><b class="${w.p < 50 ? "d3" : "d2"}">${w.p}%</b><button class="btn" data-wk="${esc(w.k)}">Drill</button></div>`; }).join("")}</div>` : ""}
      <h2>Settings</h2><div class="card">
        <div class="row" style="margin-bottom:12px"><span class="spacer">Light theme</span><button class="chip ${S.settings.light ? "on" : ""}" id="th">${S.settings.light ? "On" : "Off"}</button></div>
        <div class="row" style="margin-bottom:12px"><span class="spacer">Daily goal (answers + reviews)</span><select id="goal">${[10, 20, 30, 50].map(n => `<option ${S.settings.goal === n ? "selected" : ""}>${n}</option>`).join("")}</select></div>
        <div class="row wrap"><button class="btn" id="exp">⬇ Export progress</button><label class="btn">⬆ Import<input type="file" id="imp" accept=".json" hidden></label><button class="btn" id="rst" style="border-color:var(--bad)">Reset everything</button></div></div>`;
    document.querySelectorAll("[data-wk]").forEach(b => b.onclick = () => { const [mid, tp] = b.dataset.wk.split("|"); startQuiz(adaptivePick(Q.filter(q => q.module === mid && q.topic === tp), 10), { title: "Drill: " + tp, source: mid }); });
    document.getElementById("th").onclick = () => { S.settings.light = !S.settings.light; save(); route(); };
    document.getElementById("goal").onchange = e => { S.settings.goal = +e.target.value; save(); };
    document.getElementById("exp").onclick = () => { const b = new Blob([JSON.stringify(S)], { type: "application/json" }); const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = "penpath-progress-" + today() + ".json"; a.click(); };
    document.getElementById("imp").onchange = e => { const f = e.target.files[0]; if (!f) return; f.text().then(t => { try { S = Object.assign(blank(), JSON.parse(t)); save(); toast("Progress imported"); route(); } catch (x) { toast("That file isn't a PenPath export"); } }); };
    document.getElementById("rst").onclick = () => { if (confirm("Erase all progress, flashcard history and bookmarks?")) { S = blank(); save(); route(); } };
  }

  function about() {
    const types = {}; Q.forEach(q => types[q.type] = (types[q.type] || 0) + 1);
    $view.innerHTML = `<h1>About PenPath</h1><div class="card"><p><b>PenPath</b> is an offline learning app for <b>24CYS335 Vulnerability Assessment & Penetration Testing</b>. It is organised the way a real engagement runs, following the course's three units.</p>
      <ul class="tiny-list"><li><b>${Q.length}</b> questions across ${MODS.length} modules: ${Object.entries(types).map(([t, n]) => n + " " + TYPE_LABEL[t].toLowerCase()).join(", ")}.</li>
      <li><b>${CARDS.length}</b> flashcards with spaced repetition (SM-2), plus an automatic Mistakes deck.</li>
      <li>Smart practice puts unseen and previously-missed questions first.</li>
      <li>No accounts, no leaderboards, no internet needed. Progress stays on this device (export it from Progress).</li></ul>
      <p class="muted small">⚠ Practise offensive techniques only on systems you own or are explicitly authorised to test, such as DVWA, Metasploitable, DIVA and TryHackMe/HTB labs.</p>
      <p class="muted small">Keyboard: <span class="kbd">1</span>–<span class="kbd">9</span> select · <span class="kbd">Enter</span> check/next · <span class="kbd">Space</span> flip card · <span class="kbd">1</span>–<span class="kbd">4</span> grade card.</p></div>`;
  }

  refreshChrome();
  route();
})();

const STORE_KEY = "nda-progress-v1";

function loadProgress() {
  try {
    return JSON.parse(localStorage.getItem(STORE_KEY) || "{}");
  } catch {
    return {};
  }
}

function saveProgress(data) {
  localStorage.setItem(STORE_KEY, JSON.stringify(data));
}

function markVisit(chapterId) {
  if (!chapterId) return;
  const data = loadProgress();
  data.visits = data.visits || {};
  data.visits[chapterId] = Date.now();
  saveProgress(data);
}

function saveQuizScore(chapterId, kind, score, total) {
  const data = loadProgress();
  data.quizzes = data.quizzes || {};
  data.quizzes[`${chapterId}:${kind}`] = { score, total, at: Date.now() };
  saveProgress(data);
}

function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  localStorage.setItem("nda-theme", theme);
  const btn = document.getElementById("theme-toggle");
  if (btn) btn.setAttribute("aria-label", theme === "dark" ? "Switch to light mode" : "Switch to dark mode");
}

function initTheme() {
  const saved = localStorage.getItem("nda-theme");
  const theme = saved || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  applyTheme(theme);
}

function initNav() {
  const btn = document.getElementById("menu-toggle");
  const nav = document.getElementById("site-nav");
  if (!btn || !nav) return;
  btn.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    btn.setAttribute("aria-expanded", String(open));
  });
}

function initTabs() {
  const tabs = [...document.querySelectorAll("[data-tab]")];
  if (!tabs.length) return;
  const panels = [...document.querySelectorAll("[data-panel]")];
  function show(id) {
    tabs.forEach((tab) => tab.setAttribute("aria-selected", String(tab.dataset.tab === id)));
    panels.forEach((panel) => panel.classList.toggle("active", panel.dataset.panel === id));
    history.replaceState(null, "", `#${id}`);
  }
  tabs.forEach((tab) => tab.addEventListener("click", () => show(tab.dataset.tab)));
  const hash = location.hash.replace("#", "");
  show(tabs.some((t) => t.dataset.tab === hash) ? hash : tabs[0].dataset.tab);
}

function renderQuiz(root, questions, chapterId, kind) {
  if (!root || !questions) return;
  let index = 0;
  let score = 0;
  let locked = false;

  function draw() {
    if (index >= questions.length) {
      saveQuizScore(chapterId, kind, score, questions.length);
      root.innerHTML = `<div class="card"><h3>Score: ${score} / ${questions.length}</h3>
        <p>Your result is saved on this device.</p>
        <button class="btn" type="button" id="retry-quiz">Try again</button></div>`;
      root.querySelector("#retry-quiz").onclick = () => {
        index = 0; score = 0; locked = false; draw();
      };
      return;
    }
    const q = questions[index];
    root.innerHTML = `<div class="card">
      <p class="kicker">Question ${index + 1} of ${questions.length}</p>
      <h3>${q.q}</h3>
      <div id="opts"></div>
      <div class="explain" id="explain" hidden></div>
      <button class="btn btn-primary" type="button" id="next-q" hidden>Next</button>
    </div>`;
    const opts = root.querySelector("#opts");
    q.options.forEach((opt, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "quiz-option";
      b.textContent = opt;
      b.onclick = () => {
        if (locked) return;
        locked = true;
        const ok = i === q.answer;
        if (ok) score += 1;
        [...opts.children].forEach((el, j) => {
          if (j === q.answer) el.classList.add("correct");
          if (j === i && !ok) el.classList.add("wrong");
        });
        const ex = root.querySelector("#explain");
        ex.hidden = false;
        ex.innerHTML = `<strong>${ok ? "Correct." : "Not quite."}</strong> ${q.explanation}`;
        root.querySelector("#next-q").hidden = false;
      };
      opts.appendChild(b);
    });
    root.querySelector("#next-q").onclick = () => {
      index += 1;
      locked = false;
      draw();
    };
  }
  draw();
}

function initSearch() {
  const input = document.getElementById("chapter-search");
  const results = document.getElementById("search-results");
  if (!input || !results || !window.NDA_INDEX) return;
  const params = new URLSearchParams(location.search);
  if (params.get("q")) input.value = params.get("q");

  function run() {
    const q = input.value.trim().toLowerCase();
    const hits = window.NDA_INDEX.filter((item) => {
      const hay = `${item.title} ${item.id} ${item.subject} class ${item.class} ${item.book} ${(item.concepts || []).join(" ")}`.toLowerCase();
      return !q || hay.includes(q);
    });
    results.innerHTML = hits.map((item) => `
      <a class="chapter-item" href="${item.href}">
        <span><strong>${item.title}</strong><br><span class="muted">Class ${item.class} · ${item.subject} · ${item.book}${item.chapter ? " · Ch " + item.chapter : ""}</span></span>
        <span class="badge ${item.ready ? "badge-ready" : "badge-soon"}">${item.ready ? "Ready" : "Coming soon"}</span>
      </a>`).join("") || `<p>No chapters match that search.</p>`;
  }
  input.addEventListener("input", run);
  run();
}

function initDashboard() {
  const root = document.getElementById("dashboard-root");
  if (!root || !window.NDA_INDEX) return;
  const data = loadProgress();
  const visits = data.visits || {};
  const quizzes = data.quizzes || {};
  const ready = window.NDA_INDEX.filter((c) => c.ready);
  const visitedReady = ready.filter((c) => visits[c.id]).length;
  const quizEntries = Object.entries(quizzes);
  root.innerHTML = `
    <div class="grid grid-3">
      <div class="card"><p class="kicker">Pilot chapters opened</p><h2>${visitedReady} / ${ready.length}</h2>
        <div class="progress-bar"><span style="width:${ready.length ? (visitedReady / ready.length) * 100 : 0}%"></span></div></div>
      <div class="card"><p class="kicker">Chapters in catalogue</p><h2>${window.NDA_INDEX.length}</h2><p class="muted">Progress stays on this device. There is no login.</p></div>
      <div class="card"><p class="kicker">Quizzes saved</p><h2>${quizEntries.length}</h2></div>
    </div>
    <h2>Quiz history</h2>
    ${quizEntries.length ? `<ul>${quizEntries.map(([k, v]) => `<li>${k}: ${v.score}/${v.total}</li>`).join("")}</ul>` : "<p>No quiz attempts yet.</p>"}
    <h2>Recently opened</h2>
    <ul>${Object.keys(visits).length ? Object.entries(visits).sort((a,b)=>b[1]-a[1]).slice(0,8).map(([id]) => {
      const item = window.NDA_INDEX.find((c) => c.id === id);
      return item ? `<li><a href="${item.href}">${item.title}</a></li>` : "";
    }).join("") : "<li>Open a chapter to start tracking.</li>"}</ul>
    <button class="btn" type="button" id="clear-progress">Clear progress on this device</button>
  `;
  root.querySelector("#clear-progress").onclick = () => {
    localStorage.removeItem(STORE_KEY);
    initDashboard();
  };
}

document.addEventListener("DOMContentLoaded", () => {
  initTheme();
  initNav();
  initTabs();
  initSearch();
  initDashboard();
  const themeBtn = document.getElementById("theme-toggle");
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      applyTheme(next);
    });
  }
  const chapterId = document.body.dataset.chapter;
  if (chapterId) markVisit(chapterId);
  if (window.NDA_QUIZ) renderQuiz(document.getElementById("quiz-root"), window.NDA_QUIZ, chapterId, "mcq");
  if (window.NDA_TEST) renderQuiz(document.getElementById("test-root"), window.NDA_TEST, chapterId, "test");
});

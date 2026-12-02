const catalogUrl = new URL("./catalog.json", location.href);

const state = {
  catalog: null,
  sources: null,
  deckId: null,
  deck: null,
  index: 0,
};

function $(id) {
  return document.getElementById(id);
}

function showStatus(message) {
  const stage = $("stage");
  stage.innerHTML = `<p class="boot status">${message}</p>`;
}

async function readJson(url) {
  const response = await fetch(url, { cache: "no-cache" });
  if (!response.ok) throw new Error(`${response.status} ${url.pathname || url}`);
  return response.json();
}

function renderMath(root) {
  if (!window.renderMathInElement) return;
  window.renderMathInElement(root, {
    delimiters: [
      { left: "\\[", right: "\\]", display: true },
      { left: "\\(", right: "\\)", display: false },
    ],
    throwOnError: false,
  });
}

function fillDeckPicker() {
  const select = $("deck-picker");
  select.replaceChildren();
  for (const module of state.catalog.modules) {
    const group = document.createElement("optgroup");
    group.label = module.title;
    for (const deck of module.decks) {
      const option = document.createElement("option");
      option.value = deck.id;
      option.textContent = deck.title;
      if (deck.id === state.deckId) option.selected = true;
      group.appendChild(option);
    }
    select.appendChild(group);
  }
}

function buildToc() {
  const list = $("toc-list");
  list.replaceChildren();
  for (const module of state.catalog.modules) {
    const head = document.createElement("li");
    head.className = "module";
    head.textContent = module.title;
    list.appendChild(head);
    for (const deck of module.decks) {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = `?deck=${encodeURIComponent(deck.id)}`;
      a.textContent = deck.title;
      if (deck.id === state.deckId) a.setAttribute("aria-current", "true");
      a.addEventListener("click", (event) => {
        event.preventDefault();
        loadDeck(deck.id, 0);
        $("toc").hidden = true;
      });
      li.appendChild(a);
      list.appendChild(li);
    }
  }
}

function chip(href, label, kind) {
  const a = document.createElement("a");
  a.className = `chip ${kind || ""}`;
  a.href = href;
  a.target = "_blank";
  a.rel = "noopener noreferrer";
  a.textContent = label;
  return a;
}

function renderSourcesForSlide(slide) {
  const body = $("sources-body");
  body.replaceChildren();

  const addSection = (title, items) => {
    if (!items || !items.length) return;
    const h = document.createElement("h3");
    h.textContent = title;
    body.appendChild(h);
    const ul = document.createElement("ul");
    for (const item of items) {
      const li = document.createElement("li");
      const a = document.createElement("a");
      a.href = item.href;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.textContent = item.label;
      li.appendChild(a);
      if (item.note) {
        const note = document.createElement("div");
        note.style.color = "var(--muted)";
        note.style.fontSize = "12px";
        note.textContent = item.note;
        li.appendChild(note);
      }
      ul.appendChild(li);
    }
    body.appendChild(ul);
  };

  addSection("On this slide", slide.sources);
  addSection("Videos", slide.videos);

  if (state.sources) {
    addSection("Course lectures (local)", state.sources.lectures);
    addSection("Papers & references", state.sources.papers);
    addSection("Books & long-form", state.sources.books);
    addSection("Video playlists", state.sources.videos);
  }

  if (!body.children.length) {
    body.innerHTML = "<p>No linked sources on this slide. Open Sources after navigating to a concept slide.</p>";
  }
}

function renderSlide() {
  const slide = state.deck.slides[state.index];
  const stage = $("stage");
  const article = document.createElement("article");
  article.className = "slide";
  article.innerHTML = `
    <p class="slide-kicker">${state.deck.title} · ${state.index + 1}/${state.deck.slides.length}</p>
    <h1>${slide.title}</h1>
    <div class="slide-body">${slide.html}</div>
  `;

  const links = [].concat(slide.sources || [], slide.videos || []);
  if (links.length) {
    const row = document.createElement("div");
    row.className = "chip-row";
    for (const item of slide.sources || []) row.appendChild(chip(item.href, item.label, item.kind || "paper"));
    for (const item of slide.videos || []) row.appendChild(chip(item.href, item.label, "video"));
    article.appendChild(row);
  }

  // Slide-level quiz field → data-quiz host for CoursePlayground
  if (slide.quiz && slide.quiz.length) {
    const body = article.querySelector(".slide-body");
    if (body && !body.querySelector("[data-quiz]")) {
      const host = document.createElement("div");
      host.setAttribute("data-quiz", JSON.stringify(slide.quiz));
      body.appendChild(host);
    }
  }

  stage.replaceChildren(article);
  renderMath(article);
  renderSourcesForSlide(slide);
  if (window.CoursePlayground) {
    window.CoursePlayground.enhance(article);
    window.CoursePlayground.enhanceQuizzes(article);
  }

  $("deck-title").textContent = state.deck.title;
  $("slide-pos").textContent = `${state.index + 1} / ${state.deck.slides.length}`;
  $("progress-fill").style.width = `${((state.index + 1) / state.deck.slides.length) * 100}%`;
  $("btn-prev").disabled = state.index <= 0 && !prevDeckId();
  $("btn-next").disabled = state.index >= state.deck.slides.length - 1 && !nextDeckId();

  const url = new URL(location.href);
  url.searchParams.set("deck", state.deckId);
  url.searchParams.set("slide", String(state.index + 1));
  history.replaceState(null, "", url);
  document.title = `${slide.title} — ${state.deck.title}`;
}

function allDecks() {
  return state.catalog.modules.flatMap((module) => module.decks);
}

function prevDeckId() {
  const decks = allDecks();
  const i = decks.findIndex((d) => d.id === state.deckId);
  return i > 0 ? decks[i - 1].id : null;
}

function nextDeckId() {
  const decks = allDecks();
  const i = decks.findIndex((d) => d.id === state.deckId);
  return i >= 0 && i < decks.length - 1 ? decks[i + 1].id : null;
}

async function loadDeck(deckId, slideIndex) {
  const meta = allDecks().find((d) => d.id === deckId) || allDecks()[0];
  state.deckId = meta.id;
  const deckUrl = new URL(meta.file, catalogUrl);
  state.deck = await readJson(deckUrl);
  state.index = Math.max(0, Math.min(slideIndex, state.deck.slides.length - 1));
  fillDeckPicker();
  buildToc();
  renderSlide();
}

function go(delta) {
  const next = state.index + delta;
  if (next >= 0 && next < state.deck.slides.length) {
    state.index = next;
    renderSlide();
    $("stage").scrollTop = 0;
    return;
  }
  if (delta > 0 && nextDeckId()) loadDeck(nextDeckId(), 0);
  if (delta < 0 && prevDeckId()) {
    loadDeck(prevDeckId(), 0).then(() => {
      state.index = state.deck.slides.length - 1;
      renderSlide();
    });
  }
}

function toggle(el) {
  el.hidden = !el.hidden;
}

function wireUi() {
  $("btn-prev").addEventListener("click", () => go(-1));
  $("btn-next").addEventListener("click", () => go(1));
  $("deck-picker").addEventListener("change", (event) => loadDeck(event.target.value, 0));
  $("btn-toc").addEventListener("click", () => toggle($("toc")));
  $("toc-close").addEventListener("click", () => { $("toc").hidden = true; });
  $("btn-sources").addEventListener("click", () => toggle($("sources-panel")));
  $("sources-close").addEventListener("click", () => { $("sources-panel").hidden = true; });
  $("btn-fs").addEventListener("click", async () => {
    if (!document.fullscreenElement) {
      await document.documentElement.requestFullscreen();
      document.body.classList.add("fs-mode");
    } else {
      await document.exitFullscreen();
      document.body.classList.remove("fs-mode");
    }
  });
  document.addEventListener("fullscreenchange", () => {
    if (!document.fullscreenElement) document.body.classList.remove("fs-mode");
  });
  window.addEventListener("keydown", (event) => {
    if (event.target.matches("input, textarea, select")) return;
    if (event.key === "ArrowRight" || event.key === "PageDown" || event.key === " ") {
      event.preventDefault();
      go(1);
    } else if (event.key === "ArrowLeft" || event.key === "PageUp") {
      event.preventDefault();
      go(-1);
    } else if (event.key === "t" || event.key === "T") {
      toggle($("toc"));
    } else if (event.key === "s" || event.key === "S") {
      toggle($("sources-panel"));
    } else if (event.key === "f" || event.key === "F") {
      $("btn-fs").click();
    } else if (event.key === "Escape") {
      $("toc").hidden = true;
      $("sources-panel").hidden = true;
    }
  });
}

async function main() {
  wireUi();
  try {
    state.catalog = await readJson(catalogUrl);
    try {
      state.sources = await readJson(new URL("./sources/index.json", location.href));
    } catch (_) {
      state.sources = null;
    }
    const params = new URLSearchParams(location.search);
    const deckId = params.get("deck") || state.catalog.modules[0].decks[0].id;
    const slide = Math.max(1, parseInt(params.get("slide") || "1", 10)) - 1;
    await loadDeck(deckId, slide);
  } catch (error) {
    showStatus(
      `Could not load the slide session (${error.message}). Serve the course root over HTTP, e.g. python3 slides/interactive/serve.py`
    );
  }
}

main();

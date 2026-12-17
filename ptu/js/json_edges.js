// === Edges Viewer — Category-based navigation with dynamic options =====
// Displays categories as clickable buttons. Column and container adjustable.

import { applyInitialSearchParam } from "/ptu/js/helpers.min.js";
import { matchesSearch, searchRank } from "/ptu/js/search_utils.min.js";

let edgesData = {};
let activeCategory = null;
let selectedSources = new Set();
let edgeColSize = 4;
let edgeContainer = null;
let _edgeSearchTimeout = null;

function saveEdgeState(push = false) {
  const url = new URL(location.href);
  if (activeCategory) url.searchParams.set("category", activeCategory);
  else url.searchParams.set("category", "*");
  url.searchParams.delete("source");
  url.searchParams.set("sources", "1");
  [...selectedSources].sort().forEach(source => url.searchParams.append("source", source));
  history[push ? "pushState" : "replaceState"](history.state, "", url);
}

export function loadEdges(path, defaultCat, container = document.getElementById("cards-container"), col = 3) {
  fetch(path)
    .then(r => r.json())
    .then(json => {
      edgesData = json;
      edgeContainer = container;
      edgeColSize = Math.floor(12 / col);
      buildCategoryMenu();
      const state = new URL(location.href).searchParams;
      if (state.has("sources")) {
        const sources = new Set(state.getAll("source"));
        document.querySelectorAll('#sidebar input[type="checkbox"]').forEach(cb => { cb.checked = sources.has(cb.labels[0].innerText); });
        selectedSources = sources;
      }
      const initialSearch = applyInitialSearchParam(document.getElementById("filter-search"));
      setupGlobalEdgeSearch();
      const restoredCategory = state.get("category") || "*";
      const defaultBtn = [...document.querySelectorAll("#sidebar .list-group-item")].find(btn => btn.textContent === restoredCategory);
      if (restoredCategory === "*") {
        document.querySelector("#sidebar .sidebar-cats .list-group-item")?.classList.add("active");
        renderGlobalEdgeSearchResults(globalEdgeSearch("") || {});
      } else if (defaultBtn) {
        defaultBtn.classList.add("active");
        activeCategory = restoredCategory;
        renderCategory(activeCategory);
      }
      if (initialSearch !== null) {
        document.getElementById("filter-search")?.dispatchEvent(new Event("input"));
      }
      window.addEventListener("popstate", () => {
        const params = new URL(location.href).searchParams;
        const sources = params.has("sources") ? new Set(params.getAll("source")) : null;
        document.querySelectorAll('#sidebar input[type="checkbox"]').forEach(cb => {
          cb.checked = !sources || sources.has(cb.labels[0].innerText);
        });
        selectedSources = new Set([...document.querySelectorAll('#sidebar input[type="checkbox"]:checked')].map(cb => cb.labels[0].innerText));
        activeCategory = !params.has("category") || params.get("category") === "*" ? null : params.get("category");
        document.querySelectorAll("#sidebar .sidebar-cats .list-group-item").forEach(button => {
          button.classList.toggle("active", activeCategory ? button.textContent === activeCategory : button.textContent === "All categories");
        });
        const input = document.getElementById("filter-search");
        if (input?.value.trim()) input.dispatchEvent(new Event("input"));
        else if (activeCategory) renderCategory(activeCategory);
        else renderGlobalEdgeSearchResults(globalEdgeSearch("") || {});
      });
    })
    .catch(err => console.error("JSON load error:", err));
}

// --------- Global edge search setup ------------------------------------------
function setupGlobalEdgeSearch() {
  const searchEl = document.getElementById("filter-search");
  if (!searchEl) return;

  searchEl.addEventListener("input", e => {
    clearTimeout(_edgeSearchTimeout);
    const q = e.target.value.toLowerCase();

    _edgeSearchTimeout = setTimeout(() => {
      if (!q.trim()) {
        // Empty search: redisplay active category
        if (activeCategory) renderCategory(activeCategory);
        else renderGlobalEdgeSearchResults(globalEdgeSearch("") || {});
      } else {
        // Global search
        const results = globalEdgeSearch(q);
        document.getElementById("search-result-count")?.replaceChildren(`${Object.values(results || {}).reduce((sum, items) => sum + items.length, 0)} results`);
        if (results && Object.keys(results).length > 0) {
          renderGlobalEdgeSearchResults(results);
        } else {
          // No results found
          const pane = edgeContainer;
          pane.innerHTML = `<div class="alert alert-info">No edges match "<strong>${escapeHTML(q)}</strong>"</div>`;
        }
      }
    }, 200); // 200ms debounce
  });
}

// --------- Global edge search -----------------------------------
function globalEdgeSearch(query) {
  
  const q = query.toLowerCase();
  const results = {}; // { category: [edges] }
  
  Object.entries(edgesData).forEach(([edgeName, edge]) => {
    // Check if source is selected
    if (!selectedSources.has(edge.Source || "Unknown")) return;
    
    if (matchesSearch(q, [edgeName, edge]) && (!activeCategory || (edge.Category || "Misc") === activeCategory)) {
      const cat = edge.Category || "Misc";
      if (!results[cat]) results[cat] = [];
      results[cat].push({ name: edgeName, ...edge });
    }
  });
  
  Object.values(results).forEach(edges => edges.sort((a, b) => searchRank(q, a.name, a) - searchRank(q, b.name, b)));
  return Object.keys(results).length > 0 ? results : null;
}

// --------- Render global search results --------------------------------
function renderGlobalEdgeSearchResults(results) {
  const pane = edgeContainer;
  pane.innerHTML = "";
  
  // Title
  pane.insertAdjacentHTML("afterbegin", 
    `<h2 class="mb-1" style="font-size:1.5rem;">Search Results</h2>`
  );
  
  const row = document.createElement("div");
  row.className = "row g-3 mt-2";
  pane.appendChild(row);
  
  // Iterate through results and display edges
  Object.entries(results).forEach(([cat, edges]) => {
    edges.forEach(edge => {
      // Wrapper column for context badge + card
      const wrapper = document.createElement("div");
      wrapper.className = `col-12 col-md-${edgeColSize} d-flex flex-column`;
      
      // Source context badge
      const contextBadge = document.createElement("div");
      contextBadge.className = "mb-2";
      contextBadge.innerHTML = `
        <small class="text-muted">
          From <strong>${escapeHTML(cat)}</strong>
          ${edge.Source ? ` • ${escapeHTML(edge.Source)}` : ""}
          ${searchRank(document.getElementById("filter-search")?.value || "", edge.name, edge) === 3 ? " • Match in details" : ""}
        </small>
      `;
      wrapper.appendChild(contextBadge);
      
      // Create the card
      const card = document.createElement("div");
      card.className = "card flex-grow-1 bg-body border shadow-sm overflow-hidden rounded-3";
      const body = document.createElement("div");
      body.className = "card-body bg-body-secondary";
      
      // Title with badges
      body.insertAdjacentHTML("beforeend", `
        <h5 class="card-title">
          ${escapeHTML(edge.name)}
          <span class="badge bg-secondary">${escapeHTML(cat)}</span>
          <span class="badge bg-info">${escapeHTML(edge.Source || "Unknown")}</span>
        </h5>
      `);
      
      // All other fields
      Object.entries(edge).forEach(([k, v]) => {
        if (["name", "Category", "Source"].includes(k)) return;
        body.insertAdjacentHTML("beforeend", `<p><strong>${k}:</strong> ${escapeHTML(v.toString()).replaceAll("\n", "<br>")}</p>`);
      });
      
      card.appendChild(body);
      wrapper.appendChild(card);
      row.appendChild(wrapper);
    });
  });
  document.getElementById("search-result-count")?.replaceChildren(`${Object.values(results).reduce((sum, edges) => sum + edges.length, 0)} results`);
}

// Small HTML escape utility
function escapeHTML(str) {
  return String(str)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function buildCategoryMenu() {
  const sb = document.getElementById("sidebar");
  sb.innerHTML = "";

  const categories = new Set();
  const sources = new Set();

  Object.values(edgesData).forEach(e => {
    categories.add(e.Category || "Misc");
    sources.add(e.Source || "Unknown");
  });

  const sourceWrap = document.createElement("div");
  sourceWrap.className = "mb-3";
  sourceWrap.innerHTML = `<label class="form-label">Filter by Source:</label>`;
  [...sources].sort().forEach(src => {
    const id = `filter-src-${src}`;
    sourceWrap.insertAdjacentHTML("beforeend", `
      <div class="form-check">
        <input class="form-check-input" type="checkbox" id="${id}" checked>
        <label class="form-check-label" for="${id}">${escapeHTML(src)}</label>
      </div>`);
    selectedSources.add(src);
  });
  sb.appendChild(sourceWrap);
  sourceWrap.querySelectorAll("input").forEach(cb =>
    cb.addEventListener("change", () => {
      selectedSources.clear();
      sourceWrap.querySelectorAll("input:checked").forEach(cb => selectedSources.add(cb.labels[0].innerText));
      saveEdgeState();
      const searchEl = document.getElementById("filter-search");
      if (searchEl?.value.trim()) searchEl.dispatchEvent(new Event("input"));
      else if (activeCategory) renderCategory(activeCategory);
      else renderGlobalEdgeSearchResults(globalEdgeSearch("") || {});
    })
  );

  sb.insertAdjacentHTML("beforeend", `<label class="form-label">Categories:</label>`);
  const catWrap = document.createElement("div");
  catWrap.className = "sidebar-cats";
  sb.appendChild(catWrap);

  const all = document.createElement("button");
  all.type = "button";
  all.className = "list-group-item list-group-item-action";
  all.textContent = "All categories";
  all.addEventListener("click", () => {
    activeCategory = null;
    saveEdgeState(true);
    catWrap.querySelectorAll(".list-group-item").forEach(button => button.classList.remove("active"));
    all.classList.add("active");
    document.getElementById("filter-search")?.dispatchEvent(new Event("input"));
  });
  catWrap.appendChild(all);
  document.addEventListener("ptu-clear-search-filters", () => {
    sourceWrap.querySelectorAll("input").forEach(cb => { cb.checked = true; });
    selectedSources = new Set([...sourceWrap.querySelectorAll("input")].map(cb => cb.labels[0].innerText));
    all.click();
  });

  [...categories].sort((a, b) => {
    const order = ["Skill", "Crafting", "Pokémon Training", "Combat", "Other"];
    const ai = order.indexOf(a), bi = order.indexOf(b);
    if (ai !== -1 && bi !== -1) return ai - bi;
    if (ai !== -1) return -1;
    if (bi !== -1) return 1;
    return a.localeCompare(b);
  }).forEach(cat => {
    const btn = document.createElement("button");
    btn.className = "list-group-item list-group-item-action";
    btn.textContent = cat;
    btn.addEventListener("click", () => {
      activeCategory = cat;
      saveEdgeState(true);
      document.querySelectorAll("#sidebar .sidebar-cats .list-group-item").forEach(e => e.classList.remove("active"));
      btn.classList.add("active");
      const searchEl = document.getElementById("filter-search");
      if (searchEl?.value.trim()) searchEl.dispatchEvent(new Event("input"));
      else renderCategory(cat);
    });
    catWrap.appendChild(btn);
  });
}

function renderCategory(cat) {
  const pane = edgeContainer;
  pane.innerHTML = "";

  const row = document.createElement("div");
  row.className = "row g-3";
  pane.appendChild(row);

  const queryInput = document.getElementById("filter-search");
  const update = () => {
    row.innerHTML = "";
    const q = queryInput.value.toLowerCase();
    Object.entries(edgesData).forEach(([name, e]) => {
      const edgeCategory = e.Category || "Misc";
      if (edgeCategory !== cat) return;
      if (!selectedSources.has(e.Source || "Unknown")) return;
      if (
        q &&
        !matchesSearch(q, [name, e])
      ) return;

      const col = document.createElement("div");
      col.className = `col-12 col-md-${edgeColSize}`;
      const card = document.createElement("div");
      card.className = "card h-100 bg-body border shadow-sm overflow-hidden rounded-3";
      const body = document.createElement("div");
      body.className = "card-body bg-body-secondary";
      body.insertAdjacentHTML("beforeend", `<h5 class="card-title">${escapeHTML(name)} <span class="badge bg-secondary">${escapeHTML(edgeCategory)}</span> <span class="badge bg-info">${escapeHTML(e.Source || "Unknown")}</span></h5>`);
      Object.entries(e).forEach(([k, v]) => {
        if (["Category", "Source"].includes(k)) return;
        body.insertAdjacentHTML("beforeend", `<p><strong>${k}:</strong> ${escapeHTML(v.toString()).replaceAll("\n", "<br>")}</p>`);
      });
      card.appendChild(body);
      col.appendChild(card);
      row.appendChild(col);
    });
    document.getElementById("search-result-count")?.replaceChildren(`${row.children.length} results`);
    if (!row.children.length) row.innerHTML = '<div class="text-muted">No edges match these filters.</div>';
  };

  update();

  window.scrollTo({ top: 0, behavior: "smooth" });
}

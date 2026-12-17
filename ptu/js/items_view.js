import { escapeHTML, renderSimpleTable } from "/ptu/js/helpers.min.js";
import { addItemImage } from "/ptu/js/item_images.min.js";
import { matchesSearch, searchRank } from "/ptu/js/search_utils.min.js";

const normalize = value => String(value ?? "").normalize("NFD")
  .replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();

function appendFields(container, item) {
  for (const [key, value] of Object.entries(item)) {
    if (["Name", "Price", "Source", "source"].includes(key) || value == null || value === "") continue;
    if (Array.isArray(value) && value.length && typeof value[0] === "object") {
      const columns = [...new Set(value.flatMap(row => Object.keys(row)))];
      const table = renderSimpleTable({ type: "table", headerRows: 1, rows: [
        columns.map(text => ({ text })),
        ...value.map(row => columns.map(column => ({ text: row[column] ?? "—" })))
      ] });
      const label = document.createElement("p");
      label.innerHTML = `<strong>${escapeHTML(key)}:</strong>`;
      container.appendChild(label);
      if (table) container.appendChild(table);
      continue;
    }
    const p = document.createElement("p");
    p.innerHTML = `<strong>${escapeHTML(key)}:</strong> ${escapeHTML(typeof value === "object" ? JSON.stringify(value) : String(value)).replace(/\n/g, "<br>")}`;
    container.appendChild(p);
  }
}

function renderCompactItem(item, category, subcategory, detailed, categoryData, rank) {
  const fields = Object.entries(item).some(([key, value]) =>
    !["Name", "Price", "Source", "source"].includes(key) && value != null && value !== "");
  const card = document.createElement(fields ? "details" : "div");
  card.className = "item-compact bg-body-secondary border rounded";
  if (fields && detailed) card.open = true;
  const heading = document.createElement(fields ? "summary" : "div");
  heading.className = "item-compact__heading";
  const title = document.createElement("span");
  title.className = "item-compact__name";
  title.textContent = item.Name || "???";
  heading.appendChild(title);
  const context = document.createElement("small");
  context.className = "item-compact__context text-muted";
  const source = item.Source || item.source || categoryData?.Source || categoryData?.source || "Core";
  context.textContent = `${category} › ${subcategory} · ${source}${rank === 3 ? " · Match in details" : ""}`;
  heading.appendChild(context);
  if (item.Price != null && item.Price !== "") {
    const price = document.createElement("span");
    price.className = "item-compact__price";
    price.textContent = typeof item.Price === "string" ? item.Price : `₽${item.Price}`;
    heading.appendChild(price);
  }
  if (fields) {
    const indicator = document.createElement("span");
    indicator.className = "item-compact__indicator";
    indicator.setAttribute("aria-hidden", "true");
    indicator.textContent = "›";
    heading.appendChild(indicator);
  }
  card.appendChild(heading);
  if (fields) {
    const content = document.createElement("div");
    content.className = "item-compact__content";
    appendFields(content, item);
    card.appendChild(content);
  }
  addItemImage(title, item.Name);
  return card;
}

export function initItemsView(data, container, renderTable, normalizeMeta) {
  const sidebar = document.getElementById("sidebar");
  const search = document.getElementById("items-search");
  const toolbar = document.getElementById("items-toolbar");
  const initialParams = new URLSearchParams(window.location.search);
  let category = Object.hasOwn(data, initialParams.get("category")) ? initialParams.get("category") : null;
  let detailed = false;
  let timer;

  const style = document.createElement("style");
  style.textContent = `
    .items-section { margin-bottom: 1.5rem; }
    .items-section h2 { font-size: 1.05rem; margin-bottom: .6rem; }
    .items-list { display: grid; gap: .4rem; }
    .item-compact__heading { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr) minmax(0, 7rem) 1rem; align-items: center; gap: .65rem; min-height: 3.2rem; padding: .45rem .7rem; }
    summary.item-compact__heading { cursor: pointer; list-style: none; }
    summary.item-compact__heading::-webkit-details-marker { display: none; }
    .item-compact__name { grid-column: 1; min-width: 0; font-weight: 600; overflow-wrap: anywhere; }
    .item-compact__context { grid-column: 2; min-width: 0; overflow-wrap: anywhere; }
    .item-compact__price { grid-column: 3; min-width: 0; overflow-wrap: anywhere; white-space: pre-wrap; text-align: right; font-weight: 600; }
    .item-compact__indicator { grid-column: 4; font-size: 1.4rem; line-height: 1; transition: transform .15s; }
    details[open] > .item-compact__heading .item-compact__indicator { transform: rotate(90deg); }
    .item-compact__content { border-top: 1px solid rgba(127,127,127,.24); padding: .75rem; overflow-wrap: anywhere; }
    .item-compact__content p:last-child { margin-bottom: 0; }
    @media (max-width: 575.98px) { .item-compact__heading { grid-template-columns: minmax(0, 1fr) minmax(0, 6rem) 1rem; } .item-compact__name { grid-column: 1; grid-row: 1; } .item-compact__price { grid-column: 2; grid-row: 1; } .item-compact__indicator { grid-column: 3; grid-row: 1; } .item-compact__context { grid-column: 1 / -1; grid-row: 2; } }
  `;
  document.head.appendChild(style);
  search.setAttribute("aria-label", "Search items");
  const searchRow = search.parentElement;
  searchRow.classList.replace("col-sm-6", "col-md-10");
  searchRow.classList.add("d-flex", "flex-wrap", "gap-2", "align-items-center");
  search.style.cssText = "flex: 1 1 12rem; min-width: 0; width: auto";
  searchRow.appendChild(toolbar);
  toolbar.className = "d-flex flex-wrap gap-2 align-items-center";
  toolbar.innerHTML = '<button type="button" class="btn btn-outline-secondary btn-sm" data-clear>Clear filters</button><button type="button" class="btn btn-outline-secondary btn-sm" data-view aria-pressed="false">Detailed view</button><span class="text-muted small" role="status" aria-live="polite" data-count></span>';
  const view = toolbar.querySelector("[data-view]");
  const count = toolbar.querySelector("[data-count]");
  sidebar.innerHTML = '<div class="form-label">Categories:</div>';
  const menu = document.createElement("div");
  menu.className = "list-group";
  sidebar.appendChild(menu);

  function updateMenu() {
    menu.querySelectorAll("button").forEach(button => {
      const selected = (button.dataset.category || null) === category;
      button.classList.toggle("active", selected);
      button.setAttribute("aria-pressed", String(selected));
    });
  }
  for (const name of [null, ...Object.keys(data)]) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "list-group-item list-group-item-action";
    button.dataset.category = name || "";
    button.textContent = name || "All items";
    button.addEventListener("click", () => { category = name; updateMenu(); saveState(true); render(); });
    menu.appendChild(button);
  }
  updateMenu();

  function render() {
    const query = normalize(search.value);
    const groups = [];
    for (const [cat, section] of Object.entries(data)) {
      if (category && cat !== category || !section || typeof section !== "object") continue;
      for (const [subcat, entries] of Object.entries(section)) {
        if (subcat === "_display" || !Array.isArray(entries)) continue;
        const valid = entries.filter(item => item && typeof item === "object");
        const matches = valid.filter(item => matchesSearch(query, item));
        if (!matches.length) continue;
        const meta = normalizeMeta(section._display?.[subcat]);
        groups.push({ cat, subcat, matches, meta });
      }
    }
    const total = groups.reduce((sum, group) => sum + group.matches.length, 0);
    count.textContent = `${total} ${total === 1 ? "result" : "results"}`;
    container.innerHTML = "";
    container.className = "w-100";
    if (!total) {
      const message = document.createElement("p");
      message.className = "text-muted";
      message.textContent = "No items match these filters.";
      container.appendChild(message);
      return;
    }
    // Search results are ranked globally: names first, then other fields.
    const ranks = query ? [0, 1, 2, 3] : [null];
    for (const rank of ranks) {
      for (const group of groups) {
        const matches = rank === null ? group.matches : group.matches.filter(item => searchRank(query, item.Name, item) === rank);
        if (!matches.length) continue;
        const section = document.createElement("section");
        section.className = "items-section";
        const title = document.createElement("h2");
        title.textContent = `${group.cat} › ${group.subcat}`;
        section.appendChild(title);
        if (group.meta.type === "table") {
          const row = document.createElement("div");
          row.className = "row g-3";
          section.appendChild(row);
          container.appendChild(section);
          renderTable(matches, group.subcat, group.meta, "", row);
        } else {
          const list = document.createElement("div");
          list.className = "items-list";
          section.appendChild(list);
          container.appendChild(section);
          for (const item of matches) list.appendChild(renderCompactItem(item, group.cat, group.subcat, detailed, data[group.cat], rank));
        }
      }
    }
  }

  function saveState(push = false) {
    const url = new URL(window.location.href);
    if (search.value.trim()) url.searchParams.set("search", search.value.trim());
    else url.searchParams.delete("search");
    if (category) url.searchParams.set("category", category);
    else url.searchParams.delete("category");
    window.history[push ? "pushState" : "replaceState"](null, "", url);
  }
  search.addEventListener("input", () => { clearTimeout(timer); timer = setTimeout(() => { saveState(); render(); }, 150); });
  toolbar.querySelector("[data-clear]").addEventListener("click", () => {
    clearTimeout(timer); search.value = ""; category = null; updateMenu(); saveState(true); render(); search.focus();
  });
  view.addEventListener("click", () => {
    detailed = !detailed;
    view.textContent = detailed ? "Compact view" : "Detailed view";
    view.setAttribute("aria-pressed", String(detailed));
    render();
  });
  window.addEventListener("popstate", () => {
    clearTimeout(timer);
    const params = new URLSearchParams(window.location.search);
    search.value = params.get("search") || "";
    category = Object.hasOwn(data, params.get("category")) ? params.get("category") : null;
    updateMenu(); render();
  });
  render();
}

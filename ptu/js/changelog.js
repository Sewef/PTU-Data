import { includeHTML } from "/ptu/js/helpers.min.js";

const PAGE_SIZE = 40;
const labels = { added: "Added", modified: "Modified", removed: "Removed" };
const badgeClasses = { added: "text-bg-success", modified: "text-bg-warning", removed: "text-bg-danger" };
const byId = id => document.getElementById(id);
const comparison = byId("comparison");
const search = byId("changelog-search");
const changeType = byId("change-type");
let report, sectionId = "all", page = 1, allChanges = [];

function node(tag, className, text) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (text !== undefined) element.textContent = text;
  return element;
}

function normalize(value) {
  return String(value).normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
}

function renderValue(value) {
  if (Array.isArray(value)) {
    if (!value.length) return node("span", "text-body-secondary", "Empty list");
    const list = node("ul", "changelog-value-list");
    if (value.every(item => item === null || typeof item !== "object")) list.classList.add("changelog-inline-list");
    value.forEach(item => {
      const entry = node("li");
      const name = item && typeof item === "object" && !Array.isArray(item)
        ? item.Name ?? item.Species ?? item.Move : null;
      if (name !== null && name !== undefined) {
        const detail = node("details", "changelog-record");
        detail.append(node("summary", "", item.Form ? `${name} (${item.Form})` : name));
        const content = node("div", "changelog-record-body");
        detail.append(content);
        detail.addEventListener("toggle", () => {
          if (detail.open && !content.childElementCount) content.append(renderValue(item));
        });
        entry.append(detail);
      } else {
        entry.append(renderValue(item));
      }
      list.append(entry);
    });
    return list;
  }
  if (value !== null && typeof value === "object") {
    const fields = Object.entries(value);
    if (!fields.length) return node("span", "text-body-secondary", "Empty object");
    const list = node("dl", "changelog-value-fields");
    fields.forEach(([key, item]) => {
      list.append(node("dt", "", key));
      const definition = node("dd");
      definition.append(renderValue(item));
      list.append(definition);
    });
    return list;
  }
  return node("span", "changelog-scalar", value === "" ? '"" (empty string)' : String(value));
}

function renderFields(container, change) {
  const table = node("table", "changelog-diff-table");
  const head = node("thead"), header = node("tr");
  for (const title of ["Field", "Core", comparison.selectedOptions[0].textContent]) {
    const cell = node("th", "", title);
    cell.scope = "col";
    header.append(cell);
  }
  head.append(header);
  const body = node("tbody");
  for (const field of change.fields) {
    const row = node("tr", "changelog-field");
    const label = node("th", "changelog-field-name", field.path.join(" / ") || "Full entry");
    label.scope = "row";
    row.append(label);
    for (const [side, title] of [["before", "Core"], ["after", comparison.selectedOptions[0].textContent]]) {
      const box = node("td", `changelog-value ${side}`);
      box.dataset.label = title;
      box.append(field[`${side}_present`]
        ? renderValue(field[side])
        : node("span", "text-body-secondary fst-italic", "Not present"));
      row.append(box);
    }
    body.append(row);
  }
  table.append(head, body);
  container.append(table);
}

function renderChangeBody(container, change) {
  if (change.sectionId !== "features" || change.fields.some(field => !field.path.length)) {
    renderFields(container, change);
    return;
  }
  const groups = new Map();
  for (const field of change.fields) {
    const path = field.path;
    let prefix = [], title = "Class details", context = "";
    if (path[0] === "branches" && path.length >= 2) {
      prefix = path.slice(0, 2);
      title = path[1];
      context = "Branch details";
      if (path[2] === "features" && path.length >= 4) {
        prefix = path.slice(0, 4);
        title = path[3];
        context = path[1] === "Default" ? "Feature" : `Feature · ${path[1]}`;
      }
    }
    const key = JSON.stringify(prefix);
    if (!groups.has(key)) groups.set(key, { title, context, fields: [] });
    groups.get(key).fields.push({ ...field, path: path.slice(prefix.length) });
  }
  const toolbar = node("div", "changelog-details-toolbar");
  const expand = node("button", "btn btn-sm btn-outline-secondary", "Expand all details");
  expand.type = "button";
  toolbar.append(expand);
  container.append(toolbar);
  const details = [];
  const updateExpandLabel = () => {
    expand.textContent = details.every(detail => detail.open) ? "Collapse all details" : "Expand all details";
  };
  for (const group of groups.values()) {
    const section = node("details", "changelog-feature-group");
    const heading = node("summary");
    const fullRecord = group.fields.find(field => !field.path.length);
    const status = fullRecord && !fullRecord.before_present ? "added"
      : fullRecord && !fullRecord.after_present ? "removed" : "modified";
    heading.append(node("span", `badge me-2 ${badgeClasses[status]}`, labels[status]));
    heading.append(node("strong", "", group.title));
    if (group.context) heading.append(node("span", "changelog-group-context", group.context));
    heading.append(node("span", "changelog-group-count", `${group.fields.length} ${group.fields.length === 1 ? "field" : "fields"}`));
    section.append(heading);
    const content = node("div", "changelog-group-body");
    section.append(content);
    section.addEventListener("toggle", () => {
      if (section.open && !content.childElementCount) renderFields(content, group);
      updateExpandLabel();
    });
    details.push(section);
    container.append(section);
  }
  expand.addEventListener("click", () => {
    const open = !details.every(detail => detail.open);
    details.forEach(detail => { detail.open = open; });
    updateExpandLabel();
  });
}

function entryCard(change) {
  const card = node("details", "changelog-entry");
  const summary = node("summary");
  summary.append(node("span", `badge ${badgeClasses[change.status]}`, labels[change.status]));
  summary.append(node("strong", "", change.name));
  const sectionLabel = change.sectionId === "features" ? `${change.sectionLabel} · Class` : change.sectionLabel;
  summary.append(node("span", "entry-section small text-body-secondary", `${sectionLabel} · ${change.fields.length} ${change.fields.length === 1 ? "field" : "fields"}`));
  const body = node("div", "changelog-entry-body");
  // Populate only expanded entries, keeping large Pokédex comparisons responsive.
  card.addEventListener("toggle", () => {
    if (card.open && !body.childElementCount) renderChangeBody(body, change);
  });
  card.append(summary, body);
  return card;
}

function render() {
  const terms = normalize(search.value).trim().split(/\s+/).filter(Boolean);
  const filtered = allChanges.filter(change =>
    (sectionId === "all" || change.sectionId === sectionId) &&
    (changeType.value === "all" || change.status === changeType.value) &&
    terms.every(term => change.searchText.includes(term)));
  const pages = Math.max(1, Math.ceil(filtered.length / PAGE_SIZE));
  page = Math.min(page, pages);
  const start = (page - 1) * PAGE_SIZE;
  const cards = filtered.slice(start, start + PAGE_SIZE).map(entryCard);
  byId("changes").replaceChildren(...cards);
  if (!cards.length) {
    byId("changes").append(node("p", "border rounded-3 p-4 text-body-secondary", "No differences match these filters."));
  }
  byId("result-count").textContent = filtered.length
    ? `${start + 1}–${Math.min(start + PAGE_SIZE, filtered.length)} of ${filtered.length} differences`
    : "0 differences";
  byId("pagination").hidden = pages <= 1;
  byId("page-label").textContent = `Page ${page} of ${pages}`;
  byId("previous-page").disabled = page <= 1;
  byId("next-page").disabled = page >= pages;
  byId("section-filters").querySelectorAll("button").forEach(button => {
    const active = button.dataset.section === sectionId;
    button.classList.toggle("btn-primary", active);
    button.classList.toggle("btn-outline-secondary", !active);
    button.setAttribute("aria-pressed", String(active));
  });
}

function selectComparison() {
  const sections = report.comparisons[comparison.value].sections;
  allChanges = sections.flatMap(section => section.changes.map(change => ({
    ...change, sectionId: section.id, sectionLabel: section.label,
    searchText: normalize(`${section.label} ${change.name} ${JSON.stringify(change.fields)}`)
  })));
  for (const status of Object.keys(labels)) {
    byId(`count-${status}`).textContent = sections.reduce((total, section) => total + section.counts[status], 0).toLocaleString("en");
  }
  const filters = [{ id: "all", label: "All sections", count: allChanges.length },
    ...sections.map(section => ({ id: section.id, label: section.label, count: section.changes.length }))];
  byId("section-filters").replaceChildren(...filters.map(section => {
    const button = node("button", "btn", section.label);
    button.type = "button";
    button.dataset.section = section.id;
    button.append(node("span", "badge bg-body-secondary text-body", section.count.toLocaleString("en")));
    button.addEventListener("click", () => { sectionId = section.id; page = 1; render(); });
    return button;
  }));
  page = 1;
  const url = new URL(location.href);
  url.searchParams.set("compare", comparison.value);
  history.replaceState(null, "", url);
  render();
}

async function init() {
  includeHTML();
  const requested = new URLSearchParams(location.search).get("compare");
  if (["community", "homebrew"].includes(requested)) comparison.value = requested;
  try {
    const response = await fetch("/ptu/data/changelog.min.json", { cache: "no-cache" });
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    report = await response.json();
    selectComparison();
    comparison.disabled = false;
    byId("load-status").hidden = true;
    byId("changelog-content").hidden = false;
  } catch (error) {
    byId("load-status").className = "alert alert-danger";
    byId("load-status").textContent = "The changelog could not be loaded. Please try reloading the page.";
    console.error("Changelog loading failed:", error);
  }
}

comparison.addEventListener("change", selectComparison);
changeType.addEventListener("change", () => { page = 1; render(); });
let searchTimer;
search.addEventListener("input", () => {
  clearTimeout(searchTimer);
  searchTimer = setTimeout(() => { page = 1; render(); }, 150);
});
byId("reset-filters").addEventListener("click", () => {
  search.value = ""; changeType.value = "all"; sectionId = "all"; page = 1; render();
});
for (const [id, direction] of [["previous-page", -1], ["next-page", 1]]) {
  byId(id).addEventListener("click", () => {
    page += direction;
    render();
    byId("result-count").scrollIntoView({ block: "start" });
    byId("changes").querySelector("summary")?.focus();
  });
}
init();

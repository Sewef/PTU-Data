export function normalizeSearch(value) {
  return String(value ?? "").normalize("NFKD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase().replace(/[^a-z0-9]+/g, " ").trim().replace(/\s+/g, " ");
}

export function searchText(value) {
  if (value == null) return "";
  if (Array.isArray(value)) return value.map(searchText).join(" ");
  if (typeof value === "object") return Object.entries(value)
    .filter(([key]) => !key.startsWith("_"))
    .map(([, child]) => searchText(child)).join(" ");
  return String(value).replace(/\[\[[^:\]]+:([^\]]+)\]\](?:\(([^)]*)\))?/g, (_, name, label) => label || name);
}

export function matchesSearch(query, value) {
  const terms = normalizeSearch(query).split(" ").filter(Boolean);
  const text = normalizeSearch(searchText(value));
  return terms.every(term => text.includes(term));
}

export function searchRank(query, name, value) {
  const q = normalizeSearch(query), n = normalizeSearch(name);
  if (!q) return 0;
  if (n === q) return 0;
  if (n.startsWith(q)) return 1;
  if (matchesSearch(q, n)) return 2;
  return matchesSearch(q, value) ? 3 : Infinity;
}

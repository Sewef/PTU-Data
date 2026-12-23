import {
  applyInitialSearchParam,
  debounce,
  buildPillSection,
  getSelectedPills
} from "/ptu/js/helpers.min.js";
import { configureReferenceModal } from "/ptu/js/ptu_reference_modal.min.js";
import { matchesSearch, searchRank, normalizeSearch } from "/ptu/js/search_utils.min.js";

// =========================
// Config
// =========================
const CFG = {
  iconPatterns: [(base, num) => `${base}/${num}.png`],
  showMethodLabel: false
};

// =========================
// Constants
// =========================
const DATASET_BASE = "/ptu/data/pokedex";
const PRESET_DIRS = { Core: "core", Community: "community", Homebrew: "homebrew" };

const FILES_BY_LABEL = {
  "Core": "pokedex_core.min.json",
  "AlolaDex": "pokedex_7g.min.json",
  "GalarDex": "pokedex_8g.min.json",
  "HisuiDex": "pokedex_8g_hisui.min.json",
  "Core (Homebrew)": "pokedex_core.min.json",
  "AlolaDex (Homebrew)": "pokedex_7g.min.json",
  "GalarDex (Homebrew)": "pokedex_8g.min.json",
  "HisuiDex (Homebrew)": "pokedex_8g_hisui.min.json",
  "Core (Community Homebrew)": "pokedex_core.min.json",
  "AlolaDex (Community Homebrew)": "pokedex_7g.min.json",
  "GalarDex (Community Homebrew)": "pokedex_8g.min.json",
  "HisuiDex (Community Homebrew)": "pokedex_8g_hisui.min.json",
  "PaldeaDex (Community Homebrew)": "pokedex_9g.min.json",
};

const PRESETS = {
  Core: ["Core", "AlolaDex", "GalarDex", "HisuiDex"],
  Community: [
    "Core (Community Homebrew)",
    "AlolaDex (Community Homebrew)",
    "GalarDex (Community Homebrew)",
    "HisuiDex (Community Homebrew)",
    "PaldeaDex (Community Homebrew)",
  ],
  Homebrew: [
    "Core (Homebrew)",
    "AlolaDex (Homebrew)",
    "GalarDex (Homebrew)",
    "HisuiDex (Homebrew)",
    "PaldeaDex (Community Homebrew)",
  ],
  FanDex: [
    "Variant",
    "Insurgence",
    "Sage",
    "Uranium",
    "Slime Rancher"
  ],
};

const FANDEX_FILES = {
  "Variant": "pokedex_variant.min.json",
  "Insurgence": "pokedex_insurgence.min.json",
  "Sage": "pokedex_sage.min.json",
  "Uranium": "pokedex_uranium.min.json",
  "Slime Rancher": "pokedex_slimerancher.min.json"
};

const FANDEX_MECHANICS_FILES = {
  "Variant": "variant_mechanics.html",
  "Insurgence": "insurgence_mechanics.html",
  "Sage": "sage_mechanics.html",
  "Uranium": "uranium_mechanics.html"
};

const FANDEX_SOURCE_URLS = {
  "Variant": "https://docs.google.com/document/d/1Y686fpUCixqBgic_NW_Wrk7X38vI9sqEiSMwFKRKWW0/edit?tab=t.0#bookmark=id.wzm669exkjej",
  "Insurgence": "https://docs.google.com/document/d/1Y686fpUCixqBgic_NW_Wrk7X38vI9sqEiSMwFKRKWW0/edit?tab=t.0#bookmark=id.5l96it1gtgpk",
  "Sage": "https://docs.google.com/document/d/1Y686fpUCixqBgic_NW_Wrk7X38vI9sqEiSMwFKRKWW0/edit?tab=t.0#bookmark=id.esoj8x4i3as3",
  "Uranium": "https://docs.google.com/document/d/1Y686fpUCixqBgic_NW_Wrk7X38vI9sqEiSMwFKRKWW0/edit?tab=t.0#bookmark=id.fxqffpi5o480",
  "Slime Rancher": "https://docs.google.com/document/d/1Y686fpUCixqBgic_NW_Wrk7X38vI9sqEiSMwFKRKWW0/edit?tab=t.0#bookmark=id.az542nzarvmw"
};

const MECHANICS_BASE = "/ptu/data/mechanics";

const POKESHEETS_FILE_BY_PRESET = {
  Core: {
    dex: "/ptu/data/pokesheets/pokedex_core.min.json",
    moves: "/ptu/data/pokesheets/moves_core.min.json",
  },
  Community: {
    dex: "/ptu/data/pokesheets/pokedex_community.min.json",
    moves: "/ptu/data/pokesheets/moves_community.min.json",
  },
  Homebrew: {
    dex: "/ptu/data/pokesheets/pokedex_homebrew.min.json",
    moves: "/ptu/data/pokesheets/moves_homebrew.min.json",
  }
};


const SHOWN_TAGS = new Set(["N", "Stab"]);

let selectedPreset = window.selectedPreset || "Core";
let selectedLabels = new Set(PRESETS[selectedPreset] || []);
let selectedFanDexBase = window.selectedPreset || "Core"; // Base dataset for FanDex (Core, Community or Homebrew)

configureReferenceModal({
  getPreset: () => selectedPreset,
  getSelectedLabels: () => selectedLabels,
  getFanDexBase: () => selectedFanDexBase
});

// =========================
// Hash state management
// =========================
let _cachedHashParams = null;
let _lastHashTime = 0;

function getHashParams() {
  const hash = window.location.hash.slice(1);
  // Cache to avoid recreating URLSearchParams object on each call
  if (_cachedHashParams && _lastHashTime === hash) {
    return _cachedHashParams;
  }
  _cachedHashParams = new URLSearchParams(hash);
  _lastHashTime = hash;
  return _cachedHashParams;
}

function setHashParams(obj) {
  const params = new URLSearchParams(obj);
  const newHash = params.toString();
  _cachedHashParams = null; // Invalidate cache
  window.history.replaceState({}, "", `#${newHash}`);
}

function loadPokedexState() {
  const params = getHashParams();
  const query = params.get("q") || "";
  const typeStr = params.get("types") || "";
  const habitatStr = params.get("habitats") || "";
  const mode = params.get("mode") || "any";

  return { query, typeStr, habitatStr, mode };
}

function savePokedexState(query, types, habitats, mode) {
  const obj = {};
  if (query) obj.q = query;
  if (types && types.length) obj.types = types.join(",");
  if (habitats && habitats.length) obj.habitats = habitats.join(",");
  if (mode && mode !== "any") obj.mode = mode;
  if (SELECTED_EVOLUTION_STAGES.size) obj.stages = [...SELECTED_EVOLUTION_STAGES].join(",");
  for (const field of ["move", "ability", "capability"]) {
    const value = document.getElementById(`filter-${field}`)?.value.trim();
    if (value) obj[field] = value;
  }
  setHashParams(obj);
}

// =========================
// Filtering / Performance
// =========================
let TYPE_MATCH_MODE = 'any'; // 'any' (OR) || 'all' (AND) for type matching
const GRID_CHUNK_SIZE = 60; // smaller batch to speed up first paint
let __RENDER_SEQ = 0;
let __TYPE_CACHE__ = new WeakMap(); // cache pokemon -> types[] (must be let to allow reset)
let SELECTED_EVOLUTION_STAGES = new Set(); // evolution stages 1, 2, 3, or 'final'
// =========================
// Caches & Utilities

// --- Wildcard helpers (normalize + glob '*' anywhere) ---
function __normalizeToken(s) {
  return String(s || "")
    .normalize("NFD").replace(/[\u0300-\u036f]/g, "")
    .toLowerCase()
    .replace(/[\u2013\u2014\-_]/g, "-")  // normalize dashes
    .replace(/\s+/g, " ")                // collapse spaces
    .trim();
}
function __makeWildcardMatcher(queryRaw) {
  const q = __normalizeToken(queryRaw || "");
  if (!q) return () => true;
  // escape regex specials then expand '*' to '.*'
  const esc = q.replace(/[.+?^${}()|[\]\\]/g, "\\$&");
  const glob = esc.replace(/\*/g, ".*");
  const rx = new RegExp("^" + glob + "$");
  return (s) => rx.test(__normalizeToken(s));
}
// =========================
const _fetchCache = new Map(); // url -> Promise(json)
let _sourceLabelByPokemon = new WeakMap(); // pokemon object -> dataset label
const pad3 = (n) => String(n).padStart(3, "0");
const slugify = (s) => (s || "").toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
const $ = (sel) => document.querySelector(sel);

const escapeHtml = (s) => String(s).replace(/[&<>"']/g, (c) => ({
  "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
}[c]));

function renderAbilityReference(name) {
  const label = String(name).trim();
  const becomesMatch = label.match(/^Becomes\s+(.+)$/i);
  const abilityName = becomesMatch ? becomesMatch[1].trim() : label;
  return `<a href="#" class="js-reference-link" data-ability="${escapeHtml(abilityName)}">${escapeHtml(label)}</a>`;
}

// Helper: Build full display name including form if present
function getFullSpeciesName(p) {
  const species = p?.Species || "";
  const form = p?.Form || "";
  return form ? `${species} (${form})` : species;
}

async function fetchJson(url, { strict = true, cache = "no-store" } = {}) {
  if (!url) return strict ? Promise.reject(new Error("No URL")) : [];
  if (_fetchCache.has(url)) return _fetchCache.get(url);
  const p = fetch(url, { cache })
    .then((r) => {
      if (strict && !r.ok) throw new Error(`HTTP ${r.status} for ${url}`);
      return r.ok ? r.json() : [];
    })
    .catch((e) => {
      console.warn("[fetchJson] skip", url, e.message || e);
      return [];
    });
  _fetchCache.set(url, p);
  return p;
}

function urlsForPreset(presetName, onlyLabels) {
  if (presetName === "FanDex") {
    // For FanDex, if onlyLabels is an empty array, don't load anything
    const labels = (onlyLabels && onlyLabels.length > 0) ? onlyLabels : [];
    return labels.map(lbl => ({
      label: lbl,
      url: `${DATASET_BASE}${DATASET_BASE.endsWith("/") ? "" : "/"}fandex/${FANDEX_FILES[lbl]}`
    }));
  }
  const dir = PRESET_DIRS[presetName];
  const labels = (onlyLabels && onlyLabels.length ? onlyLabels : (PRESETS[presetName] || []));
  return labels.map(lbl => ({
    label: lbl,
    url: `${DATASET_BASE}${DATASET_BASE.endsWith("/") ? "" : "/"}${dir}/${FILES_BY_LABEL[lbl]}`
  }));
}

async function loadPokedex() {
  const sources = urlsForPreset(selectedPreset, Array.from(selectedLabels || []));
  if (!sources.length) {
    // For FanDex without selection, return an empty array instead of an error
    if (selectedPreset === "FanDex") return [];
    throw new Error(`No sources for preset ${selectedPreset}`);
  }
  const results = await Promise.all(sources.map(async ({ label, url }) => {
    const data = await fetchJson(url, { strict: true });
    if (Array.isArray(data)) return { label, rows: data };
    // accept { key: obj } maps
    return {
      label,
      rows: data && typeof data === "object" ? Object.values(data) : []
    };
  }));

  // merge with de-dup (Number::Species::Form)
  const merged = [];
  const seen = new Set();
  for (const { label, rows } of results) {
    for (const row of rows) {
      if (row && typeof row === "object") {
        _sourceLabelByPokemon.set(row, label);
      }
      const num = row?.Number ?? row?.number ?? "";
      const sp = row?.Species ?? row?.species ?? "";
      const form = row?.Form ?? "";
      const key = `${num}::${sp}::${form}`;
      if (seen.has(key)) continue;
      seen.add(key);
      merged.push(row);
    }
  }
  return merged;
}

function clearPokedexCaches() {
  _fetchCache.clear();
  _sourceLabelByPokemon = new WeakMap();
  __TYPE_CACHE__ = new WeakMap();
}

// =========================
// Modal helpers
// =========================
let dexModalInstance = null;
function getDexModalInstance() {
  const el = $("#dexModal");
  if (!el) return null;
  dexModalInstance = bootstrap.Modal.getOrCreateInstance(el, { backdrop: true, focus: true, keyboard: true });
  return dexModalInstance;
}
function isDexModalShown() {
  const el = $("#dexModal");
  return !!el && el.classList.contains("show");
}

async function copyToClipboard(text) {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    // Fallback
    try {
      const ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      document.execCommand("copy");
      document.body.removeChild(ta);
      return true;
    } catch {
      return false;
    }
  }
}

function showPokesheetsFeedback(msg, ok = true) {
  const fb = document.querySelector("#pokesheets-feedback");
  if (!fb) return;
  fb.textContent = msg;
  fb.classList.toggle("text-success", ok);
  fb.classList.toggle("text-danger", !ok);
}

function getPokesheetsUrlsForPreset() {
  // Only defined for Homebrew today
  return POKESHEETS_FILE_BY_PRESET[selectedPreset] || null;
}
// We'll reuse window.__POKEDEX as the Dex payload (merged, filtered by selected labels)

document.addEventListener("click", async (ev) => {
  const btnDex = ev.target.closest("#btn-copy-pokesheets-dex");
  const btnMoves = ev.target.closest("#btn-copy-pokesheets-moves");
  if (!btnDex && !btnMoves) return;

  const urls = getPokesheetsUrlsForPreset();
  if (!urls) {
    showPokesheetsFeedback("Pokésheets export is only available for the Homebrew dataset.", false);
    return;
  }

  if (btnDex) {
    try {
      // Single fetch - extract both JSON and text from response
      const response = await fetch(urls.dex, { cache: "no-store" });
      if (!response.ok) throw new Error("HTTP");
      const txt = await response.text();
      // Validate JSON by parsing
      JSON.parse(txt);
      const ok = await copyToClipboard(txt);
      showPokesheetsFeedback(ok ? "Dex JSON copied to clipboard." : "Failed to copy Dex JSON.", ok);
    } catch {
      showPokesheetsFeedback("Failed to copy Dex JSON.", false);
    }
    return;
  }

  if (btnMoves) {
    try {
      // Single fetch - extract both JSON and text from response
      const response = await fetch(urls.moves, { cache: "no-store" });
      if (!response.ok) throw new Error("HTTP");
      const txt = await response.text();
      // Validate JSON by parsing
      JSON.parse(txt);
      const ok = await copyToClipboard(txt);
      showPokesheetsFeedback(ok ? "Moves JSON copied to clipboard." : "Failed to copy Moves JSON.", ok);
    } catch {
      showPokesheetsFeedback("Failed to copy Moves JSON.", false);
    }
  }
});



// =========================
// Types & Badges helpers
// =========================
// Extraction robuste des types, y compris le cas:
// "Type": [ { "Baille": ["Fire","Flying"], "Pom Pom": ["Electric","Flying"], ... } ]
function extractTypes(p) {
  // Check cache first (WeakMap: pokemon object -> types array)
  if (typeof __TYPE_CACHE__ !== "undefined" && __TYPE_CACHE__ && __TYPE_CACHE__.has(p)) {
    return __TYPE_CACHE__.get(p);
  }

  const info = p?.["Basic Information"] || {};
  const raw = info.Type;

  const out = [];
  const push = (t) => {
    if (!t) return;
    const s = String(t).trim();
    if (s && !out.includes(s)) out.push(s);
  };

  if (Array.isArray(raw)) {
    // ex: ["Fire","Flying"] OU [ { "Baille":[...], "Pom Pom":[...] } ]
    for (const item of raw) {
      if (typeof item === "string") {
        push(item);
      } else if (item && typeof item === "object") {
        // Union de toutes les formes si objet rencontré
        for (const v of Object.values(item)) {
          if (Array.isArray(v)) {
            v.forEach(push);
          } else {
            push(v);
          }
        }
      }
    }
  } else if (raw && typeof raw === "object") {
    // Au cas où "Type" serait directement un objet { Forme: [..], ... }
    for (const v of Object.values(raw)) {
      if (Array.isArray(v)) {
        v.forEach(push);
      } else {
        push(v);
      }
    }
  } else {
    // String simple ou null/undefined
    push(raw);
  }

  // Cache the result for future calls
  if (typeof __TYPE_CACHE__ !== "undefined" && __TYPE_CACHE__ && typeof __TYPE_CACHE__.set === "function") {
    __TYPE_CACHE__.set(p, out);
  }

  return out;
}

// Strictly read only the species' own types (ignore per-form mappings)
function speciesTypes(p) {
  const info = p?.["Basic Information"] || {};
  const raw = info.Type;
  const out = [];
  const push = (t) => {
    if (!t) return;
    const s = String(t).trim();
    if (s && !out.includes(s)) out.push(s);
  };
  if (Array.isArray(raw)) {
    // Only keep plain string entries (species' base typing)
    for (const item of raw) {
      if (typeof item === "string") push(item);
    }
  } else if (typeof raw === "string") {
    push(raw);
  }
  // Fallback: if nothing detected from plain strings, fall back to union (keeps old behavior)
  if (!out.length) return extractTypes(p);
  return out;
}

// Snapshot the current radio mode to avoid stale globals
function currentTypeMatchMode() {
  const checked = document.querySelector('input[name="type-mode"]:checked');
  if (checked) return checked.id.endsWith('all') ? 'all' : 'any';
  // Fallback to last known global (avoids race when clicking label then a type immediately)
  if (typeof TYPE_MATCH_MODE !== "undefined" && (TYPE_MATCH_MODE === 'all' || TYPE_MATCH_MODE === 'any')) {
    return TYPE_MATCH_MODE;
  }
  return 'any';
}


function wrapTypes(t) {
  if (!t) return "";
  if (typeof t === "string") return t;
  if (!Array.isArray(t)) t = [t];
  return t.map(x => `<span class="type-pill card-type-${x}">${x}</span>`).join("");
}

function renderFormType(val) {
  if (!val) return "";
  if (typeof val === "string") return val;
  if (Array.isArray(val)) return wrapTypes(val);
  if (typeof val === "object") {
    return Object.entries(val).map(([form, types]) =>
      `<div class="mb-1"><span class="fw-semibold">${form}</span> : ${wrapTypes(types)}</div>`
    ).join("");
  }
  return String(val ?? "");
}

function collectTypes(rows) {
  const set = new Set();
  rows.forEach(r => extractTypes(r).forEach(t => set.add(t)));
  return Array.from(set).sort();
}

function pokemonHabitats(p) {
  return p?.["Other Information"]?.Habitat || [];
}

function collectHabitats(rows) {
  const set = new Set();
  rows.forEach(p => pokemonHabitats(p).forEach(habitat => set.add(habitat)));
  return Array.from(set).sort((a, b) => a.localeCompare(b));
}

// =========================
// Rendering: grid
// =========================
// Cache for type colors to avoid repeated getComputedStyle calls
const _typeColorCache = new Map();

function getTypeColor(type) {
  if (_typeColorCache.has(type)) return _typeColorCache.get(type);

  const dummy = document.createElement("div");
  dummy.style.display = "none";
  dummy.classList.add(`card-type-${type}`);
  document.body.appendChild(dummy);

  const color = getComputedStyle(dummy).getPropertyValue("--type-color")?.trim() || "#999";
  document.body.removeChild(dummy);

  _typeColorCache.set(type, color);
  return color;
}

function setupIcon(img, num, name, mode = "icon", pokemon = null) {
  const slug = slugify(name || "");
  let base = mode === "full" ? "/ptu/img/pokemon/full" : "/ptu/img/pokemon/icons";

  // For FanDex, use the dataset this Pokémon was loaded from. Using the first
  // selected label breaks as soon as multiple FanDex sources are displayed.
  if (selectedPreset === "FanDex" && selectedLabels.size > 0) {
    const sourceLabel = _sourceLabelByPokemon.get(pokemon)
      || Array.from(selectedLabels)[0];
    const subdir = sourceLabel.toLowerCase(); // "Insurgence" -> "insurgence"
    base = `${base}/${subdir}`;
  }

  // Use the first pattern (others could be tried if you add more)
  img.src = CFG.iconPatterns[0](base, num, slug);
}

// Analyze type structure to detect form variants
function analyzeFormTypes(p) {
  const info = p?.["Basic Information"] || {};
  const raw = info.Type;
  
  // Check if Type contains an array with form objects
  if (Array.isArray(raw) && raw.length > 0) {
    const firstItem = raw[0];
    if (firstItem && typeof firstItem === "object" && !Array.isArray(firstItem)) {
      // This is a form variant object like { "Baille": ["Fire","Flying"], "Pom Pom": [...] }
      const primaryTypes = [];
      const secondaryTypes = [];
      
      for (const formTypes of Object.values(firstItem)) {
        if (Array.isArray(formTypes)) {
          if (formTypes[0] && !primaryTypes.includes(formTypes[0])) {
            primaryTypes.push(formTypes[0]);
          }
          if (formTypes[1] && !secondaryTypes.includes(formTypes[1])) {
            secondaryTypes.push(formTypes[1]);
          }
        }
      }
      
      if (primaryTypes.length > 1) {
        return {
          hasFormVariants: true,
          primaryTypes,
          secondaryType: secondaryTypes[0] || null
        };
      }
    }
  }
  
  // Normal case: return extracted types
  return {
    hasFormVariants: false,
    types: extractTypes(p)
  };
}

function applyBadgeBackground(el, types) {
  if (!types || types.length === 0) {
    el.style.background = "#151922";
    return;
  }
  if (types.length === 1) {
    el.classList.add(`card-type-${types[0]}`);
    el.style.background = `var(--type-color)`;
    el.style.color = "#0f1115";
    el.style.borderColor = "rgba(255,255,255,.15)";
  } else if (types.length === 2) {
    // Dual-type: 50/50 horizontal split
    const c1 = getTypeColor(types[0]);
    const c2 = getTypeColor(types[1]);
    el.style.background = `linear-gradient(90deg, ${c1} 50%, ${c2} 50%)`;
    el.style.borderColor = "rgba(255,255,255,.15)";
  } else {
    // More than 2 types (form variants): horizontal stripes
    const colors = types.map(t => getTypeColor(t));
    const stripeHeight = 100 / types.length;
    const stops = [];
    for (let i = 0; i < colors.length; i++) {
      const start = i * stripeHeight;
      const end = (i + 1) * stripeHeight;
      stops.push(`${colors[i]} ${start}%`, `${colors[i]} ${end}%`);
    }
    el.style.background = `linear-gradient(to bottom, ${stops.join(", ")})`;
    el.style.borderColor = "rgba(255,255,255,.15)";
  }
}

function applyBadgeBackgroundWithForms(el, typeInfo) {
  if (typeInfo.hasFormVariants) {
    // Form variants: left half with horizontal stripes, right half with secondary type
    const primaryColors = typeInfo.primaryTypes.map(t => getTypeColor(t));
    const stripeHeight = 100 / typeInfo.primaryTypes.length;
    const leftStops = [];
    
    for (let i = 0; i < primaryColors.length; i++) {
      const start = i * stripeHeight;
      const end = (i + 1) * stripeHeight;
      leftStops.push(`${primaryColors[i]} ${start}%`, `${primaryColors[i]} ${end}%`);
    }
    
    if (typeInfo.secondaryType) {
      const secondaryColor = getTypeColor(typeInfo.secondaryType);
      el.style.background = `
        linear-gradient(90deg, 
          transparent 0%, transparent 50%,
          ${secondaryColor} 50%, ${secondaryColor} 100%
        ),
        linear-gradient(to bottom, ${leftStops.join(", ")})
      `.trim();
    } else {
      el.style.background = `linear-gradient(to bottom, ${leftStops.join(", ")})`;
    }
    el.style.borderColor = "rgba(255,255,255,.15)";
  } else {
    // Normal types
    applyBadgeBackground(el, typeInfo.types);
  }
}


function renderGrid(rows) {
  const __SEQ__ = (++__RENDER_SEQ);

  const grid = $("#dex-grid");
  if (!grid) return;
  grid.innerHTML = "";
  if (!rows.length) {
    grid.innerHTML = '<p class="text-muted">No Pokémon match these filters.</p>';
    return;
  }
  grid.querySelectorAll("#grid-sentinel").forEach(n => n.remove());

  const CHUNK = (typeof GRID_CHUNK_SIZE === "number" && GRID_CHUNK_SIZE > 0) ? GRID_CHUNK_SIZE : 60;
  let index = 0;

  function appendBatch() {
    if (__SEQ__ !== __RENDER_SEQ) return;
    const frag = document.createDocumentFragment();
    const end = Math.min(index + CHUNK, rows.length);
    for (; index < end; index++) {
      const p = rows[index];
      const name = getFullSpeciesName(p) || "Unknown";
      const num = pad3(p.Number ?? "0");
      const typeInfo = analyzeFormTypes(p);

      const li = document.createElement("div");
      li.className = "dex-badge";
      if (p.Legendary) {
        li.classList.add("legendary");
      }
      
      // Store type info in dataset for background application
      if (typeInfo.hasFormVariants) {
        li.dataset.hasFormVariants = "true";
        li.dataset.primaryTypes = typeInfo.primaryTypes.join(",");
        if (typeInfo.secondaryType) {
          li.dataset.secondaryType = typeInfo.secondaryType;
        }
        li.dataset.types = [...typeInfo.primaryTypes, typeInfo.secondaryType].filter(Boolean).join(",");
      } else {
        li.dataset.types = (typeInfo.types || []).join(",");
      }

      const iconWrap = document.createElement("div");
      iconWrap.className = "icon dark-background";
      const img = document.createElement("img");
      setupIcon(img, p.Icon || p.Number, name, "icon", p);
      iconWrap.appendChild(img);
      li.appendChild(iconWrap);

      const numBadge = document.createElement("div");
      numBadge.className = "dex-num-badge";
      numBadge.textContent = `#${num}`;
      li.appendChild(numBadge);

      const label = document.createElement("div");
      label.className = "dex-label";
      label.textContent = name;
      li.appendChild(label);

      li.addEventListener("click", () => openDetail(p));
      frag.appendChild(li);
    }
    if (__SEQ__ !== __RENDER_SEQ) return;

    grid.appendChild(frag);

    // Apply type backgrounds to the last batch only
    const batch = Array.from(grid.querySelectorAll(".dex-badge")).slice(-CHUNK);
    for (const el of batch) {
      if (el.dataset.hasFormVariants === "true") {
        const typeInfo = {
          hasFormVariants: true,
          primaryTypes: el.dataset.primaryTypes ? el.dataset.primaryTypes.split(",") : [],
          secondaryType: el.dataset.secondaryType || null
        };
        applyBadgeBackgroundWithForms(el, typeInfo);
      } else {
        const types = el.dataset.types ? el.dataset.types.split(",") : [];
        applyBadgeBackground(el, types);
      }
    }

    if (__SEQ__ !== __RENDER_SEQ) return;
    if (index < rows.length) {
      setTimeout(appendBatch, 0);
    }
  }

  appendBatch();
}


// =========================
// Rendering: details modal
// =========================
function transformBasicInformation(v) {
  if (!v || typeof v !== "object") return v;

  // Type -> déjà en place
  if (v?.Type) {
    const t = v.Type;
    if (Array.isArray(t)) {
      if (t.length && typeof t[0] === "string") {
        v.Type = wrapTypes(t);
      } else if (t.length && typeof t[0] === "object") {
        v.Type = renderFormType(t[0]);
      } else {
        v.Type = "";
      }
    } else {
      v.Type = renderFormType(t);
    }
  }

  // Expand stored categories into display labels; arrays within a slot are alternatives.
  if (v.Abilities) {
    for (const [tier, label] of [["Basic", "Basic Ability"], ["Advanced", "Adv Ability"], ["High", "High Ability"]]) {
      const slots = v.Abilities[tier] || [];
      slots.forEach((value, index) => {
        const suffix = slots.length > 1 ? " " + (index + 1) : "";
        v[label + suffix] = value;
      });
    }
    delete v.Abilities;
  }

  // Ability(s) -> string OU tableau -> liens cliquables
  for (const [bk, bv] of Object.entries(v)) {
    if (/ability/i.test(bk) && !/capabilit/i.test(bk)) {
      if (Array.isArray(bv)) {
        const parts = bv
          .filter(x => x != null && String(x).trim())
          .map(renderAbilityReference);
        v[bk] = parts.join(" / ");
      } else if (typeof bv === "string" && bv.trim()) {
        v[bk] = renderAbilityReference(bv);
      }
    }
  }
  return v;
}

function renderBasicInformation(info, depth = 0) {
  const h = Math.min(4 + depth, 6);
  const entries = Object.entries(info || {}).filter(([key]) => key !== "Type");
  const abilities = entries.filter(([key]) => /ability/i.test(key) && !/capabilit/i.test(key));
  const other = Object.fromEntries(entries.filter(([key]) => !(/ability/i.test(key) && !/capabilit/i.test(key))));
  const rows = abilities.map(([key, value]) => `<div class="row border-bottom py-1"><div class="col-4 fw-semibold">${escapeHtml(key)}</div><div class="col-8">${value}</div></div>`).join("");
  return `<section class="mt-3"><h${h} class="text-muted">Basic Information</h${h}>${renderObject(other, depth + 1)}${rows ? `<div class="mt-3"><h${Math.min(h + 1, 6)} class="text-muted">Abilities</h${Math.min(h + 1, 6)}>${rows}</div>` : ""}</section>`;
}

function renderBaseStats(stats, depth = 0) {
  const order = ["HP", "Attack", "Defense", "Special Attack", "Special Defense", "Speed"];
  const h = Math.min(4 + depth, 6);

  // Single form
  if (!("Small" in (stats || {}))) {
    const total = order.reduce((s, k) => s + (stats?.[k] ?? 0), 0);
    const rows = order.map(k => `
        <tr><td class="text-start">${k}</td><td class="text-end">${stats?.[k] ?? 0}</td></tr>
      `).join("");
    return `
        <div class="mt-3">
          <h${h} class="text-muted">Base Stats</h${h}>
          <table class="table table-sm align-middle"><tbody>
            ${rows}
            <tr class="fw-semibold"><td class="text-start">Total</td><td class="text-end">${total}</td></tr>
          </tbody></table>
        </div>`;
  }

  // Multi-size
  const forms = { "Small": "S", "Average": "M", "Large": "L", "Super Size": "XL" };
  const totals = {};
  Object.keys(forms).forEach(f => totals[f] = order.reduce((s, k) => s + (stats[f]?.[k] ?? 0), 0));

  const rows = order.map(k => `
      <tr><td class="text-start">${k}</td>${Object.keys(forms).map(f => `<td class="text-center">${stats[f]?.[k] ?? 0}</td>`).join("")}</tr>
    `).join("");

  return `
      <div class="mt-3">
        <h${h} class="text-muted">Base Stats</h${h}>
        <table class="table table-sm align-middle">
          <thead><tr><th class="text-start"></th>${Object.values(forms).map(lbl => `<th class="text-center">${lbl}</th>`).join("")}</tr></thead>
          <tbody>
            ${rows}
            <tr class="fw-semibold"><td class="text-start">Total</td>${Object.keys(forms).map(f => `<td class="text-center">${totals[f]}</td>`).join("")}</tr>
          </tbody>
        </table>
      </div>`;
}

function renderSkills(skills, depth = 0) {
  const h = Math.min(4 + depth, 6);
  const rows = Object.entries(skills || {}).map(([k, v]) => `
      <li class="dex-skill"><span class="skill-key">${escapeHtml(k)}</span><strong class="skill-val">${escapeHtml(String(v))}</strong></li>`).join("");
  return rows ? `
      <div class="mt-3">
        <h${h} class="text-muted">Skills</h${h}>
        <ul class="dex-skills">${rows}</ul>
      </div>` : "";
}

function renderEvolutionList(evos, base, depth = 0) {
  if (!Array.isArray(evos) || !evos.length) return "";
  const h = Math.min(4 + depth, 6);

  // Build availability map from the currently loaded/merged Pokédex.
  // Use exact full species name including form (e.g. "Raichu Alola")
  const all = (window.__POKEDEX || window.__pokedexData || []);
  const bySpeciesExact = new Map();
  for (const p of all) {
    const fullName = getFullSpeciesName(p).toLowerCase();
    if (!fullName) continue;
    bySpeciesExact.set(fullName, p);
  }
  const current = getFullSpeciesName(base).toLowerCase();

  const items = evos.map(e => {
    const stade = e?.Stage ?? "";
    const species = e?.Species ?? "";
    const form = e?.Form ?? "";
    const fullSpecies = form ? `${species} (${form})` : species;
    const sp = String(fullSpecies).toLowerCase();

    const levelNum = e?.["Minimum Level"];
    const cond = (e?.Condition ?? "").trim();

    let level = "";
    if (typeof levelNum === "number" && !isNaN(levelNum)) {
      level = `Lv ${levelNum} Minimum`;
    }

    // Exact match on full species name (includes regional forms)
    const exists = (sp === current) || bySpeciesExact.has(sp);
    const targetPokemon = bySpeciesExact.get(sp);
    const numForSp = targetPokemon?.Number;

    // Build species label: clickable if exists, plain text with tooltip if not
    let speciesLabel;
    if (exists) {
      const numAttr = (numForSp != null) ? ` data-dex-number="${escapeHtml(String(numForSp))}"` : "";
      speciesLabel =
        `<a href="#" class="fw-semibold js-reference-link" data-dex-species="${escapeHtml(String(fullSpecies))}"${numAttr}>${escapeHtml(fullSpecies)}</a>`;
    } else {
      // Non-clickable with tooltip (Bootstrap-compatible)
      const tip = "Not found in current dataset";
      speciesLabel =
        `<span class="fw-semibold text-decoration-none" data-bs-toggle="tooltip" data-bs-placement="top" title="${tip}">${escapeHtml(fullSpecies)}</span>`;
    }

    const extra =
      `${level ? ` [${escapeHtml(level)}]` : ""}` +
      `${cond ? ` (${escapeHtml(cond)})` : ""}`;

    const label = `${stade} — ${speciesLabel} ${extra}`;

    return `<li class="dex-skill"><span>${label}</span></li>`;
  }).join("");

  return `
    <div class="mt-3">
      <h${h} class="text-muted">Evolution</h${h}>
      <ul class="list-unstyled mb-0">${items}</ul>
    </div>`;
}

function renderBattleOnlyForms(forms, base) {
  if (!forms || typeof forms !== "object") return "";
  const pNum = base?.Number ?? "", pName = base?.Species ?? "Unknown";

  const linkifyAbilities = (val) => {
    if (Array.isArray(val)) {
      return val
        .filter(x => x != null && String(x).trim())
        .map(renderAbilityReference)
        .join(", ");
    }
    if (typeof val === "string" && val.trim()) {
      return renderAbilityReference(val);
    }
    return Array.isArray(val) ? val.join(", ")
      : (typeof val === "object" && val ? Object.keys(val).join(", ")
        : String(val ?? ""));
  };

  return Object.entries(forms).map(([label, f]) => {
    const t = document.createElement("img");
    setupIcon(t, f?.Icon ?? pNum, `${pName} — ${label}`, "full", base);
    const src = t.src;
    const types = wrapTypes(f?.Type || []);

    const line = (k) => {
      const val = f?.[k];
      if (!val) return "";
      const content = (/ability/i.test(k) && !/capabilit/i.test(k))
        ? linkifyAbilities(val)
        : (Array.isArray(val) ? val.join(", ")
          : (typeof val === "object" ? Object.keys(val).join(", ")
            : String(val)));
      return `<div class="small text-muted">${k}: <span class="text-body">${content}</span></div>`;
    };

    const stats = f?.Stats ? Object.entries(f.Stats).map(([k, v]) =>
      `<div class="d-flex justify-content-between small border-bottom"><span class="text-muted">${k}</span><span class="fw-semibold">${v}</span></div>`
    ).join("") : "";

    return `
      <div class="dex-battle-form">
        <div class="d-flex align-items-start gap-3">
          <div class="rounded dark-background p-1"><img class="dex-title-icon" src="${src}"></div>
          <div class="flex-grow-1">
            <div class="d-flex flex-wrap align-items-baseline gap-2">
              <span class="fw-semibold">${label}</span><span class="ms-1">${types}</span>
            </div>
            ${line("Ability")}${line("Adv Ability 1")}${line("Adv Ability 2")}${line("Adv Ability 3")}${line("High Ability")}${line("Capabilities")}
            ${stats ? `<div class="mt-2">${stats}</div>` : ""}
          </div>
        </div>
      </div>`;
  }).join("");
}

function renderTags(tags) {
  if (Array.isArray(tags) && tags.length)
    tags = tags.filter(t => SHOWN_TAGS.has(t));
  return Array.isArray(tags) && tags.length ? `<sup class="smaller text-uppercase text-muted ms-1">${escapeHtml(tags.join(" "))}</sup>` : "";
}

function renderTmTutorMovesComma(arr, title = "TM/Tutor Moves") {
  if (!Array.isArray(arr) || arr.length === 0) return "";
  const parts = arr.map(it => {
    if (typeof it === "string") return `<span class="small text-muted">${escapeHtml(it)}</span>`;
    const raw = it?.Move ?? "";
    const move = raw ? `<a href="#" class="js-reference-link" data-move="${escapeHtml(raw)}">${escapeHtml(raw)}</a>` : "";
    const tagsSup = renderTags(it?.Tags);
    let method = it?.Method || "";
    if (method === "Machine") method = "TM";
    const methodSup = method && method !== "Level-Up" ? `<sup class="smaller text-uppercase text-muted">${escapeHtml(method)}</sup>` : "";
    return `<span>${move}${tagsSup}${CFG.showMethodLabel ? methodSup : ""}</span>`;
  });
  return `<details class="dex-move-group"><summary>${title} <span class="text-muted">(${arr.length})</span></summary><ul class="dex-move-list mt-2">${parts.map(part => `<li>${part}</li>`).join("")}</ul></details>`;
}

function renderLevelUpMoves(moves) {
  if (!Array.isArray(moves) || !moves.length) return "";
  return `
      <ul class="list-unstyled mb-0">
        ${moves.map(m => {
    const tagsSup = renderTags(m?.Tags);
    const nameHtml = `<a href="#" class="js-reference-link" data-move="${escapeHtml(m.Move)}">${escapeHtml(m.Move)}</a>`;
    return `<li class="d-flex align-items-center mb-1">
            <span class="text-muted" style="width:50px;">Lv.${m.Level}</span>
            <span class="fw-semibold flex-grow-1">${nameHtml}${tagsSup}</span>
            ${wrapTypes([m.Type])}
          </li>`;
  }).join("")}
      </ul>`;
}

function renderObject(obj, depth = 0) {
  const leftSections = new Set(["Base Stats", "Basic Information", "Evolution", "Other Information", "Battle-Only Forms", "Confined"]);
  if (obj == null) return "";

  if (Array.isArray(obj)) {
    if (!obj.length) return "";
    const items = obj.map(v => {
      if (typeof v === "object") {
        const inner = renderObject(v, depth + 1);
        return inner.trim() ? `<li>${inner}</li>` : "";
      }
      return `<li>${escapeHtml(String(v))}</li>`;
    }).filter(Boolean);
    return items.length ? `<ul>${items.join("")}</ul>` : "";
  }

  if (typeof obj === "object") {
    if (depth === 0) {
      let col1 = "", col2 = "", notes = "", otherInformation = "";
      for (const [k, v0] of Object.entries(obj)) {
        if (["Species", "Number", "Icon", "Legendary", "Form"].includes(k)) continue;

        let v = v0;
        if (k === "Basic Information") v = transformBasicInformation({ ...(v || {}) });

        if (k === "Basic Information" && v && typeof v === "object") {
          col1 += renderBasicInformation(v, depth);
          continue;
        }
        // Base Stats
        if (k === "Base Stats" && v && typeof v === "object") {
          const block = renderBaseStats(v, depth);
          (leftSections.has(k) ? (col1 += block) : (col2 += block));
          continue;
        }
        // Evolution
        if (k === "Evolution" && Array.isArray(v)) {
          const block = renderEvolutionList(v, obj, depth);
          (leftSections.has(k) ? (col1 += block) : (col2 += block));
          continue;
        }
        // Capabilities
        if (k === "Capabilities" && v) {
          const block = renderCapabilities(v, depth);
          if (block.trim()) (leftSections.has(k) ? (col1 += block) : (col2 += block));
          continue;
        }
        // Skills
        if (k === "Skills" && v && typeof v === "object") {
          const block = renderSkills(v, depth);
          (leftSections.has(k) ? (col1 += block) : (col2 += block));
          continue;
        }
        // Moves
        if (k === "Moves" && v) {
          let blocks = "";
          if (v["Level Up Move List"]) {
            blocks += `<details class="dex-move-group" open><summary>Level-Up Moves <span class="text-muted">(${v["Level Up Move List"].length})</span></summary><div class="mt-2">${renderLevelUpMoves(v["Level Up Move List"])}</div></details>`;
          }
          blocks += renderTmTutorMovesComma(v["TM/HM Move List"], "TM/HM Moves");
          blocks += renderTmTutorMovesComma(v["Egg Move List"], "Egg Moves");
          blocks += renderTmTutorMovesComma(v["Tutor Move List"], "Tutor Moves");
          blocks += renderTmTutorMovesComma(v["TM/Tutor Moves List"]);
          if (blocks.trim()) {
            const h = Math.min(4 + depth, 6);
            const card = `<section class="mt-3"><h${h} class="text-muted">Moves</h${h}><div class="dex-moves">${blocks}</div></section>`;
            (leftSections.has(k) ? (col1 += card) : (col2 += card));
          }
          continue;
        }
        // Battle-Only Forms
        if (k === "Battle-Only Forms" && v && typeof v === "object") {
          const html = renderBattleOnlyForms(v, obj);
          if (html.trim()) {
            const h = Math.min(4 + depth, 6);
            const card = `<section class="mt-3"><h${h} class="text-muted">Battle-Only Forms</h${h}>${html}</section>`;
            (leftSections.has(k) ? (col1 += card) : (col2 += card));
          }
          continue;
        }

        // generic object/scalar
        let block = "";
        if (typeof v === "object" && v !== null) {
          const inner = renderObject(v, depth + 1);
          if (!inner.trim()) continue;
          const h = Math.min(4 + depth, 6);
          if (k === "Other Information") {
            otherInformation = `<details class="dex-secondary mt-3"><summary class="text-muted">${k}</summary><div class="dex-secondary-content">${inner}</div></details>`;
            continue;
          }
          block = k === "Basic Information"
              ? `<section class="mt-3"><h${h} class="text-muted">${k}</h${h}>${inner}</section>`
              : `<div class="mt-3"><h${h} class="text-muted">${k}</h${h}><div class="card accent"><div class="card-body">${inner}</div></div></div>`;
        } else {
          if (v == null || v === "") continue;
          notes += `<section class="dex-note mt-3"><h4 class="text-muted">${escapeHtml(k)}</h4><div>${v}</div></section>`;
          continue;
        }
        (leftSections.has(k) ? (col1 += block) : (col2 += block));
      }
      const hasAny = (col1.trim() || col2.trim() || otherInformation.trim() || notes.trim());
      return hasAny ? `<div class="row"><div class="col-md-6">${col1}${otherInformation}${notes}</div><div class="col-md-6">${col2}</div></div>` : "";
    }

    // nested
    let html = "";
    for (const [k, v] of Object.entries(obj)) {
      if (Array.isArray(v) && v.length === 0) continue;
      if (v && typeof v === "object" && !Array.isArray(v) && Object.keys(v).length === 0) continue;
      if (Array.isArray(v) && ["Diet", "Habitat", "Egg Groups"].includes(k)) {
        const content = v.map(escapeHtml).join(k === "Egg Groups" ? " / " : ", ");
        html += `<div class="row border-bottom py-1"><div class="col-4 fw-semibold">${k}</div><div class="col-8">${content}</div></div>`;
        continue;
      }
      if (typeof v === "object" && v !== null) {
        const inner = renderObject(v, depth + 1);
        if (!inner.trim()) continue;
        const h = Math.min(4 + depth, 6);
        html += k === "Size Information"
          ? `<section class="mt-3 dex-size-information"><h${h} class="text-muted">${k}</h${h}>${inner}</section>`
          : `<div class="mt-3"><h${h} class="text-muted">${k}</h${h}><div class="card accent"><div class="card-body">${inner}</div></div></div>`;
      } else {
        html += `<div class="row border-bottom py-1"><div class="col-4 fw-semibold">${k}</div><div class="col-8">${v}</div></div>`;
      }
    }
    return html;
  }
  return escapeHtml(String(obj));
}

// Capabilities parsing + render (unchanged logic, cleaned)
function parseCapabilities(raw) {
  const rated = [], simple = [];
  const pushPair = (k, v) => {
    const key = String(k).trim();
    if (!key) return;
    let value = v;
    if (typeof value === "string") {
      const s = value.trim();
      if (s.includes("/")) value = s;
      else {
        const n = Number(s);
        value = Number.isNaN(n) ? s : n;
      }
    }
    if (typeof value === "number" || (typeof value === "string" && value)) rated.push({ key, value });
    else simple.push(key);
  };
  const fromString = (s) => {
    const str = String(s).trim();
    if (!str) return;
    const m = str.match(/^(.+?)\s+(-?\d+(?:\.\d+)?(?:\/\d+(?:\.\d+)?)?)\s*$/);
    if (m) pushPair(m[1], m[2]);
    else simple.push(str);
  };
  if (Array.isArray(raw)) {
    raw.forEach(item => {
      if (item == null) return;
      if (typeof item === "string") fromString(item);
      else if (typeof item === "object") Object.entries(item).forEach(([k, v]) => pushPair(k, v));
      else fromString(item);
    });
  } else if (typeof raw === "object" && raw) {
    Object.entries(raw).forEach(([k, v]) => {
      if (Array.isArray(v)) v.forEach(x => (typeof x === "string" ? fromString(`${k} ${x}`) : pushPair(k, x)));
      else if (typeof v === "string") fromString(`${k} ${v}`);
      else pushPair(k, v);
    });
  } else if (raw != null) fromString(raw);
  return { rated, simple };
}

function renderCapabilities(raw, depth = 0) {
  const parsed = parseCapabilities(raw);
  if (!parsed.rated.length && !parsed.simple.length) return "";
  const h = Math.min(4 + depth, 6);

  const rated = parsed.rated.map(({ key, value }) => `
    <li class="dex-skill">
      <a href="#" class="js-reference-link" data-capability="${escapeHtml(key)}">${escapeHtml(key)}</a>
      <strong>${escapeHtml(String(value))}</strong>
    </li>`).join("");
  const simple = parsed.simple.map(key => `
    <li class="dex-skill">
      <a href="#" class="js-reference-link" data-capability="${escapeHtml(key)}">${escapeHtml(key)}</a>
    </li>`).join("");

  return `<div class="mt-3">
    <h${h} class="text-muted">Capabilities</h${h}>
    <ul class="dex-skills">${rated}${simple}</ul>
  </div>`;
}


// =========================
// Sidebar
// =========================

function buildTypeSidebar(all, onChange) {
  const sidebar = $("#sidebar");
  if (!sidebar) return;

  // Inject compact CSS once
  (function ensureTypePillCSS() {
    if (document.getElementById("dex-typepill-style")) return;
    const s = document.createElement("style");
    s.id = "dex-typepill-style";
    s.textContent = `
        [data-role="type-filters"] #type-badges{display:flex;flex-wrap:wrap;gap:.25rem .25rem;margin-bottom:.25rem}
        [data-role="type-filters"] #habitat-badges{display:flex;flex-wrap:wrap;gap:.25rem .25rem;margin-bottom:.25rem}
        .type-pill{padding:.15rem .4rem;font-size:.75rem;line-height:1;border-radius:9999px;border:1px solid rgba(255,255,255,.15);opacity:.95}
        .type-pill.active{outline:1px solid rgba(255,255,255,.25);opacity:1}
        #habitat-badges .type-pill.active{background-color:var(--bs-primary);border-color:var(--bs-primary);color:white}
        [data-role="type-filters"] .btn-group.btn-group-sm .btn{padding:.15rem .35rem;font-size:.75rem}
        [data-role="type-filters"] .form-label{margin-bottom:.25rem}
        [data-role="type-filters"] button[data-stage].active{background-color:var(--bs-primary);border-color:var(--bs-primary);color:white}
      `;
    document.head.appendChild(s);
  })();

  let typesBox = sidebar.querySelector('[data-role="type-filters"]');
  const types = collectTypes(all);
  const habitats = collectHabitats(all);

  if (!typesBox) {
    typesBox = document.createElement("div");
    typesBox.setAttribute("data-role", "type-filters");

    typesBox.innerHTML = `
        <label class="form-label mt-2 d-flex align-items-center justify-content-between">
          <span>Types</span>
          <div class="btn-group btn-group-sm" role="group" aria-label="Type matching mode">
            <input type="radio" class="btn-check" name="type-mode" id="type-mode-any">
            <label class="btn btn-outline-primary" for="type-mode-any" title="Match any of the selected types">ANY</label>
            <input type="radio" class="btn-check" name="type-mode" id="type-mode-all">
            <label class="btn btn-outline-primary" for="type-mode-all" title="Must include all selected types">ALL</label>
          </div>
        </label>

        <div class="mb-2 d-flex gap-1 flex-wrap" id="type-badges"></div>

        <div class="mt-2">
          <label class="form-label mb-1">Habitat</label>
          <div id="habitat-badges-wrap"></div>
        </div>

        <div class="mt-2">
          <label class="form-label mb-1">Learns move</label>
          <input id="filter-move" class="form-control form-control-sm" placeholder="eg: Thunderbolt or *bolt">
        </div>

        <div class="mt-2">
          <label class="form-label mb-1">Has ability</label>
          <input id="filter-ability" class="form-control form-control-sm" placeholder="eg: Intimidate or *date">
        </div>
        
        <div class="mt-2">
          <label class="form-label mb-1">Has capability</label>
          <input id="filter-capability" class="form-control form-control-sm" placeholder="eg: Underdog, under* or Mountable*">
        </div>

        <div class="mt-2">
          <label class="form-label mb-1">Evolution stage</label>
          <div class="d-grid gap-1" id="evolution-stage-filters" style="grid-template-columns: 1fr 1fr;">
            <button type="button" class="btn btn-sm btn-outline-secondary" data-stage="1" data-selected="0" aria-pressed="false">Stage 1</button>
            <button type="button" class="btn btn-sm btn-outline-secondary" data-stage="2" data-selected="0" aria-pressed="false">Stage 2</button>
            <button type="button" class="btn btn-sm btn-outline-secondary" data-stage="3" data-selected="0" aria-pressed="false">Stage 3</button>
            <button type="button" class="btn btn-sm btn-outline-secondary" data-stage="final" data-selected="0" aria-pressed="false">Final Stage</button>
          </div>
        </div>

            `;

    const srcMenu = sidebar.querySelector('[data-role="source-menu"]');
    if (srcMenu) srcMenu.insertAdjacentElement("afterend", typesBox);
    else sidebar.prepend(typesBox);

    // Delegated once — use indirection so subsequent buildTypeSidebar calls can update the callback
    const callOnChange = () => typesBox._onChange?.();

    typesBox.addEventListener("change", (ev) => {
      const el = ev.target;
      if (!(el instanceof HTMLInputElement)) return;
      if (el.name === "type-mode") {
        TYPE_MATCH_MODE = el.id.endsWith("all") ? "all" : "any";
        callOnChange();
      }
    });
    typesBox.querySelector("#filter-move")?.addEventListener("input", debounce(callOnChange, 150));
    typesBox.querySelector("#filter-ability")?.addEventListener("input", debounce(callOnChange, 150));
    typesBox.querySelector("#filter-capability")?.addEventListener("input", debounce(callOnChange, 150));

    const stageContainer = typesBox.querySelector("#evolution-stage-filters");
    if (stageContainer) {
      stageContainer.addEventListener("click", (ev) => {
        const btn = ev.target;
        if (!(btn instanceof HTMLButtonElement) || !btn.hasAttribute("data-stage")) return;

        const stage = btn.getAttribute("data-stage");
        const isSelected = btn.getAttribute("data-selected") === "1";
        btn.setAttribute("aria-pressed", String(!isSelected));

        if (isSelected) {
          SELECTED_EVOLUTION_STAGES.delete(stage);
          btn.setAttribute("data-selected", "0");
          btn.classList.remove("active");
        } else {
          SELECTED_EVOLUTION_STAGES.add(stage);
          btn.setAttribute("data-selected", "1");
          btn.classList.add("active");
        }
        callOnChange();
      });
    }
    document.addEventListener("ptu-clear-search-filters", () => {
      typesBox.querySelectorAll("button[data-type], button[data-habitat], button[data-stage]").forEach(b => { b.setAttribute("data-selected", "0"); b.setAttribute("aria-pressed", "false"); b.classList.remove("active"); });
      SELECTED_EVOLUTION_STAGES.clear();
      TYPE_MATCH_MODE = 'any';
      const anyRadio = typesBox.querySelector("#type-mode-any");
      if (anyRadio) anyRadio.checked = true;
      const moveInp = typesBox.querySelector("#filter-move");
      const abilInp = typesBox.querySelector("#filter-ability");
      const capaInp = typesBox.querySelector("#filter-capability");
      if (moveInp) moveInp.value = "";
      if (abilInp) abilInp.value = "";
      if (capaInp) capaInp.value = "";
      callOnChange();
    });
  }

  // Always update the stored onChange so the indirected listeners use the latest dataset
  typesBox._onChange = onChange;

  // Always refresh inline badges without duplicating the section
  const badgeWrap = typesBox.querySelector("#type-badges");
  badgeWrap.innerHTML = ""; // On nettoie au cas où

  buildPillSection(badgeWrap, "type-badges", types, {
    attr: "data-type",
    onChange
  });

  const habitatWrap = typesBox.querySelector("#habitat-badges-wrap");
  habitatWrap.innerHTML = "";
  buildPillSection(habitatWrap, "habitat-badges", habitats, {
    attr: "data-habitat",
    onChange,
    useTypeClass: false
  });

  // Sync radios
  const anyRadio = typesBox.querySelector("#type-mode-any");
  const allRadio = typesBox.querySelector("#type-mode-all");
  if (anyRadio && allRadio) {
    anyRadio.checked = TYPE_MATCH_MODE === 'any';
    allRadio.checked = TYPE_MATCH_MODE === 'all';
  }
}


document.addEventListener('change', (ev) => {
  const t = ev.target;
  if (!(t instanceof Element)) return;
  if (t.matches('input[name="type-mode"]')) {
    window.TYPE_MATCH_MODE = t.id.endsWith('all') ? 'all' : 'any';
    // Re-render with the new mode — always use the currently loaded dataset
    try {
      const all = window.__POKEDEX || window.__pokedexData || [];
      renderGrid(filterRows(all));
    } catch { }
  }
}, true);

function activeTypes() {
  return getSelectedPills(
    document,
    "type-badges",
    "data-type"
  );
}

function activeHabitats() {
  return getSelectedPills(
    document,
    "habitat-badges",
    "data-habitat"
  );
}

function valueMatchesMatcher(value, matcher) {
  if (value == null) return false;

  if (["string", "number", "boolean"].includes(typeof value)) {
    const text = String(value);
    return matcher(text) || text.split(",").some(part => matcher(part));
  }

  if (Array.isArray(value)) {
    return value.some(item => valueMatchesMatcher(item, matcher));
  }

  if (typeof value === "object") {
    return Object.entries(value).some(([key, nestedValue]) =>
      matcher(key) || valueMatchesMatcher(nestedValue, matcher)
    );
  }

  return false;
}

function pokemonHasCapability(p, queryRaw) {
  const matcher = __makeWildcardMatcher(queryRaw);
  if (!p) return matcher("");

  return [
    p["Capabilities"],
    p.capabilities,
    p.otherCapabilities,
    p["Basic Information"]?.Capabilities,
    p["Basic Information"]?.capabilities,
    p["Basic Information"]?.otherCapabilities,
  ].some(value => valueMatchesMatcher(value, matcher));
}

function pokemonHasAbility(p, queryRaw) {
  const matcher = __makeWildcardMatcher(queryRaw);
  if (!p) return matcher("");

  const candidates = [
    p["Basic Information"]?.Abilities,
    p.abilityLearnset,
    p.basicAbilities,
    p.advancedAbilities,
    p.highAbilities,
  ];

  const info = p["Basic Information"];
  if (info) {
    for (const [key, value] of Object.entries(info)) {
      if (/ability/i.test(key)) candidates.push(value);
    }
  }

  return candidates.some(value => valueMatchesMatcher(value, matcher));
}


function pokemonLearnsMove(p, queryRaw) {
  const matcher = __makeWildcardMatcher(queryRaw);
  if (!p || !p.Moves) return matcher("");

  const mv = p.Moves;
  const lists = [
    ...(Array.isArray(mv["Level Up Move List"]) ? mv["Level Up Move List"] : []),
    ...(Array.isArray(mv["TM/HM Move List"]) ? mv["TM/HM Move List"] : []),
    ...(Array.isArray(mv["Egg Move List"]) ? mv["Egg Move List"] : []),
    ...(Array.isArray(mv["Tutor Move List"]) ? mv["Tutor Move List"] : []),
    ...(Array.isArray(mv["TM/Tutor Moves List"]) ? mv["TM/Tutor Moves List"] : []),
  ];
  for (const it of lists) {
    const name = (typeof it === "string") ? it : (it?.Move || it?.Name || "");
    if (matcher(name)) return true;
  }
  return false;
}

function getPokemonEvolutionStage(p) {
  if (!p || !Array.isArray(p.Evolution)) return null;
  const species = p.Species || "";
  const stages = p.Evolution;
  for (const stage of stages) {
    if (stage.Species === species) {
      return stage.Stage || null;
    }
  }
  return null;
}

function getPokemonIsLastEvolution(p) {
  if (!p || !Array.isArray(p.Evolution)) return false;
  const stages = p.Evolution;
  if (stages.length === 0) return false;
  const lastStage = stages[stages.length - 1].Stage;
  const currentStage = getPokemonEvolutionStage(p);
  return currentStage === lastStage;
}

function pokemonMatchesEvolutionStages(p, selectedStages) {
  if (!selectedStages || selectedStages.size === 0) return true;

  const current = getPokemonEvolutionStage(p);
  if (current === null) return true; // Include if no evolution data

  if (selectedStages.has("final")) {
    if (getPokemonIsLastEvolution(p)) return true;
  }

  if (selectedStages.has(String(current))) return true;

  return false;
}


function filterRows(rows) {
  const qRaw = ($("#dex-search")?.value || "").trim().toLowerCase();
  const types = activeTypes();
  const habitats = activeHabitats();
  const moveQ = ($("#filter-move")?.value || "").trim().toLowerCase();
  const abilQ = ($("#filter-ability")?.value || "").trim().toLowerCase();
  const capaQ = ($("#filter-capability")?.value || "").trim().toLowerCase();

  const out = rows.filter(p => {
    const name = (p.Species || "").toLowerCase();
    if (qRaw && !matchesSearch(qRaw, name)) {
      const num = String(p.Number || "");
      if (!num.includes(qRaw)) return false;
    }
    if (moveQ && !pokemonLearnsMove(p, moveQ)) return false;
    if (abilQ && !pokemonHasAbility(p, abilQ)) return false;
    if (capaQ && !pokemonHasCapability(p, capaQ)) return false;
    if (!pokemonMatchesEvolutionStages(p, SELECTED_EVOLUTION_STAGES)) return false;
    if (habitats.length) {
      const pHabitats = pokemonHabitats(p);
      if (!habitats.some(habitat => pHabitats.includes(habitat))) return false;
    }

    if (types.length) {
      const pTypes = speciesTypes(p);
      if (currentTypeMatchMode() === 'all') {
        for (const t of types) if (!pTypes.includes(t)) return false;
      } else {
        let ok = false;
        for (const t of types) if (pTypes.includes(t)) { ok = true; break; }
        if (!ok) return false;
      }
    }
    return true;
  }).sort((a, b) => (qRaw ? searchRank(qRaw, a.Species, a.Number) - searchRank(qRaw, b.Species, b.Number) : 0) || (a.Number || 0) - (b.Number || 0));

  document.getElementById("search-result-count")?.replaceChildren(`${out.length} results`);

  return out;
}


function wireSearch(all) {
  const inp = $("#dex-search");
  if (inp) inp.addEventListener("input", debounce(() => {
    renderGrid(filterRows(window.__POKEDEX || all));
  }, 120));
}

// =========================
// Source menu / presets
// =========================
function buildSourceMenu(onChange) {
  const sb = $("#sidebar");
  if (!sb) return;

  const wrap = document.createElement("div");
  wrap.className = "mb-3 d-flex flex-column gap-2";
  wrap.setAttribute("data-role", "source-menu");
  wrap.innerHTML = `
      <div class="d-flex align-items-center gap-1">
        <button type="button"
                id="btn-pokesheets"
                class="btn btn-outline-primary"
                style="font-size:.75rem; padding:.1rem .4rem;">
          Pokésheets
        </button>
        <button type="button"
                id="btn-ptugen"
                class="btn btn-outline-primary"
                style="font-size:.75rem; padding:.1rem .4rem;">
          PTU-Gen
        </button>
        <button type="button" 
                id="btn-readme"
                class="btn btn-primary"
                style="font-size:.75rem; padding:.1rem .25rem; min-width:unset; width:auto;">
          Readme
        </button>
      </div>
      <div class="d-flex align-items-center justify-content-between">
        <label class="form-label mb-0">Dataset</label>
      </div>
      <div class="d-grid gap-1 w-100 mb-2" style="grid-template-columns: 1fr 1fr;" role="group" aria-label="Dataset presets">
        ${["Core", "Community", "Homebrew", "FanDex"].map(p => `
          <input type="radio" class="btn-check" name="preset" id="preset-${p.toLowerCase()}" ${selectedPreset === p ? "checked" : ""}>
          <label class="btn btn-outline-primary d-flex justify-content-center align-items-center" for="preset-${p.toLowerCase()}">${p}</label>
        `).join("")}
      </div>
      <div id="fandex-base-box" class="border rounded p-2 small mb-2" style="display: none;">
        <div class="fw-semibold mb-1">Base Dataset</div>
        <div id="fandex-base-radios" class="d-flex flex-wrap gap-1">
          ${["Core", "Community", "Homebrew"].map(base => `
            <div class="form-check form-check-inline">
              <input class="form-check-input" type="radio" name="fandex-base" id="fandex-base-${base.toLowerCase()}" value="${base}" ${selectedFanDexBase === base ? "checked" : ""}>
              <label class="form-check-label" for="fandex-base-${base.toLowerCase()}">${base}</label>
            </div>
          `).join("")}
        </div>
      </div>
      <div id="preset-files-box" class="border rounded p-2 small">
        <div class="fw-semibold mb-1">Included Pokédex</div>
        <div id="preset-files-list"></div>
      </div>`;


  sb.querySelector('[data-role="source-menu"]')?.remove();
  sb.prepend(wrap);

  async function openMechanicsModal(fandexLabel) {
    const mechanicsFile = FANDEX_MECHANICS_FILES[fandexLabel];
    if (!mechanicsFile) {
      console.error(`No mechanics file found for ${fandexLabel}`);
      return;
    }

    const modalTitle = $("#mechanicsModalLabel");
    const modalBody = $("#mechanicsModalBody");

    if (modalTitle) {
      modalTitle.textContent = `${fandexLabel} — Special Mechanics`;
    }

    if (modalBody) {
      modalBody.innerHTML = '<p class="text-muted">Loading...</p>';
    }

    try {
      const url = `${MECHANICS_BASE}/${mechanicsFile}`;
      const response = await fetch(url);
      if (!response.ok) throw new Error(`HTTP ${response.status}`);
      const html = await response.text();

      if (modalBody) {
        modalBody.innerHTML = html;
      }

      // Open the modal
      const modalEl = $("#mechanicsModal");
      if (modalEl) {
        const modal = bootstrap.Modal.getOrCreateInstance(modalEl);
        modal.show();
      }
    } catch (error) {
      console.error(`Failed to load mechanics for ${fandexLabel}:`, error);
      if (modalBody) {
        modalBody.innerHTML = `<div class="alert alert-warning">Failed to load mechanics file for ${fandexLabel}.</div>`;
      }
    }
  }

  function renderPresetFiles() {
    const box = wrap.querySelector("#preset-files-list");
    const fandexBaseBox = wrap.querySelector("#fandex-base-box");

    // Show/hide the "Base Dataset" box for FanDex
    if (fandexBaseBox) {
      fandexBaseBox.style.display = selectedPreset === "FanDex" ? "block" : "none";
    }

    const lbls = PRESETS[selectedPreset] || [];
    const isFanDex = selectedPreset === "FanDex";

    // For FanDex, no checkbox checked by default
    const defaultChecked = selectedPreset === "FanDex" ? false : (selectedLabels.size === 0 || selectedLabels.has);

    box.innerHTML = lbls.map(lbl => {
      const id = `pdx-file-${lbl.replace(/[^a-z0-9]+/gi, "-")}`;
      const checked = selectedPreset === "FanDex"
        ? (selectedLabels.has(lbl) ? "checked" : "")
        : ((selectedLabels.size === 0 || selectedLabels.has(lbl)) ? "checked" : "");

      // Check if this FanDex has a mechanics file
      const hasMechanics = isFanDex && FANDEX_MECHANICS_FILES[lbl];
      const mechanicsBtn = hasMechanics
        ? `<button class="btn btn-sm btn-outline-info ms-1" data-mechanics-fandex="${lbl}" title="View ${lbl} Mechanics" style="padding: 0.1rem 0.4rem; font-size: 0.75rem;">📖</button>`
        : "";

      // Check if this FanDex has a source URL
      const hasSource = isFanDex && FANDEX_SOURCE_URLS[lbl];
      const sourceBtn = hasSource
        ? `<a href="${FANDEX_SOURCE_URLS[lbl]}" target="_blank" rel="noopener noreferrer" class="btn btn-sm btn-outline-secondary ms-1" title="View ${lbl} Source" style="padding: 0.1rem 0.4rem; font-size: 0.75rem;">🔗</a>`
        : "";

      return `<div class="form-check d-flex align-items-center">
          <input class="form-check-input" type="checkbox" id="${id}" data-label="${lbl}" ${checked}>
          <label class="form-check-label flex-grow-1" for="${id}">${lbl}</label>
          ${mechanicsBtn}${sourceBtn}
        </div>`;
    }).join("");

    box.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      cb.addEventListener("change", () => {
        selectedLabels.clear();
        box.querySelectorAll('input[type="checkbox"]:checked').forEach(c => selectedLabels.add(c.getAttribute("data-label")));
        reload();
      });
    });

    // Add event listeners for mechanics buttons
    box.querySelectorAll('[data-mechanics-fandex]').forEach(btn => {
      btn.addEventListener("click", async (e) => {
        e.preventDefault();
        e.stopPropagation();
        const fandexLabel = btn.getAttribute("data-mechanics-fandex");
        await openMechanicsModal(fandexLabel);
      });
    });
  }

  async function reload() {
    try {
      clearPokedexCaches();
      const data = await loadPokedex();
      window.__POKEDEX = data;
      window.__pokedexData = data;
      buildTypeSidebar(data, () => {
        savePokedexState("", activeTypes(), activeHabitats(), currentTypeMatchMode());
        renderGrid(filterRows(data));
      });
      renderGrid(filterRows(data));
    } catch (e) {
      console.error(e);
      $("#dex-grid").innerHTML = `<div class="alert alert-warning">Aucune donnée pour le preset « ${selectedPreset} ».</div>`;
    }
    onChange?.();
  }

  wrap.querySelector("#btn-readme")?.addEventListener("click", () => {
    bootstrap.Modal.getOrCreateInstance($("#readmeModal")).show();
  });

  // Open Pokésheets modal (Homebrew only)
  wrap.querySelector("#btn-pokesheets")?.addEventListener("click", () => {
    bootstrap.Modal.getOrCreateInstance($("#pokesheetsModal")).show();
    // clear any previous feedback
    const fb = $("#pokesheets-feedback");
    if (fb) fb.textContent = "";
  });

  wrap.querySelector("#btn-ptugen")?.addEventListener("click", () => {
    window.open("https://ptu-gen.sewef.workers.dev", "_blank", "noopener,noreferrer");
  });

  // single handler for radios
  wrap.addEventListener("change", (ev) => {
    const tgt = ev.target;
    if (!(tgt instanceof HTMLInputElement)) return;

    // Handle main preset radios
    if (tgt.name === "preset" && tgt.checked) {
      const id = tgt.id;
      if (id.endsWith("core")) selectedPreset = "Core";
      else if (id.endsWith("community")) selectedPreset = "Community";
      else if (id.endsWith("homebrew")) selectedPreset = "Homebrew";
      else if (id.endsWith("fandex")) selectedPreset = "FanDex";

      // For FanDex, don't select anything by default
      if (selectedPreset === "FanDex") {
        selectedLabels.clear();
      } else {
        selectedLabels = new Set(PRESETS[selectedPreset] || []);
      }
      renderPresetFiles();
      reload();
    }

    // Handle Base Dataset radios for FanDex
    if (tgt.name === "fandex-base" && tgt.checked) {
      selectedFanDexBase = tgt.value;
      clearPokedexCaches();
      reload();
    }
  });


  renderPresetFiles();
}

// =========================
// Open detail modal
// =========================
function openDetail(p) {
  const body = $("#dexModalBody");
  const title = $("#dexModalLabel");
  const num = pad3(p.Number ?? "0");
  const species = p.Species || "Unknown";
  const displayName = getFullSpeciesName(p) || species;
  const rawTypes = p?.["Basic Information"]?.Type;
  const renderHeaderForms = forms => Object.entries(forms).map(([form, types]) =>
    `<div class="dex-form-type"><span class="dex-form-type-name">${escapeHtml(form)}</span><span>${wrapTypes(types)}</span></div>`
  ).join("");
  const typesHTML = Array.isArray(rawTypes) && rawTypes.some(type => type && typeof type === "object")
    ? rawTypes.map(type => typeof type === "string" ? wrapTypes([type]) : renderHeaderForms(type)).join("")
    : rawTypes && typeof rawTypes === "object" && !Array.isArray(rawTypes)
      ? renderHeaderForms(rawTypes)
      : wrapTypes(extractTypes(p));

  title.innerHTML = `
      <div class="d-flex align-items-start gap-3 w-100">
        <img id="dexModalIcon" class="dex-title-icon rounded dark-background p-1" width="64" height="64" alt="${displayName}">
        <div class="flex-grow-1">
          <div class="d-flex flex-wrap align-items-baseline gap-2">
            <span class="h5 mb-0">#${num} — ${displayName}</span>
          </div>
          <div class="dex-title-types mt-1">${typesHTML}</div>
        </div>
      </div>`;

  const safe = (typeof structuredClone === "function") ? structuredClone(p) : JSON.parse(JSON.stringify(p));
  body.innerHTML = renderObject(safe);

  const img = $("#dexModalIcon");
  if (img) setupIcon(img, p.Icon || p.Number, displayName, "full", p);

  const inst = getDexModalInstance();
  if (inst && !isDexModalShown()) inst.show();
  else if (inst) inst.handleUpdate();
}

async function openModalBySpecies(speciesName) {
  const data = await loadPokedex();
  const found = data.find(p => (p.Species || "").toLowerCase() === String(speciesName || "").toLowerCase());
  if (found) openDetail(found);
  else alert(`Aucun Pokémon trouvé avec le nom "${speciesName}"`);
}



export async function loadPokedexPage() {
  // Initialisation des presets
  selectedLabels = new Set(PRESETS[selectedPreset] || []);

  // Construit le menu source + écouteurs
  buildSourceMenu();

  // Charge le pokédex
  const data = await loadPokedex();
  window.__POKEDEX = data;
  window.__pokedexData = data;

  // Fonction globale : open by species (now handles forms like "Raichu Alola")
  window.openModalBySpecies = (speciesName) => {
    const searchName = String(speciesName || "").toLowerCase();
    const found = (window.__POKEDEX || []).find(
      p => getFullSpeciesName(p).toLowerCase() === searchName
    );
    if (found) openDetail(found);
  };

  // Paramètre ?species=xxx dans l’URL
  const params = new URLSearchParams(window.location.search);
  const s = params.get("species");
  if (s) openModalBySpecies(s);

  // Build filtres + grille
  buildTypeSidebar(data, () => {
    savePokedexState("", activeTypes(), activeHabitats(), currentTypeMatchMode());
    renderGrid(filterRows(data));
  });

  // Restaurer l'état depuis le hash après que les filtres soient construits
  const state = loadPokedexState();
  const searchInput = $("#dex-search");
  const initialSearch = applyInitialSearchParam(searchInput);
  if (initialSearch === null && state.query && searchInput) searchInput.value = state.query;
  if (state.typeStr) {
    const types = state.typeStr.split(",").filter(t => t);
    types.forEach(t => {
      const button = [...document.querySelectorAll("#type-badges button[data-type]")].find(candidate => candidate.getAttribute("data-type") === t);
      if (button) { button.setAttribute("data-selected", "1"); button.setAttribute("aria-pressed", "true"); button.classList.add("active"); }
    });
  }
  if (state.habitatStr) {
    const habitats = state.habitatStr.split(",").filter(Boolean);
    habitats.forEach(habitat => {
      const button = Array.from(document.querySelectorAll("#habitat-badges button[data-habitat]"))
        .find(candidate => candidate.getAttribute("data-habitat") === habitat);
      if (button) {
        button.setAttribute("data-selected", "1");
        button.setAttribute("aria-pressed", "true");
        button.classList.add("active");
      }
    });
  }
  if (state.mode && state.mode !== "any") {
    const modeRadio = document.querySelector(`#type-mode-${state.mode}`);
    if (modeRadio) modeRadio.checked = true;
    TYPE_MATCH_MODE = state.mode;
  }
  const hashState = getHashParams();
  for (const field of ["move", "ability", "capability"]) {
    const input = document.getElementById(`filter-${field}`);
    if (input) input.value = hashState.get(field) || "";
  }
  SELECTED_EVOLUTION_STAGES = new Set((hashState.get("stages") || "").split(",").filter(Boolean));
  document.querySelectorAll("#evolution-stage-filters button[data-stage]").forEach(button => {
    const selected = SELECTED_EVOLUTION_STAGES.has(button.getAttribute("data-stage"));
    button.setAttribute("data-selected", selected ? "1" : "0");
    button.setAttribute("aria-pressed", String(selected));
    button.classList.toggle("active", selected);
  });

  window.addEventListener("popstate", () => {
    const restored = loadPokedexState();
    for (const [selector, attribute, values] of [
      ["#type-badges button[data-type]", "data-type", restored.typeStr],
      ["#habitat-badges button[data-habitat]", "data-habitat", restored.habitatStr]
    ]) {
      const selected = new Set(values.split(",").filter(Boolean));
      document.querySelectorAll(selector).forEach(button => {
        const active = selected.has(button.getAttribute(attribute));
        button.setAttribute("data-selected", active ? "1" : "0");
        button.setAttribute("aria-pressed", String(active));
        button.classList.toggle("active", active);
      });
    }
    TYPE_MATCH_MODE = restored.mode;
    const mode = document.querySelector(`#type-mode-${restored.mode}`);
    if (mode) mode.checked = true;
    const params = getHashParams();
    for (const field of ["move", "ability", "capability"]) {
      const input = document.getElementById(`filter-${field}`);
      if (input) input.value = params.get(field) || "";
    }
    SELECTED_EVOLUTION_STAGES = new Set((params.get("stages") || "").split(",").filter(Boolean));
    document.querySelectorAll("#evolution-stage-filters button[data-stage]").forEach(button => {
      const active = SELECTED_EVOLUTION_STAGES.has(button.getAttribute("data-stage"));
      button.setAttribute("data-selected", active ? "1" : "0");
      button.setAttribute("aria-pressed", String(active));
      button.classList.toggle("active", active);
    });
    renderGrid(filterRows(window.__POKEDEX || data));
  });

  wireSearch(data);
  renderGrid(filterRows(data));
}

// Backdrop/padding-right fix on hide (avoids layout shift on grid)
document.addEventListener("DOMContentLoaded", () => {
  const modalEl = $("#dexModal");
  if (!modalEl) return;
  modalEl.addEventListener("hidden.bs.modal", () => {
    document.querySelectorAll(".modal-backdrop").forEach(b => b.remove());
    document.body.classList.remove("modal-open");
    document.body.style.removeProperty("paddingRight");
    document.body.style.removeProperty("padding-right");
  });
});

// Delegated open via data attributes
document.addEventListener("click", (e) => {
  const a = e.target.closest("a[data-dex-number], a[data-dex-species]");
  if (!a) return;
  e.preventDefault();
  const number = a.getAttribute("data-dex-number");
  const species = a.getAttribute("data-dex-species");

  // Prioritize exact species name match (handles regional forms like "Raichu Alola")
  let target = null;
  if (species) {
    const searchName = String(species).toLowerCase();
    target = window.__pokedexData?.find(p =>
      getFullSpeciesName(p).toLowerCase() === searchName
    );
  }
  // Fallback to number-only match if no species match found
  if (!target && number) {
    target = window.__pokedexData?.find(p =>
      String(p.Number) === String(number)
    );
  }

  if (target) openDetail(target);
});

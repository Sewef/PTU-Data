import { matchesSearch, searchRank } from "/ptu/js/search_utils.js";
import { searchReferences, openReferenceModal } from "/ptu/js/ptu_reference_modal.js?v=20261109-6";

let pokemonPromise;
function loadPokemon() {
  if (!pokemonPromise) {
    const path = location.pathname.toLowerCase();
    const preset = path.includes("ptuhomebrew") ? "homebrew" : path.includes("ptucore") ? "core" : "community";
    const files = ["core", "7g", "8g", "8g_hisui"];
    const urls = files.map(file => `/ptu/data/pokedex/${preset}/pokedex_${file}.min.json`);
    if (preset !== "core") urls.push("/ptu/data/pokedex/community/pokedex_9g.min.json");
    pokemonPromise = Promise.all(urls.map(url => fetch(url).then(response => {
      if (!response.ok) throw new Error(`Unable to load ${url}`);
      return response.json();
    }))).then(lists => {
      const names = new Set();
      return lists.flat().filter(p => p.Species && !names.has(p.Species) && names.add(p.Species));
    });
  }
  return pokemonPromise;
}

export function initSiteSearch() {
  const header = document.querySelector("header");
  if (!header || header.querySelector(".site-search")) return;
  const headerRow = header.querySelector(":scope > .container");
  const navigation = headerRow?.querySelector(":scope > .nav");
  if (!headerRow || !navigation) return;
  const wrapper = document.createElement("div");
  wrapper.className = "site-search mb-2 mb-md-0";
  wrapper.style.cssText = "width:min(100%, 20rem); flex: 0 1 20rem;";
  wrapper.innerHTML = `<form role="search" class="position-relative">
    <label class="visually-hidden" for="site-search-input">Search all PTU data</label>
    <input id="site-search-input" class="form-control" type="search" placeholder="Search all PTU data..." autocomplete="off" aria-controls="site-search-results" aria-expanded="false">
    <div id="site-search-results" class="position-absolute w-100 bg-body border rounded shadow p-3" style="z-index:1050;max-height:65vh;overflow:auto" hidden></div>
  </form>`;
  navigation.classList.add("w-100", "justify-content-center");
  headerRow.insertBefore(wrapper, navigation);
  const form = wrapper.querySelector("form"), input = wrapper.querySelector("input"), results = wrapper.querySelector("#site-search-results");
  let generation = 0, timer;
  const close = () => { results.hidden = true; input.setAttribute("aria-expanded", "false"); };
  form.addEventListener("submit", event => event.preventDefault());
  document.addEventListener("click", event => { if (!wrapper.contains(event.target)) close(); });
  input.addEventListener("focus", () => {
    if (input.value.trim() && results.children.length) { results.hidden = false; input.setAttribute("aria-expanded", "true"); }
  });
  input.addEventListener("keydown", event => { if (event.key === "Escape") close(); });
  input.addEventListener("input", () => {
    clearTimeout(timer);
    const query = input.value.trim(), request = ++generation;
    if (!query) { close(); return; }
    results.hidden = false;
    input.setAttribute("aria-expanded", "true");
    results.textContent = "Searching…";
    timer = setTimeout(async () => {
      try {
        const [references, pokemon] = await Promise.all([searchReferences(query), loadPokemon()]);
        if (request !== generation) return;
        const species = pokemon.filter(p => matchesSearch(query, [p.Species, p.Number]))
          .map(p => ({ type: "pokemon", name: p.Species, rank: searchRank(query, p.Species, p.Number) }));
        const entries = [...references, ...species].sort((a, b) => a.rank - b.rank || a.name.localeCompare(b.name));
        results.textContent = "";
        const summary = document.createElement("p");
        summary.className = "small text-muted mb-2";
        summary.textContent = `${entries.length} results${entries.length > 50 ? " (first 50 shown)" : ""}`;
        results.appendChild(summary);
        const shown = entries.slice(0, 50);
        for (const type of [...new Set(shown.map(entry => entry.type))]) {
          const heading = document.createElement("h6");
          heading.className = "mt-2 mb-1 text-muted";
          heading.textContent = type;
          results.appendChild(heading);
          for (const entry of shown.filter(item => item.type === type)) {
          const link = document.createElement("a");
          link.className = "d-block py-1";
          link.textContent = entry.name + (entry.rank === 3 ? " · Match in details" : "");
          if (entry.type === "pokemon") {
            link.href = `pokedex.html?search=${encodeURIComponent(entry.name)}`;
          } else {
            link.href = "#";
            link.addEventListener("click", event => { event.preventDefault(); close(); openReferenceModal(entry.type, entry.name); });
          }
          results.appendChild(link);
          }
        }
      } catch (error) {
        if (request !== generation) return;
        results.textContent = "Unable to load search data. Please try again.";
        pokemonPromise = null;
        console.error(error);
      }
    }, 200);
  });
}

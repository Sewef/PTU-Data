export function initSearchControls() {
  const keyword = document.getElementById("keyword-search");
  if (keyword && !keyword.dataset.searchControls) {
    keyword.dataset.searchControls = "true";
    keyword.setAttribute("aria-label", "Search keywords");
    const parent = keyword.parentElement;
    parent.classList.replace("col-sm-6", "col-md-10");
    parent.classList.add("d-flex", "flex-wrap", "align-items-center", "gap-2");
    keyword.style.cssText = "flex: 1 1 12rem; min-width: 0; width: auto";
    const clear = document.createElement("button");
    clear.type = "button";
    clear.className = "btn btn-outline-secondary btn-sm";
    clear.textContent = "Clear";
    clear.setAttribute("aria-label", "Clear keyword search");
    clear.addEventListener("click", () => {
      keyword.value = "";
      keyword.dispatchEvent(new Event("input", { bubbles: true }));
      keyword.focus();
    });
    parent.appendChild(clear);
    const count = document.createElement("span");
    count.id = "keyword-result-count";
    count.className = "small text-muted";
    count.setAttribute("role", "status");
    count.setAttribute("aria-live", "polite");
    parent.appendChild(count);
  }
  if (document.getElementById("items-search")) return; // Items have their own controls.
  const input = document.querySelector("#features-search, #filter-search, #card-search, #dex-search");
  if (!input || input.dataset.searchControls) return;
  input.dataset.searchControls = "true";
  input.setAttribute("aria-label", input.getAttribute("placeholder") || "Search");
  const parent = input.parentElement;
  parent.classList.replace("col-sm-6", "col-md-10");
  parent.classList.add("d-flex", "flex-wrap", "align-items-center", "gap-2");
  input.style.cssText = "flex: 1 1 12rem; min-width: 0; width: auto";
  const controls = document.createElement("div");
  controls.className = "d-flex align-items-center gap-2";
  controls.innerHTML = '<button type="button" class="btn btn-outline-secondary btn-sm" aria-label="Clear search and filters">Clear filters</button><span id="search-result-count" class="small text-muted" role="status" aria-live="polite"></span>';
  parent.appendChild(controls);
  let restoring = false;
  input.addEventListener("input", () => {
    if (restoring) return;
    const url = new URL(location.href);
    if (input.value.trim()) url.searchParams.set("search", input.value.trim());
    else url.searchParams.delete("search");
    history.replaceState(history.state, "", url);
  });
  controls.querySelector("button").addEventListener("click", () => {
    input.value = "";
    input.dispatchEvent(new Event("input", { bubbles: true }));
    document.dispatchEvent(new Event("ptu-clear-search-filters"));
    input.focus();
  });
  window.addEventListener("popstate", () => {
    input.value = new URL(location.href).searchParams.get("search") || "";
    restoring = true;
    input.dispatchEvent(new Event("input", { bubbles: true }));
    restoring = false;
  });
}

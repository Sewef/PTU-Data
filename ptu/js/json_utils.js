/* ============================================================
   PTU — JSON UTILS
   Version nettoyée, unifiée et sans duplication
   Style homogène avec json_items.js
   ============================================================ */

import {
    applyInitialSearchParam,
    applyCustomShowHideTags,
    renderHierarchicalTable,
    renderShowHideBlock,
    renderSimpleTable
} from "/ptu/js/helpers.min.js";
import { addReferenceIcon } from "/ptu/js/reference_icons.min.js";
import { matchesSearch, searchRank } from "/ptu/js/search_utils.min.js";

/* =======================
   0.   Utils généraux
   ======================= */

function ptuNormalizeEntries(data) {
    return Object.entries(data).map(([name, value]) =>
        typeof value === "string"
            ? { Name: name, Description: value }
            : { Name: name, ...value }
    );
}

function ptuFilter(list, query) {
    return ptuSort(list.filter(item => matchesSearch(query, item)), query);
}

function ptuSort(list, query) {
    return list.sort((a, b) => {
        const an = Array.isArray(a) ? a[0] : a.Name || "";
        const bn = Array.isArray(b) ? b[0] : b.Name || "";
        return searchRank(query, an, a) - searchRank(query, bn, b) || an.localeCompare(bn);
    });
}

/* =======================
   1.   Rendu principal
   ======================= */

function renderPTUCard(item, depth = 0, showRootTitle = true) {
    let html = "";

    const shouldShowFieldLabel = key => String(key).toLowerCase() !== "table";

    // Titre
    if (item.Name) {
        if (depth === 0 && showRootTitle) {
            html += `<h5 class="card-title">${item.Name}</h5>`;
        } else if (depth > 0) {
            html += `<h6 class="text-muted">${item.Name}</h6>`;
        }
    }

    // Champs
    for (const [key, value] of Object.entries(item)) {
        if (key === "Name") continue;

        // Table format partagé: { type: "table", rows: [...] }
        if (value && typeof value === "object" && !Array.isArray(value) && value.type === "table" && Array.isArray(value.rows)) {
            const tableEl = renderSimpleTable(value, {
                defaultHeaderRows: 1,
                wrapperClassName: "table-responsive mt-2"
            });
            const tableHtml = tableEl ? tableEl.outerHTML : "";
            const shouldCollapse = value.hidden === true;
            if (shouldCollapse && tableHtml) {
                const collapseTitle = value.collapseTitle || (shouldShowFieldLabel(key) ? key : "Table");
                html += renderShowHideBlock(collapseTitle, tableHtml, {
                    open: value.collapseOpen === true,
                    buttonText: value.collapseButtonText || "Show / Hide"
                });
            } else {
                if (shouldShowFieldLabel(key)) {
                    html += `<p><strong>${key}:</strong></p>`;
                }
                html += tableHtml;
            }
            continue;
        }

        // Table hiérarchique legacy: { columns: [...], groups: [...] }
        if (value && typeof value === "object" && !Array.isArray(value) && Array.isArray(value.groups)) {
            const tableEl = renderHierarchicalTable(value, {
                wrapperClassName: "table-responsive mt-2"
            });
            const tableHtml = tableEl ? tableEl.outerHTML : "";
            const shouldCollapse = value.hidden === true;
            if (shouldCollapse && tableHtml) {
                const collapseTitle = value.collapseTitle || (shouldShowFieldLabel(key) ? key : "Table");
                html += renderShowHideBlock(collapseTitle, tableHtml, {
                    open: value.collapseOpen === true,
                    buttonText: value.collapseButtonText || "Show / Hide"
                });
            } else {
                if (shouldShowFieldLabel(key)) {
                    html += `<p><strong>${key}:</strong></p>`;
                }
                html += tableHtml;
            }
            continue;
        }

        // TABLE interne
        if (Array.isArray(value) && value.length && typeof value[0] === "object") {
            const cols = Object.keys(value[0]);
            const tableObj = {
                type: "table",
                headerRows: 1,
                rows: [
                    cols.map(c => ({ text: c })),
                    ...value.map(row => cols.map(c => ({ text: row[c] ?? "—" })))
                ]
            };
            const tableEl = renderSimpleTable(tableObj, {
                defaultHeaderRows: 1,
                wrapperClassName: "table-responsive mt-2"
            });
            if (shouldShowFieldLabel(key)) {
                html += `<p><strong>${key}:</strong></p>`;
            }
            html += tableEl ? tableEl.outerHTML : "";
            continue;
        }

        // Objet simple → récursion
        if (typeof value === "object" && value !== null) {
            html += `<p><strong>${key}:</strong></p>`;
            html += `<div class="ms-3">${renderPTUCard(value, depth + 1)}</div>`;
            continue;
        }

        // Valeur simple
        let displayValue = value;
        if (typeof value === "string") {
            displayValue = applyCustomShowHideTags(value);
        }
        html += `<p><strong>${key}:</strong> ${displayValue ?? ""}</p>`;
    }

    return html;
}

function renderPTUCards(list, container, cols = 3, getIcon = null) {
    container.innerHTML = "";
    if (!list.length) {
        container.innerHTML = '<p class="text-muted">No results match these filters.</p>';
        return;
    }
    const colSize = Math.floor(12 / cols);

    list.forEach(item => {
        const col = document.createElement("div");
        col.className = `col-12 col-md-${colSize}`;

        const typeClass = item.Type ? `card-type-${item.Type}` : "";

        const card = document.createElement("div");
        card.className = "card h-100 bg-body border shadow-sm overflow-hidden rounded-3";

        const body = document.createElement("div");
        body.className = `card-body bg-body-secondary ${typeClass}`;
        body.innerHTML = renderPTUCardWithBadges(item);

        card.appendChild(body);
        col.appendChild(card);
        container.appendChild(col);
        if (getIcon) addReferenceIcon(body.querySelector(".card-title"), getIcon(item.Name, item));
    });
}

function renderPTUCardWithBadges(item) {
    let html = "";

    // Badges : Category, Source, Type
    let title = item.Name || "";

    if (item.Category)
        title += ` <span class="badge bg-secondary">${item.Category}</span>`;

    if (item.Source)
        title += ` <span class="badge bg-info">${item.Source}</span>`;

    if (item.Type)
        title += ` <span class="badge bg-warning text-dark">${item.Type}</span>`;

    html += `<h5 class="card-title">${title}</h5>`;

    // Suite classique
    html += renderPTUCard(item, 0, false);

    return html;
}


/* =======================
   2.   Loader standard
   ======================= */

export function loadJsonAsCard(file, container, cols = 3, getIcon = null) {
    $.getJSON(file, data => {
        if (!data || typeof data !== "object") {
            alert(`Error: no data found in ${file}`);
            return;
        }

        const allItems = ptuNormalizeEntries(data);
        const searchInput = document.getElementById("dex-search");
        applyInitialSearchParam(searchInput);
        renderPTUCards(
            searchInput ? ptuFilter(allItems, searchInput.value) : allItems,
            container,
            cols, getIcon
        );
        const initialItems = searchInput ? ptuFilter(allItems, searchInput.value) : allItems;
        document.getElementById("search-result-count")?.replaceChildren(`${initialItems.length} results`);

        if (!searchInput) return;

        searchInput.oninput = () => {
            const filtered = ptuFilter(allItems, searchInput.value);
            document.getElementById("search-result-count")?.replaceChildren(`${filtered.length} results`);
            renderPTUCards(filtered, container, cols, getIcon);
        };
    });
}

/* =======================
   3.   Loader Sectionné
        (statuses, keywords, etc.)
   ======================= */

export function loadJsonAsCard_2(file, container, searchInputId, getIcon = null) {
    $.getJSON(file, data => {
        if (!data || typeof data !== "object") {
            alert(`Error: no data found in ${file}`);
            return;
        }

        function renderSections(struct) {
            container.innerHTML = "";

            for (const [sectionName, entries] of Object.entries(struct)) {
                const h = document.createElement("h2");
                h.textContent = sectionName;
                container.appendChild(h);

                const row = document.createElement("div");
                row.className = "row g-3";
                container.appendChild(row);

                for (const [name, desc] of Object.entries(entries)) {
                    const col = document.createElement("div");
                    col.className = "col-12 col-md-4";

                    const card = document.createElement("div");
                    card.className = "card h-100 bg-body border shadow-sm overflow-hidden rounded-3";

                    const body = document.createElement("div");
                    body.className = "card-body bg-body-secondary";
                    body.innerHTML = renderPTUCard({ Name: name, Description: desc });

                    card.appendChild(body);
                    col.appendChild(card);
                    row.appendChild(col);
                    if (getIcon) addReferenceIcon(body.querySelector(".card-title"), getIcon(name, desc));
                }
            }
        }

        if (!searchInputId) {
            renderSections(data);
            return;
        }

        const searchInput = document.getElementById(searchInputId);
        if (!searchInput) {
            renderSections(data);
            return;
        }

        const updateSearch = () => {
            const q = searchInput.value.toLowerCase();
            const filtered = {};

            for (const [sectionName, entries] of Object.entries(data)) {
                let arr = Object.entries(entries);

                arr = arr.filter(([name, desc]) => matchesSearch(q, [name, desc]));

                arr = ptuSort(arr, q);

                if (arr.length)
                    filtered[sectionName] = Object.fromEntries(arr);
            }

            renderSections(filtered);
            const count = Object.values(filtered).reduce((sum, entries) => sum + Object.keys(entries).length, 0);
            document.getElementById("search-result-count")?.replaceChildren(`${count} results`);
            if (!count) container.innerHTML = '<p class="text-muted">No results match these filters.</p>';
        };

        applyInitialSearchParam(searchInput);
        searchInput.addEventListener("input", updateSearch);
        updateSearch();
    });
}

/* =======================
   4.   Rendu simple (array → cards)
        utilisé dans certains contextes
   ======================= */

function renderFilteredCards_2(list, container) {
    renderPTUCards(list, container, 3);
}

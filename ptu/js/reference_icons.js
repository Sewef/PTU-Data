const STATUS_ICONS = new Set([
  "Badly Poisoned", "Burned", "Fainted", "Frozen", "Paralysis", "Poisoned", "Sleep"
]);

export function statusIconUrl(name) {
  return STATUS_ICONS.has(name) ? `/ptu/img/statuses/${encodeURIComponent(name)}.png` : null;
}

// Icons are optional: insert only after a successful load.
export function addReferenceIcon(target, url) {
  if (!target || !url) return;
  const request = Symbol();
  target.referenceIconRequest = request;
  const image = new Image();
  image.alt = "";
  image.width = 32;
  image.height = 32;
  image.style.cssText = "object-fit:contain;vertical-align:middle;margin-right:.5rem";
  image.onload = () => {
    if (target.isConnected && target.referenceIconRequest === request) target.prepend(image);
  };
  image.src = url;
}

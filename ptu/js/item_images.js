const ITEM_IMAGES_URL = "/ptu/img/items/";
let manifestPromise;

function loadItemImages() {
  if (!manifestPromise) {
    manifestPromise = fetch(`${ITEM_IMAGES_URL}index.json`)
      .then(response => response.ok ? response.json() : {})
      .catch(() => ({}));
  }
  return manifestPromise;
}

// Add nothing until an image has actually loaded, including on a missing file.
export async function addItemImage(target, name) {
  const request = Symbol();
  target.itemImageRequest = request;
  const images = await loadItemImages();
  const file = images[name];
  if (!file || target.itemImageRequest !== request || !target.isConnected) return;
  const image = new Image();
  image.alt = "";
  image.width = 40;
  image.height = 40;
  image.style.cssText = "object-fit:contain;image-rendering:pixelated;vertical-align:middle;margin-right:.5rem";
  image.onload = () => {
    if (target.itemImageRequest === request && target.isConnected) target.prepend(image);
  };
  image.src = ITEM_IMAGES_URL + encodeURIComponent(file);
}

// Re-align initial deep links after web fonts settle the page layout.
// Leave manual scrolling, reloads and restored history positions alone.
let hasInteracted = false;
for (const type of ["wheel", "touchstart", "pointerdown", "keydown"]) {
  window.addEventListener(type, () => { hasInteracted = true; }, { once: true, passive: true });
}

window.addEventListener("pageshow", async (event) => {
  const navigation = performance.getEntriesByType("navigation")[0];
  if (event.persisted || navigation?.type === "back_forward" || navigation?.type === "reload" || !location.hash) return;

  const initialHash = location.hash;
  await document.fonts.ready;
  requestAnimationFrame(() => {
    if (hasInteracted || location.hash !== initialHash) return;
    let id;
    try {
      id = decodeURIComponent(initialHash.slice(1));
    } catch {
      return;
    }
    document.getElementById(id)?.scrollIntoView();
  });
});

// On narrow screens the top bar scrolls sideways; keep the current page's link in view.
const current = document.querySelector(".topnav [aria-current]");
if (current) {
  document.fonts.ready.then(() => {
    const bar = current.parentElement;
    const overflow = current.getBoundingClientRect().right - bar.getBoundingClientRect().right;
    if (overflow > 0) bar.scrollLeft += overflow + 16;
  });
}

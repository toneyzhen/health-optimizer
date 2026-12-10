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


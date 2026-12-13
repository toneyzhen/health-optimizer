// Phones: the Menu button opens and closes the page links. style.css hides them only once this has run.
// Block scope: pages have their own scripts (the home page's timer also has a `toggle`).
{
  const nav = document.querySelector(".topnav"), toggle = nav.querySelector(".nav-toggle"),
        links = document.getElementById("nav-links");
  nav.classList.add("has-menu");
  const setOpen = open => {
    toggle.setAttribute("aria-expanded", String(open));
    links.classList.toggle("open", open);
  };
  toggle.addEventListener("click", () => setOpen(toggle.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("click", e => { if (!nav.contains(e.target)) setOpen(false); });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && links.classList.contains("open")) { setOpen(false); toggle.focus(); }
  });
}

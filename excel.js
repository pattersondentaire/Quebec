(() => {
  const links = [...document.querySelectorAll("[data-sheet]")];
  const panels = [...document.querySelectorAll(".sheet-panel")];
  function showSheet() {
    const selected = panels.find(panel => "#" + panel.id === location.hash) || panels[0];
    panels.forEach(panel => { panel.hidden = panel !== selected; });
    links.forEach(link => {
      if (link.getAttribute("href") === "#" + selected.id) link.setAttribute("aria-current", "true");
      else link.removeAttribute("aria-current");
    });
  }
  if (panels.length) {
    window.addEventListener("hashchange", showSheet);
    showSheet();
  }
})();

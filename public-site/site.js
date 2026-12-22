const menuButton = document.querySelector(".menu");
const mainNavigation = document.getElementById("nav");

if (menuButton && mainNavigation) {
  function setMenuOpen(open) {
    mainNavigation.classList.toggle("open", open);
    menuButton.setAttribute("aria-expanded", String(open));
  }

  menuButton.addEventListener("click", () => {
    setMenuOpen(menuButton.getAttribute("aria-expanded") !== "true");
  });

  mainNavigation.addEventListener("click", (event) => {
    if (event.target.closest("a")) setMenuOpen(false);
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menuButton.getAttribute("aria-expanded") === "true") {
      setMenuOpen(false);
      menuButton.focus();
    }
  });
}

const volumeSlider = document.getElementById("qty");

if (volumeSlider) {
  const buyerVolume = document.getElementById("buyerC");
  const displayedVolume = document.getElementById("qtyValue");
  const totalVolume = document.getElementById("total");

  function updateVolume() {
    const volume = Number(volumeSlider.value);
    buyerVolume.textContent = volume;
    displayedVolume.textContent = volume;
    totalVolume.textContent = 350 + volume;
  }

  volumeSlider.addEventListener("input", updateVolume);
  updateVolume();
}

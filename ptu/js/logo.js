export function initLogo() {
  const logo = document.getElementById("logo-img");
  if (!logo || logo.dataset.logoRolled) return;

  logo.dataset.logoRolled = "1";
  const horizontal = Math.random() < 0.01 ? -1 : 1;
  const vertical = Math.random() < 0.01 ? -1 : 1;
  logo.style.transform = `scale(${horizontal}, ${vertical})`;
  if (Math.random() < 0.01) logo.src = "/ptu/img/logo64-shiny.png";
}

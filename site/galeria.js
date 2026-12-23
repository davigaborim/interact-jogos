// Galeria: tocar numa foto abre ela grande num <dialog>, com anterior e
// próxima (setas do teclado e deslizar o dedo também passam). Sem JS, o
// link abre a foto grande sozinha, então nada se perde.

(() => {
  const dlg = document.getElementById("foto-cheia");
  if (!dlg || typeof dlg.showModal !== "function") return;
  const img = dlg.querySelector("img");
  const legenda = dlg.querySelector("figcaption");
  const links = [...document.querySelectorAll(".mosaico__item > a")];
  let atual = -1;

  function mostrar(i) {
    atual = (i + links.length) % links.length;
    const a = links[atual];
    const miniatura = a.querySelector("img");
    const cap = a.parentElement.querySelector("figcaption");
    img.src = a.href;
    img.width = Number(a.dataset.largura) || miniatura.width;
    img.height = Number(a.dataset.altura) || miniatura.height;
    img.alt = miniatura.alt;
    legenda.textContent = cap ? cap.textContent : "";
    legenda.hidden = !cap;
  }

  links.forEach((a, i) => a.addEventListener("click", (e) => {
    e.preventDefault();
    mostrar(i);
    dlg.showModal();
  }));

  // Um arrasto termina com um "click" no fundo: sem isto, deslizar para
  // passar a foto também fechava a janela.
  let deslizou = false;

  dlg.addEventListener("click", (e) => {
    if (deslizou) { deslizou = false; return; }
    const passo = e.target.closest("[data-passo]");
    if (passo) return mostrar(atual + Number(passo.dataset.passo));
    // Fora da foto (no fundo escuro) ou no X: fecha.
    if (e.target === dlg || e.target.closest("[data-fechar]")) dlg.close();
  });

  dlg.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") mostrar(atual - 1);
    if (e.key === "ArrowRight") mostrar(atual + 1);
  });

  let inicioX = null;
  dlg.addEventListener("pointerdown", (e) => { inicioX = e.clientX; deslizou = false; });
  dlg.addEventListener("pointercancel", () => { inicioX = null; });
  dlg.addEventListener("pointerup", (e) => {
    if (inicioX === null) return;
    const dx = e.clientX - inicioX;
    inicioX = null;
    if (Math.abs(dx) > 50) { deslizou = true; mostrar(atual + (dx < 0 ? 1 : -1)); }
  });

  dlg.addEventListener("close", () => { img.removeAttribute("src"); });
})();

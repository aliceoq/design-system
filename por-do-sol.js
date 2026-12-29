/* Design system "Pôr do sol": a única peça que precisa de JavaScript. Opcional.

   Uso:  import { festejar } from "./por-do-sol.js";
         await salvar();
         festejar(botao);      // estrelinhas saltam em volta do elemento

   Chame só quando algo deu certo (concluir, copiar, enviar), uma vez, e diga o resultado em texto também:
   as estrelinhas são só visuais. Não faz nada para quem pede menos movimento. */

const PECAS = ["estrela", "estrela", "ponto", "estrela", "anel", "ponto", "estrela"];

export function festejar(elemento, quantas = 14) {
  if (!elemento || matchMedia("(prefers-reduced-motion: reduce)").matches || elemento.closest('[data-movimento="nao"]')) return;
  const { x, y, width, height } = elemento.getBoundingClientRect();
  const cor = getComputedStyle(elemento).getPropertyValue("--pds-destaque");
  const onde = elemento.closest("dialog[open]") || document.body; // dentro do diálogo, para aparecer por cima dele

  for (let i = 0; i < quantas; i++) {
    const angulo = (i / quantas) * 2 * Math.PI + Math.random() * 0.3;
    const dx = Math.cos(angulo) * (35 + Math.random() * 30);
    const dy = Math.sin(angulo) * (38 + Math.random() * 26);
    const peca = document.createElement("i");
    peca.className = `pds-festa pds-festa--${PECAS[i % PECAS.length]}`;
    peca.setAttribute("aria-hidden", "true");
    peca.style.left = `${x + width / 2 + Math.cos(angulo) * width * 0.42}px`;
    peca.style.top = `${y + height / 2 + Math.sin(angulo) * height * 0.4}px`;
    peca.style.color = cor;
    onde.append(peca);

    const passo = (k, queda, escala, giro) =>
      `translate(-50%, -50%) translate(${dx * k}px, ${dy * k + queda}px) scale(${escala}) rotate(${dx * giro}deg)`;
    peca.animate(
      [
        { transform: passo(0, 0, 0.3, 0), opacity: 1 },
        { transform: passo(1, 0, 0.75 + Math.random() * 0.6, 2), opacity: 1, offset: 0.55 },
        { transform: passo(1.15, 22, 0.4, 3), opacity: 0 },
      ],
      { duration: 900, easing: "cubic-bezier(0.2, 0.7, 0.3, 1)" },
    ).finished.finally(() => peca.remove());
  }
}

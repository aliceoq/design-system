# Pôr do sol · design system

Design system minimalista em CSS puro, tirado da capa do meu LinkedIn. Fundo liso, uma cor de
destaque e as barras de código como assinatura. Funciona em HTML, React e Tailwind v4, com tema
claro e escuro e textos que passam no WCAG AA.

**Documentação:** https://aliceoq.github.io/design-system/

## Usar

```html
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="por-do-sol.css">
```

Copie `por-do-sol.css` e a pasta `assets/` para o projeto. No React, importe o CSS antes do CSS
do projeto. No Tailwind v4, importe `tailwind.css` no lugar de `"tailwindcss"`.

## Usar com IA

O [`DESIGN.md`](DESIGN.md) tem os tokens, as classes e as regras escritas para IA. Deixe o arquivo
na raiz do projeto ou cole no começo do prompt.

## Arquivos

- `por-do-sol.css`: tokens, base e componentes
- `tailwind.css`: mapeamento para Tailwind v4
- `assets/`: as barras de código em SVG
- `index.html`: a documentação
- `scripts/gerar-codigo.py`: gera os SVGs das barras

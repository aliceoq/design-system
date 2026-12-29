# Pôr do sol · design system

Design system em CSS puro: componentes simples, com aquarela onde você quiser. Cada projeto escolhe uma
das 15 estampas e uma cor de botão, e o resto é igual em todos. Funciona em HTML, React e Tailwind v4, com
tema claro e escuro.

**Documentação e guia de estilo:** https://aliceoq.github.io/design-system/

## Usar

```html
<link href="https://fonts.googleapis.com/css2?family=Onest:wght@400;500;700&family=Bagel+Fat+One&display=swap" rel="stylesheet">
<link rel="stylesheet" href="por-do-sol.css">
<link rel="stylesheet" href="estampa-codigo.css">
```

Copie para o projeto, na mesma pasta: `por-do-sol.css`, `assets/`, o `estampa-<nome>.css` escolhido e as
imagens `estampas/<nome>*.webp`. No Tailwind v4, importe `tailwind.css` no lugar de `"tailwindcss"`.

## Personalizar

```html
<html data-acao="lilas" data-fundo="canto">
<div class="pds-cartao" data-pintura="borda">…</div>
```

## Usar com IA

O [`DESIGN.md`](DESIGN.md) tem os tokens, as classes, o que fazer e o que não fazer, escritos para IA.
Deixe o arquivo na raiz do projeto ou cole no começo do prompt.

Para pedir uma estampa nova, use o prompt pronto do [`DESIGN.md`](DESIGN.md#pedir-uma-estampa-nova).

## Arquivos

- `por-do-sol.css`: tokens, base, componentes e pintura
- `estampa-<nome>.css` e `estampas/`: as 15 estampas, em versão clara e escura
- `por-do-sol.js`: as estrelinhas de quando algo dá certo (opcional)
- `tailwind.css`: mapeamento para Tailwind v4
- `assets/`: as barras de código da versão anterior
- `index.html`: a documentação
- `scripts/pintar-estampas.py`: pinta as estampas (precisa de numpy, pillow e scipy)
- `scripts/gerar-codigo.py`: gera os SVGs das barras

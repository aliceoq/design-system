# Design system "Pôr do sol"

Cole este arquivo (ou o link para ele) no prompt quando pedir para a IA criar ou mudar um projeto.
A IA deve seguir estas regras e usar `por-do-sol.css` em vez de inventar estilos.

## A ideia em uma frase
**Minimalista com uma assinatura colorida.** Fundo liso, uma cor de destaque, tipografia leve. As cores da capa
do LinkedIn aparecem em um lugar só: as barras de "código" abstratas no canto do hero.

## Origem
A capa do LinkedIn da Alice (`capas/capa-codigo-por-do-sol.png`): um degradê de pôr do sol
(pêssego → salmão → rosa → lilás), uma grade de pontos e linhas de "código" feitas de barras coloridas
arredondadas, que somem para a esquerda.

## Como instalar
- **HTML:** copie `por-do-sol.css` e a pasta `assets/` para o projeto, e coloque `<link rel="stylesheet" href="por-do-sol.css">`.
- **React (Vite/CRA/Next):** copie os mesmos arquivos para `src/` e faça `import "./por-do-sol.css";` no ponto de entrada.
- **Tailwind v4:** copie também `tailwind.css` e importe ele no lugar do CSS principal. As cores viram classes: `bg-fundo`, `bg-superficie`, `text-texto`, `text-texto-suave`, `text-destaque`, `border-borda`.
- **Fonte:** Inter (300, 400, 500, 600 e 700), pelo Google Fonts ou instalada no projeto.
- **Tema:** segue o sistema. Para forçar, use `<html data-tema="escuro">` ou `"claro"`. Um botão de tema só precisa trocar esse atributo.

## Tokens (use sempre a variável, nunca o hex)
| Para quê | Variável | Escuro | Claro |
|---|---|---|---|
| Fundo da página | `--pds-fundo` | ameixa escura #150E20 | lilás-rosado #F6ECF6 |
| Hover de cartão, blocos | `--pds-superficie` | #221833 | #EEDFF3 |
| Linhas e contornos | `--pds-borda` | #352A4A | #DCC6E8 |
| Texto | `--pds-texto` | #F7EEFA | #2A1A3E |
| Texto secundário | `--pds-texto-suave` | #CDBCDF | #5E4A73 |
| **A** cor de destaque | `--pds-destaque` | rosa #F5A0C3 | magenta #A3306E |
| Texto sobre o destaque | `--pds-sobre-destaque` | #150E20 | #FFFFFF |
| Contorno de campos de formulário | `--pds-borda-campo` | #7A68A0 | #8E76AA |
| Status: deu certo | `--pds-sucesso` | verde-água #7FD8B5 | #166347 |
| Status: atenção | `--pds-aviso` | pêssego #FFCD8C | #8A4B0E |
| Status: erro | `--pds-erro` | coral #FF8FA2 | #A3283F |
| Status: informação | `--pds-info` | lilás #B89BF5 | #5E3DB0 |
| Decoração apenas | `--pds-pessego`, `--pds-salmao`, `--pds-rosa`, `--pds-lilas`, `--pds-coral`, `--pds-roxo`, `--pds-amarelo`, `--pds-magenta` | | |
| Fonte, tamanhos, espaços, raio | `--pds-fonte`, `--pds-tam-*`, `--pds-esp-1…8`, `--pds-raio` (8px), `--pds-raio-p` (6px) | | |

Todas as combinações de texto acima passam no WCAG AA nos dois temas, inclusive as cores de status sobre o fundo
do alerta. `--pds-borda-campo` passa 3:1, o mínimo para contorno de componente. As cores "cruas" **não** passam
como texto: use-as só em decoração. Status só aparece para comunicar estado, nunca como enfeite.

## Classes
| Classe | O que é |
|---|---|
| `.pds-codigo` | **A assinatura.** Barras de código no canto superior direito de um bloco, sumindo para a esquerda. Use no hero, uma vez. |
| `.pds-barras` | As mesmas barras como bloco solto (vazio, `aria-hidden="true"`), para ocupar um espaço vazio do layout. Use no lugar de `.pds-codigo`, não junto. |
| `.pds-secao` | Título de seção: pequeno, peso 500, na cor de destaque (ex.: "Sobre", "Experiência") |
| `.pds-destaque`, `.pds-texto-suave` | Cor de destaque / texto secundário |
| `.pds-link` | Link sublinhado com traço na cor de destaque |
| `.pds-link-seta` | Link com "→" que desliza no hover (ex.: "Currículo completo") |
| `.pds-botao`, `.pds-botao--contorno`, `.pds-botao--pequeno` | Botão liso na cor de destaque, ou com contorno. Um principal por tela. `disabled` já tem estilo. |
| `.pds-cartao` (+ `.pds-cartao__titulo`) | Cartão sem borda e sem sombra. No hover ganha fundo e o título ganha a cor de destaque. `.pds-cartao--fixo` deixa o fundo sempre visível. |
| `.pds-etiqueta` + `--coral` `--roxo` `--magenta` `--pessego` | Etiquetas de tecnologia. Alterne as cores, como as barras da capa. |
| `.pds-divisor` | Linha de 1px |

### Aplicação
| Classe | O que é |
|---|---|
| `.pds-nav` (+ `__marca`, `__links`, `__link`) | Barra de navegação com linha embaixo. Marque a página atual com `aria-current="page"`. |
| `.pds-abas` + `.pds-aba` | Abas com sublinhado na cor de destaque. Use `role="tablist"`, `role="tab"` e `aria-selected`. |
| `.pds-campo` (+ `.pds-rotulo`, `.pds-ajuda`) | Grupo de rótulo, campo e texto de ajuda. `.pds-campo--erro` pinta o campo e a ajuda de erro. |
| `.pds-entrada` | Para `<input>`, `<textarea>` e `<select>`. Também aceita `aria-invalid="true"`. |
| `.pds-opcao` | Rótulo de checkbox ou radio nativo, na cor de destaque |
| `.pds-chave` | Interruptor: `<input type="checkbox" role="switch" class="pds-chave">` |
| `.pds-alerta` + `--sucesso` `--aviso` `--erro` (padrão: info) | Aviso com barra lateral e fundo tingido. `.pds-alerta__titulo` para a primeira linha. Use `role="status"`. |
| `.pds-status` + `--sucesso` `--aviso` `--erro` `--info` | Bolinha + texto, para estado de projeto ou de item ("No ar", "Em andamento") |
| `.pds-progresso` | Para `<progress>` |
| `.pds-carregando`, `.pds-esqueleto` | Girador e bloco de carregamento. O girador leva um texto só para leitor de tela. |
| `.pds-vazio` | Estado vazio com borda tracejada. Pode levar `.pds-barras` pequenas como ilustração. |
| `.pds-tabela` (dentro de `.pds-tabela-rolagem`) | Tabela sem grade, com linha embaixo de cada item e hover na superfície |
| `.pds-bloco-codigo` | `<pre>` para trechos de código |
| `.pds-avatar` | Círculo com iniciais ou `<img>` |
| `.pds-dialogo` (+ `__acoes`) | Para `<dialog>`, aberto com `showModal()` |
| `[data-pds-dica="..."]` | Dica no hover e no foco. Repita o texto em `aria-label`. |
| `<kbd>` | Já vem estilizado (atalhos de teclado) |
| `.pds-apenas-leitor` | Esconde o texto na tela, mas mantém para leitor de tela |
| `.pds-pontos` | Grade de pontos discreta (opcional) |
| `.pds-capa` | Painel com o degradê, igual à capa. Peça de destaque opcional, **no máximo um por página**, vazio e com `aria-hidden="true"` |

## Regras (siga sempre)
1. **Minimalismo primeiro.** Fundo liso. Nada de brilhos, glassmorphism, sombras coloridas ou cartões que "pulam" no hover.
2. **Uma cor de destaque:** `--pds-destaque` (rosa no escuro, magenta no claro: a família rosa da capa nos dois temas) em títulos de seção, links, botão e hover. As outras cores ficam só nas etiquetas e na decoração.
3. **Degradê é raro:** não use degradê em texto, botão, borda nem divisor. Ele existe só em `.pds-capa`. Se precisar de um novo, use `in oklab` e só cores da paleta, para não ficar cinza no meio.
4. **Nada de fundo branco (#FFF) ou creme** atrás do conteúdo. No claro, o fundo é `--pds-fundo`.
5. **Sem texto dentro da arte.** As barras e a capa nunca têm palavras, ícones ou código legível.
6. **Sem clichês de template:** nada de rótulos em MAIÚSCULAS espaçadas acima de títulos, emojis decorando títulos ou botões em pílula com degradê.
7. **Tipografia leve:** corpo em 300, títulos de seção em 500, nome e h1 em 700. Tamanhos contidos (corpo 0.875rem).
8. **Contraste:** texto só nas combinações da tabela.
9. Respeite `prefers-reduced-motion`. As transições são de 0.3s, só de cor e fundo, e o deslize da seta.

## Exemplo (HTML)
```html
<body>
  <header class="pds-codigo" style="padding: 6rem 1.5rem 5rem">
    <h1>Alice Oliveira</h1>
    <p class="pds-texto-suave">Desenvolvedora full stack · React, TypeScript, C#/.NET e SQL Server.</p>
    <a class="pds-botao" href="#projetos">Ver projetos</a>
    <a class="pds-link-seta" href="curriculo.pdf">Currículo completo</a>
  </header>
  <section>
    <h2 class="pds-secao">Projetos</h2>
    <a class="pds-cartao" href="https://github.com/...">
      <h3 class="pds-cartao__titulo">Encurtador de links</h3>
      <p class="pds-texto-suave">Descrição curta.</p>
      <span class="pds-etiqueta pds-etiqueta--coral">React</span>
      <span class="pds-etiqueta pds-etiqueta--roxo">.NET</span>
    </a>
  </section>
</body>
```

## Exemplo (React)
```tsx
import "./por-do-sol.css";

const cores = ["coral", "roxo", "magenta", "pessego"];

export function Projeto({ nome, url, techs }: { nome: string; url: string; techs: string[] }) {
  return (
    <a className="pds-cartao" href={url}>
      <h3 className="pds-cartao__titulo">{nome}</h3>
      {techs.map((t, i) => (
        <span key={t} className={`pds-etiqueta pds-etiqueta--${cores[i % cores.length]}`}>{t}</span>
      ))}
    </a>
  );
}
```

## Arquivos
- `por-do-sol.css`: tudo (tokens, base, componentes). É o único obrigatório.
- `assets/codigo-abstrato.svg` e `codigo-abstrato-claro.svg`: as barras de código (o CSS já aponta para eles).
- `tailwind.css`: opcional, para Tailwind v4.
- `index.html`: a documentação, publicada em https://aliceoq.github.io/design-system/
- `scripts/gerar-codigo.py`: gera os SVGs com o mesmo algoritmo da capa.

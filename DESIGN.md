# Design system "Pôr do sol"

Cole este arquivo (ou o link para ele) no prompt quando pedir para a IA criar ou mudar um projeto.
A IA deve seguir estas regras e usar `por-do-sol.css` em vez de inventar estilos.

## A ideia em uma frase
**Componentes simples, com aquarela onde você quiser.** Um meio-termo entre o minimalista e o divertido: caixas e
botões bem arredondados, contorno claro, uma estampa por projeto e movimentos pequenos.

## Escolhas de cada projeto
Só estas quatro coisas mudam de um projeto para o outro. Tudo vai no `<html>`:

```html
<html lang="pt-BR" data-acao="lilas" data-fundo="canto">
```

| Escolha | Como | Opções |
|---|---|---|
| Estampa | importar **um** `estampa-<nome>.css` | `codigo` (linhas de código como barras), `simbolos` (`{ }`, `</>`, `#`, `=>`), `janelas`, `ramos`, `leques`, `estrelas`, `listras`, `retalhos`, `xadrez`, `jardim`, `arcos`, `folhas`, `ondas`, `bolhas`, `azulejo` |
| Cor do botão | `data-acao` | `pessego` (padrão), `rosa`, `lilas`, `amarelo` |
| Fundo da página | `data-fundo` | sem o atributo é liso; `suave`, `canto`, `descida`, `estampado` |
| Peças pintadas | `data-pintura` em uma ou duas peças por tela | veja abaixo |

Se a pessoa não disser a estampa, use `codigo` em projeto de programação e `estrelas` nos outros, e avise qual usou.

## Como instalar
1. Copie `por-do-sol.css`, a pasta `assets/`, o `estampa-<nome>.css` escolhido e as imagens `estampas/<nome>*.webp`
   (10 arquivos). **Os dois CSS ficam na mesma pasta**, ao lado de `estampas/`.
2. Importe nesta ordem, antes do CSS do projeto:
   - **HTML:** `<link rel="stylesheet" href="por-do-sol.css">` e `<link rel="stylesheet" href="estampa-codigo.css">`
   - **React:** `import "./por-do-sol.css"; import "./estampa-codigo.css";`
   - **Tailwind v4:** copie também `tailwind.css`, troque nele a estampa e importe no lugar de `"tailwindcss"`. As cores viram classes: `bg-fundo`, `bg-superficie`, `bg-acao`, `text-sobre-acao`, `text-texto`, `text-texto-suave`, `text-destaque`, `border-borda`.
3. **Fontes**, pelo Google Fonts: `https://fonts.googleapis.com/css2?family=Onest:wght@400;500;700&family=Bagel+Fat+One&display=swap`
4. **Tema:** segue o sistema. Para forçar, `data-tema="escuro"` ou `"claro"` no `<html>`. A estampa troca junto.
5. Envolva o conteúdo da página com `<div class="pds-folha">`. Os fundos `canto`, `descida` e `estampado` precisam dela. No `canto`, deixe os textos da abertura com até `30rem` de largura.

## Pintura
O mesmo atributo em todo componente. Sem ele, a peça é simples, e a maioria deve ficar assim.

| `data-pintura` | O que faz | Onde usar |
|---|---|---|
| `borda` | moldura pintada | a caixa mais importante, `.pds-cartao`, `.pds-alerta`, `.pds-botao`, `.pds-entrada` |
| `faixa` | tira no topo | `.pds-cartao`, `.pds-alerta` |
| `canto` | motivos inteiros que rareiam | `.pds-cartao` com pouco texto (número, resumo), `.pds-alerta` |
| `lado` | some para a esquerda | `.pds-cartao` largo |
| `suave` | bem clarinha, embaixo do texto | `.pds-cartao`, `.pds-alerta` |
| `fundo` | preenche tudo | **só peça sem texto:** bloco, `.pds-progresso`, `.pds-chave` |

Ajustes finos por `style`: `--pds-moldura` (largura da borda), `--pds-faixa` (altura da tira), `--pds-recorte`
(qual pedaço aparece, ex.: `40px 90px`), `--pds-n` (0 a 9, o pedaço de cada barra de progresso).

Nunca pinte abas nem navegação.

## Faça e não faça
| Assunto | Faça | Não faça |
|---|---|---|
| Tamanho | Deixe a estampa no tamanho dela, a partir de 240px. Peça pequena mostra um recorte. | Encolher com `background-size` para caber mais desenho. |
| Quantas estampas | Uma por projeto. | Misturar estampas na mesma tela. |
| Quantas peças | Uma ou duas pintadas por tela. | Pintar tudo. |
| Fundo e peças | Com fundo pintado, cartões simples. Com fundo liso, uma ou duas peças pintadas, ou blocos na abertura. | Fundo `estampado` com molduras e blocos por cima. |
| Texto | Embaixo da pintura, só no `suave`. | Escrever direto sobre a estampa cheia. |
| Versões | Completa para barra, moldura, faixa e bloco. Esparsa para canto, topo e rodapé. O CSS já escolhe. | Cortar a completa em um canto, ou fazer ela sumir com máscara. |
| Contorno | Claro (`--pds-borda`) em caixa e moldura. Escuro (`--pds-borda-campo`) no campo, na chave e no botão de contorno. | Linha escura em cartão. |
| Fonte gordinha | `.pds-nome` no nome da pessoa ou do projeto, uma vez por página. | Usar em título de seção, cartão ou botão. |
| Botão | Pílula lisa, um cheio por tela. | Dois cheios lado a lado, degradê, sombra colorida. |
| Abas | Sublinhado na cor de destaque. | Pílula ou pintura. |
| Blocos | As quatro cores alternando. | Uma cor só. |
| Estrelas | Só onde dizem algo: item de lista, opção marcada, nota, passo atual, carregando, e `festejar()` quando algo dá certo. | Símbolos como ₊‧.°.⋆ em título, divisor, menu, rodapé, estado vazio ou ponta de progresso. |
| Listas | A estrela de `.pds-lista`, igual em todos os itens. | Emoji no lugar da estrela. |
| Tema escuro | A versão da noite de cada estampa. | Usar a clara no escuro, ou escurecer com filtro. |
| Movimento | Responde a um gesto ou à entrada, menos de 1 segundo, uma vez. | Animação em laço (só `.pds-carregando` e `.pds-esqueleto` podem). |
| Som | | Nunca. |
| Mascote | | Nunca. |
| Estado | Cor com o texto do estado. | Só a cor. |

## Outras regras
1. **Sem clichês de template:** nada de rótulo em MAIÚSCULAS espaçadas acima do título, brilho, vidro fosco, degradê em texto, barra colorida na lateral de cartão ou emoji decorando título.
2. **Fundo nunca branco puro (#FFF).** Use `--pds-fundo` na página e `--pds-superficie` nas caixas.
3. **Contraste:** texto só nas combinações da tabela de cores. As cores da paleta não servem para texto.
4. **Imagem é decoração:** peça só decorativa leva `aria-hidden="true"`, e nenhuma estampa carrega informação.
5. **Menos movimento:** o CSS já respeita `prefers-reduced-motion`. Animação nova precisa respeitar também. `data-movimento="nao"` desliga em um trecho.
6. **Uma estrela só:** use `--pds-estrela` como `mask`, com a cor em `background`. Não use ⋆, ✮ ou ★ como letra, porque mudam em cada aparelho. Sempre escondida do leitor de tela, com o sentido também em texto.

## Tokens (use sempre a variável, nunca o hex)
| Para quê | Variável | Escuro | Claro |
|---|---|---|---|
| Fundo da página | `--pds-fundo` | #150E20 | #F6ECF6 |
| Cartões e campos | `--pds-superficie` | #221833 | #FDF8FD |
| Contorno de caixa, linhas | `--pds-borda` | #352A4A | #EADBF0 |
| Contorno de campo | `--pds-borda-campo` | #7A68A0 | #8E76AA |
| Texto | `--pds-texto` | #F7EEFA | #2A1A3E |
| Texto secundário | `--pds-texto-suave` | #CDBCDF | #5E4A73 |
| Destaque: link, aba, estrela | `--pds-destaque` | #F5A0C3 | #A3306E |
| Texto sobre o destaque | `--pds-sobre-destaque` | #150E20 | #FFFFFF |
| Botão e peça ligada | `--pds-acao` | cor de `data-acao` | igual |
| Texto no botão | `--pds-sobre-acao` | #2A1A3E | igual |
| Papel atrás da estampa | `--pds-papel` | #2A1C46 | #FFFDF8 |
| Deu certo | `--pds-sucesso`, `--pds-sucesso-fundo` | #7FD8B5 | #166347 |
| Atenção | `--pds-aviso`, `--pds-aviso-fundo` | #FFCD8C | #8A4B0E |
| Erro | `--pds-erro`, `--pds-erro-fundo` | #FF8FA2 | #A3283F |
| Informação | `--pds-info`, `--pds-info-fundo` | #B89BF5 | #5E3DB0 |
| Só decoração | `--pds-pessego`, `--pds-salmao`, `--pds-rosa`, `--pds-lilas`, `--pds-coral`, `--pds-roxo`, `--pds-amarelo`, `--pds-magenta` | | |
| Forma | `--pds-raio-pilula` (botão, campo, etiqueta), `--pds-raio` 26px (caixas), `--pds-raio-p` 10px | | |
| Fonte, tamanhos, espaços | `--pds-fonte`, `--pds-fonte-nome`, `--pds-tam-*`, `--pds-esp-1…8` | | |
| Movimento | `--pds-mola`, `--pds-desliza` | | |

## Classes
| Classe | O que é |
|---|---|
| `.pds-folha` | Coluna do conteúdo. Envolve a página. |
| `.pds-nome` | O nome grande, na fonte gordinha. Com cada letra em `<span aria-hidden="true">` (e `aria-label` no título), elas pulam ao apontar. |
| `.pds-blocos` > `.pds-fila` > `<i>` | A assinatura: filas de pílulas. Cor, largura e recorte variam sozinhos; ponha `data-pintura="fundo"` em umas duas de cada três. Sempre com `aria-hidden="true"`. |
| `.pds-lista` (+ `.pds-lista__guia`) | Lista com estrela que gira. Em cada `<li>`, um `<a>` (ou `<div>`) com nome em `<b>`, detalhe, guia pontilhada e valor. |
| `.pds-botao`, `--contorno`, `--pequeno` | Pílula lisa, ou com contorno. `disabled` já tem estilo. A estrela que aparece ao apontar já vem pronta: não escreva outra. Respiro dos lados em `--pds-lado`, não em `padding`. |
| `.pds-link`, `.pds-link-seta` | Link sublinhado, com traço que vira onda ao apontar; link com "→" que desliza. Se trocar `--pds-destaque`, troque também a cor dentro de `--pds-onda`. |
| `.pds-cartao` (+ `__titulo`) | Caixa com contorno claro. Se for `<a>`, o título muda de cor ao apontar. |
| `.pds-secao` | Título de seção pequeno, na cor de destaque |
| `.pds-destaque`, `.pds-texto-suave` | Cor de destaque; texto secundário |
| `.pds-etiqueta` + `--coral` `--roxo` `--magenta` `--pessego` | Etiqueta curta. Alterne as cores. |
| `.pds-nav` (+ `__marca`, `__links`, `__link`) | Navegação. Marque a página atual com `aria-current="page"`. |
| `.pds-abas` + `.pds-aba` | Abas com sublinhado. Use `role="tablist"`, `role="tab"` e `aria-selected`. |
| `.pds-campo` (+ `.pds-rotulo`, `.pds-ajuda`) | Rótulo, campo e ajuda. `.pds-campo--erro` pinta de erro. |
| `.pds-entrada` | Para `<input>`, `<textarea>` e `<select>`. Aceita `aria-invalid="true"`. |
| `.pds-opcao` | Rótulo de checkbox ou radio nativo. Marcado, mostra uma estrela. |
| `.pds-chave` | `<input type="checkbox" role="switch" class="pds-chave">` |
| `.pds-alerta` + `--sucesso` `--aviso` `--erro` (padrão: info) | Aviso com fundo tingido. `.pds-alerta__titulo` na primeira linha, e `role="status"`. |
| `.pds-status` + `--sucesso` `--aviso` `--erro` `--info` | Bolinha e texto do estado |
| `.pds-progresso` | Para `<progress>`. Combina com `data-pintura="fundo"`. |
| `.pds-carregando`, `.pds-esqueleto` | Três estrelas piscando (tamanho pelo `font-size`) e bloco no lugar do conteúdo. As estrelas levam `role="status"` e um texto para leitor de tela. |
| `.pds-nota` | Nota de 0 a 5: `<span class="pds-nota" role="img" aria-label="4 de 5" style="--pds-nota: 4"></span>`. Só mostra, não é para escolher. |
| `.pds-passos` | Pontinhos de galeria ou etapas, com um `<button aria-label="Foto 1">` vazio para cada. O atual leva `aria-current="true"` e vira estrela. |
| `festejar(elemento)` | Do `por-do-sol.js`: estrelinhas saltam do elemento. Chame só depois que algo deu certo, e avise em texto também. |
| `.pds-vazio` | Estado vazio. Pode levar uma `.pds-fila` de blocos como ilustração. |
| `.pds-tabela` (dentro de `.pds-tabela-rolagem`) | Tabela com linhas claras |
| `.pds-bloco-codigo`, `<kbd>` | Trecho de código; tecla |
| `.pds-avatar` | Círculo com iniciais ou `<img>` |
| `.pds-dialogo` (+ `__acoes`) | Para `<dialog>`, aberto com `showModal()` |
| `[data-pds-dica="..."]` | Dica ao apontar e no foco. Repita o texto em `aria-label`. |
| `.pds-divisor`, `.pds-apenas-leitor` | Linha clara; texto só para leitor de tela |

`.pds-codigo`, `.pds-barras`, `.pds-capa` e `.pds-pontos` são da versão anterior. Não use em projeto novo.

## Exemplo (HTML)
```html
<body>
  <div class="pds-folha">
    <nav class="pds-nav" aria-label="Principal">
      <ul class="pds-nav__links">
        <li><a class="pds-nav__link" href="/" aria-current="page">Projetos</a></li>
        <li><a class="pds-nav__link" href="/contato">Contato</a></li>
      </ul>
    </nav>
    <header style="padding: 2rem 0 3rem">
      <h1 class="pds-nome">Alice Oliveira</h1>
      <p class="pds-texto-suave" style="max-width: 30rem; margin: 1.2rem 0 1.8rem">Desenvolvedora full stack.</p>
      <a class="pds-botao" href="#projetos">Ver projetos</a>
      <div class="pds-blocos" aria-hidden="true" style="margin-top: 3rem">
        <div class="pds-fila"><i data-pintura="fundo"></i><i></i><i data-pintura="fundo"></i><i data-pintura="fundo"></i><i></i></div>
        <div class="pds-fila"><i></i><i data-pintura="fundo"></i><i data-pintura="fundo"></i><i></i><i data-pintura="fundo"></i></div>
      </div>
    </header>
    <section class="pds-cartao" id="projetos">
      <h2>Projetos</h2>
      <ul class="pds-lista">
        <li><a href="/links"><b>Encurtador de links</b><span class="pds-texto-suave">React, .NET</span><span class="pds-lista__guia"></span><b>No ar</b></a></li>
      </ul>
    </section>
  </div>
</body>
```

## Exemplo (React)
```tsx
import "./por-do-sol.css";
import "./estampa-codigo.css";

type Pintura = "borda" | "faixa" | "canto" | "lado" | "suave";

export function Cartao({ titulo, pintura, children }: { titulo: string; pintura?: Pintura; children: React.ReactNode }) {
  return (
    <div className="pds-cartao" data-pintura={pintura}>
      <h3 className="pds-cartao__titulo">{titulo}</h3>
      {children}
    </div>
  );
}
```

## Botão de tema (opcional: a cor nova se abre a partir do botão)
```js
async function trocarTema(botao) {
  const raiz = document.documentElement;
  const atual = raiz.dataset.tema || (matchMedia("(prefers-color-scheme: light)").matches ? "claro" : "escuro");
  const trocar = () => { raiz.dataset.tema = atual === "claro" ? "escuro" : "claro"; };
  if (!document.startViewTransition || matchMedia("(prefers-reduced-motion: reduce)").matches) return trocar();
  const b = botao.getBoundingClientRect();
  raiz.style.setProperty("--pds-x", b.x + b.width / 2 + "px");
  raiz.style.setProperty("--pds-y", b.y + b.height / 2 + "px");
  raiz.dataset.pdsAbre = "";
  try { await document.startViewTransition(trocar).finished; } finally { delete raiz.dataset.pdsAbre; }
}
```

## Pedir uma estampa nova
Troque o que está entre colchetes e cole na IA, com este repositório aberto.

**Criar:**
```text
Leia o DESIGN.md e o scripts/pintar-estampas.py deste design system e crie uma estampa nova.

Nome: [marinho]
Tema: [conchas, estrelas-do-mar e algas]
Ritmo: [motivos soltos e espaçados / peças encaixadas / linhas]
Clima: [calmo, poucos elementos grandes]
Referência: [cole uma imagem, só como inspiração, sem copiar]

Regras:
1. Desenhe por código, no scripts/pintar-estampas.py, com o mesmo pincel das outras. Não use a imagem de referência direto.
2. Use só as cores de PAL. De noite, use as sombras de SOM: cada cor escurece para o magenta ou o violeta, nunca para preto, cinza ou marrom.
3. Tem que parecer aquarela: pinceladas únicas, tinta mais forte na beira e mais aguada no meio, contorno irregular. Nada de forma lisa de vetor.
4. Faça as duas versões, no claro e na noite. A completa repete sem emenda e não deixa buraco vazio em uma barra fina. A esparsa (canto, mini, topo e base) usa motivos inteiros que vão rareando, sem corte e sem transparência.
5. A repetição não pode chamar atenção: varie ângulo, cor e posição, e não embole os motivos.
6. O tamanho fica entre 280 e 400px, com motivos que se reconhecem de longe.
7. Entregue os 10 arquivos em estampas/, o estampa-[nome].css igual aos outros, e inclua a estampa no index.html e nas listas do DESIGN.md e do README.md.

Antes de terminar, me mostre a estampa repetida em 3 por 3, em uma barra de progresso, em uma moldura e em um canto, no claro e no escuro. Olhe as imagens e corrija o que não seguir as regras.
```

**Ajustar uma que já existe:**
```text
Ajuste a estampa [ramos], sem mexer nas outras.

O que me incomoda: [a repetição está embolada]
Onde: [versão completa / esparsa], no [claro / escuro]
O que eu gosto e deve ficar: [as cores e as folhas]

Siga as regras de "Pedir uma estampa nova" do DESIGN.md. Pinte de novo, compare antes e depois lado a lado, e me mostre em uma barra, uma moldura e um canto.
```

## Arquivos
- `por-do-sol.css`: tokens, base, componentes e pintura. Obrigatório.
- `estampa-<nome>.css` e `estampas/<nome>*.webp`: uma estampa. Copie só a do projeto.
- `assets/`: as barras da versão anterior. O CSS ainda aponta para elas, então copie junto.
- `por-do-sol.js`: opcional, só para `festejar()`. `import { festejar } from "./por-do-sol.js"`.
- `tailwind.css`: opcional, para Tailwind v4.
- `index.html`: a documentação, publicada em https://aliceoq.github.io/design-system/
- `scripts/pintar-estampas.py`: pinta as estampas. `scripts/gerar-codigo.py`: gera os SVGs de `assets/`.

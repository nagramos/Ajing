# Auditoria de UI/UX da home do Light Game (26/12/2026)

Base auditada: `prototipo-home/index.html` (home v3). Medidas feitas com Playwright em 390×844 e 1280×900. Capturas em `docs/auditoria/`.

Referência do Jigpedia: `src/styles/global.css` e `src/layouts/Base.astro` do repositório projeto-jig. A skill `jigpedia-ui` está desatualizada: o site hoje usa fundo washi `#f7f5f0` (a skill diz `#edf0f3`), linhas `#d8d3c8`, fonte Plus Jakarta Sans (a skill diz Meiryo), cabeçalho claro, card com foto 4:3.

## Por seção

| Seção | Funciona | Quebra o padrão do Jigpedia | Celular (390) | Desktop (1280) |
|---|---|---|---|---|
| Cabeçalho | nome claro, volta ao Jigpedia | índigo liso; o Jigpedia usa `header.top` washi, fixo, com a marca; sem rodapé de ondas | link "Jigpedia" com 37 px de altura | igual |
| Faixa de título | título e frase curtos | falta `.faixa-topo` com as ondas e `.crumbs` | ocupa muito antes do 1º card | ok |
| Busca | grande, 48 px | fora do painel `.filtros` | só busca nome e marca (não acha nome em japonês) | 560 px soltos à esquerda |
| Tipos | estado ativo com borda `--shu` | cartões grandes não existem no Jigpedia; o padrão é chip | 4 blocos de 170×76, duas linhas | 4 cartões de 278×76 só para 4 palavras |
| Marcas | chip com `aria-pressed` | chip ativo em `--ai`; hoje o Jigpedia usa índigo | uma linha de 29 chips para arrastar; chip de 38 px | 5 linhas (176 px) |
| Contagem | tem `aria-live` | — | "(filtro ativo)" não diz qual filtro | idem |
| Grade e card | marca, nome, foto contida | foto 1:1 (hoje 4:3); botões no card, o Jigpedia usa o card inteiro como link; nome em japonês ausente | card de 389 px; lojas com 49×36 | card de 436 px; lojas com 60×36 |
| Ficha | X, clique fora e Esc fecham; "Para que serve" com fonte | botões `--shu` de canto reto; o padrão é `.btn` em pílula | japonês longo empurra os botões para o fim | ok |
| Rodapé | diz que não há afiliado | sem marca, sem Instagram, sem ondas | — | — |

## Falhas de função
1. **Contagens fixas.** Com JACKALL escolhida, os tipos seguem em 235 / 127 / 48 / 5, com 3 cards na tela.
2. **Amostra.** 82 cards contra contagens de 415; "Mostrar mais" para em 82.
3. **Números velhos.** Os dados têm 419 iscas (131 jigheads) e 30 marcas.
4. **Sem "limpar filtros"** e resultado vazio sem saída ("Nenhuma isca encontrada.").
5. **Marca repetida no nome** ("Jackall Abbey…" sob "JACKALL").

## Acessibilidade
- Alvos abaixo de 44 px: chips (38), lojas (36), "Fabricante" (40), link do topo (37).
- Foco `#f6a463` sobre fundo claro: 1,76:1. O Jigpedia usa foco índigo no claro e esse tom só no escuro.
- Contraste de texto: passa (`#5f6b80` 4,7:1; branco no `--shu` 4,5:1, no limite).
- Depois de filtrar, os chips são redesenhados e o foco do teclado se perde.
- `dialog` sem título ligado (`aria-label` genérico) e página rola por trás.

## Mudanças, em ordem de prioridade

| # | Mudança | Impacto | Esforço |
|---|---|---|---|
| 1 | Usar os 419 itens e todas as fotos | alto | baixo |
| 2 | Contagens pelo filtro ativo, total, chips zerados apagados | alto | baixo |
| 3 | Tipos viram chips de 44 px em uma linha rolável | alto | baixo |
| 4 | Marcas: seletor nativo até 860 px; no desktop, 10 maiores + "Mais 20 marcas" | alto | médio |
| 5 | Filtros ativos removíveis, "Limpar filtros", vazio com saídas | alto | baixo |
| 6 | Tokens, fonte, cabeçalho, faixa de ondas, card 4:3 e rodapé do Jigpedia | alto | médio |
| 7 | Alvos de 44 px, foco índigo, foco preservado, título na ficha | médio | baixo |
| 8 | Busca também em japonês; nome japonês menor no card | médio | baixo |
| 9 | Card limpo (links só na ficha) **ou** card com links: decisão do dono | médio | baixo |

Nomes longos: no chip e no card vai o nome curto (DUO, Gamakatsu, odz, Arukazik); a ficha mostra o completo (DUO · TETRA WORKS). O CSS corta com reticências o que sobrar.

## Pendências de dados (não alteradas)
- `reins/w603` e `reins/w641`: a foto oficial guardada é uma miniatura de 160 px quase branca. Precisa de foto melhor na página do fabricante.
- Algumas fotos de plugs da JACKALL têm fundo preto.
- "Para que serve" tem textos genéricos ("Light game de água salgada") em parte da DAIWA.
- Idiomas EN e JA ainda não existem na home.

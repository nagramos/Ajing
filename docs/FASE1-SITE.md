# Fase 1 — site Astro (PT + JA + Iscas Favoritas)

Segundo PR do plano (`docs/ANALISE-ANTIGRAVITY-SITE.md`, seção 0). O site lê direto `data/consolidado/*.json` (decisão 7). A home v4 e `prototipo/` continuam no repositório só como prévia e saem na limpeza da Fase 2.

## Rotas (PT na raiz, JA em `/ja/`)
| Rota | O que é |
|---|---|
| `/` | catálogo: busca, tipo, marca. 30 cards no HTML; o resto vem de `/indice.json` quando a pessoa mexe nos filtros |
| `/iscas/<marca>/<id>/` | ficha da isca (página estática própria, com `Product` em JSON-LD) |
| `/marcas/` e `/marcas/<slug>/` | lista de marcas e todas as iscas da marca, estático, sem JavaScript |
| `/tipo/<worms|jigheads|plugs|metal>/` | todas as iscas do tipo, estático |
| `/favoritos/` | Iscas Favoritas, `noindex`, compartilhável por `?l=marca/id,marca/id` |
| `/indice.json`, `/ja/indice.json` | índice leve (chave, marca, nome, tipo, medida, foto, busca) |
| `/sitemap.xml`, `/robots.txt` | com `hreflang` PT/JA |

## Decisões aplicadas
- Card limpo e a ficha abre direto: sem links externos no card, uma só ação (abrir). Links do fabricante e das lojas do Japão ficam na ficha.
- Sem comparador. Sem afiliado. Preço só o de tabela.
- Fotos de fundo escuro (71): o card e a ficha usam `fundoCor` do manifesto como fundo.
- Favoritos: `localStorage` chave `ajing:favs`, lista de chaves `marca/id`; nada vai a servidor. Chaves inválidas são ignoradas ao ler e ao abrir link compartilhado (máx. 200).
- Japonês: nome, alvo e descrição original do fabricante; medidas e embalagem convertidas por glossário (`src/lib/i18n.js`). O resumo em português não aparece em `/ja/`.
- `/en/` e miniaturas entraram na Fase 2 (docs/FASE2-EN-MINIS.md).

## Publicação
`wrangler.jsonc` define o Worker `ajing` (assets de `dist/`). O Custom domain exato `ajing.jigpedia.com` é ligado pelo Nik no painel da Cloudflare; nenhuma rota `*.jigpedia.com/*`.

## Conferido
Mobile 390 px e desktop 1280 px: sem rolagem lateral, 0 fotos quebradas, filtros, favoritos (salvar, remover, link compartilhado, importar), cópia do termo de busca, PT e JA.

# Fase 2 — inglês (`/en/`) e miniaturas

Terceiro PR do plano (`docs/ANALISE-ANTIGRAVITY-SITE.md`). Sem mudança de layout além do seletor de idioma.

## Inglês
- Mesmas rotas do PT sob `/en/` (catálogo, fichas, marcas, tipos, favoritos, índice). Sitemap e `hreflang` com PT, EN e JA (`x-default` = PT).
- Textos da interface e glossário de medidas, tipos e preços em `src/lib/i18n.js` (`EN`, `VALORES_EN`, `ALVOS_EN`).
- A descrição do fabricante **não foi traduzida para o inglês**: a ficha mostra o texto original em japonês com um aviso. Não se inventa tradução; se o Nik quiser, uma passada de tradução entra como PR próprio (como foi feito com o PT).
- Seletor de idioma no cabeçalho: PT | EN | 日本語.

## Japonês (correção de lacuna da Fase 1)
Tipos livres ("micro jig com lâmina", "minnow flutuante e semiafundante") e notas de preço ("preço de tabela, sem imposto") apareciam em português em `/ja/`. Glossário ampliado; auditoria: 0 valores com português restante em EN e em JA.

## Miniaturas
- `npm run minis` (`ferramentas/gerar-minis.mjs`) gera `public/mini/<marca>/<id>.webp` (largura máx. 420 px, WebP q78) a partir de `fotos/` (local, ignorado pelo git). As 488 miniaturas estão versionadas (14 MB → 4 MB).
- Cards, favoritos e o índice usam a miniatura; a ficha usa a foto grande do R2. Quando uma foto mudar, rode `npm run minis` e faça commit.
- Motivo de versionar em vez de subir ao R2: a sessão não tem permissão de escrita no bucket.

## Publicação
`wrangler.jsonc` agora declara o Custom domain exato `ajing.jigpedia.com` (`routes` com `custom_domain: true`, mesmo padrão do ajing-lab). No primeiro deploy, a Cloudflare cria o DNS. Nenhuma rota `*.jigpedia.com/*`.

## Números
2.097 arquivos em `dist/` (limite 20.000), 34 MB.

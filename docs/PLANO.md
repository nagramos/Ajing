# Plano do painel Ajing (rascunho, 24/12/2026)

## Decisão já tomada
- Projeto novo, com repositório próprio (este) e Worker próprio; não entra no catálogo do Jigpedia, que é só metal jig e afins e está perto do limite de 20.000 arquivos por versão. O Jigpedia só ganha um link no menu e, se o Nik quiser, um filtro para metal jigs pequenos de ajing.

## Escopo aprovado no relatório inicial
- Worms e jigheads de Light Game japonês; lista única sem tiers, ordenada por volume de itens; descontinuados e de estoque com etiqueta.
- Fichas técnicas, fotos de produto/embalagem, vídeos, link para o fabricante e buscas em japonês (Amazon JP, Rakuten, Yahoo! Shopping, YouTube).
- Expansão futura: micro metal jigs, plugs de light game, micro metal vibes/blades e rigs de arremesso longo.

## Pontos em aberto (decidir com o Nik antes de construir)
1. Nome e endereço (subdomínio) do painel; o nome "Ajing Lab" já é do jogo.
2. Tecnologia (a sugestão é a mesma do Jigpedia: Astro estático em Cloudflare Workers, dados em JSON).
3. Preços e compra: o relatório fala em API da Rakuten e afiliado. Decidir se o painel só aponta para buscas, sem afiliado, como o Jigpedia.
4. Fotos: hospedar no R2 (bucket e domínio próprios) ou só linkar a fonte? Direitos de imagem a conferir marca a marca.
5. Idiomas: PT, EN e JA como no Jigpedia, ou só PT e EN no começo.

## Etapas propostas
1. **Dados:** transformar o inventário do relatório em JSON (`data/marcas/`, `data/produtos/`), com campo `fonte` e `verificado` em cada URL. Verificar cada URL por HTTP e por conteúdo (páginas de erro com status 200).
2. **Modelo:** definir os campos de ficha (material, tamanho, peso, quantidade por pacote, foco, cores) e de pareamento jighead + worm.
3. **Protótipo:** lista com filtros (tipo, material, foco, peso/tamanho, descontinuado), ficha e busca; prévia para o Nik aprovar o layout.
4. **Publicação:** Worker próprio e Custom domain exato; só então ligar o link no menu do Jigpedia.

## Cuidados com os dados do relatório
- Os links individuais de produto não foram verificados; só catálogos e algumas fichas.
- Marcas citadas sem URL oficial (BG/BackLash, Maria descontinuada) ficam sem link até haver fonte.
- Lista de marcas e modelos de 2026 deve ser reconferida contra os sites oficiais antes de publicar.

# Plano do painel Ajing (rascunho, 24/12/2026)

## Decisão já tomada
- Projeto novo, com repositório próprio (este) e Worker próprio; não entra no catálogo do Jigpedia, que é só metal jig e afins e está perto do limite de 20.000 arquivos por versão. O Jigpedia só ganha um link no menu e, se o Nik quiser, um filtro para metal jigs pequenos de ajing.

## Escopo aprovado no relatório inicial
- Worms e jigheads de Light Game japonês; lista única sem tiers, ordenada por volume de itens; descontinuados e de estoque com etiqueta.
- Fichas técnicas, fotos de produto/embalagem, vídeos, link para o fabricante e buscas em japonês (Amazon JP, Rakuten, Yahoo! Shopping, YouTube).
- Expansão futura: micro metal jigs, plugs de light game, micro metal vibes/blades e rigs de arremesso longo.

## Decisões de 24/12/2026 (Nik)
- **Endereço:** `ajing.jigpedia.com`, Custom domain exato no `wrangler.jsonc` deste projeto (nunca rota `*.jigpedia.com/*`).
- **Objetivo:** educar, informar e ajudar a achar os produtos à venda no Japão.
- **Fotos:** uma foto do produto (cor principal) e, quando houver, a embalagem. Não mostrar todas as cores: para ver as outras, o link "Ver no fabricante". Fonte preferida: página oficial do fabricante; API só se faltar foto e depois de conferir os termos de uso.
- **Hospedagem das fotos:** bucket R2 próprio, com endereço de um nível só (por exemplo `fotos-ajing.jigpedia.com`); R2 não conta no limite de arquivos do site.
- **Para que serve:** cada ficha traz alvo (aji, mebaru, light rock etc.), situação de uso e pareamento jighead + worm, **sempre com fonte**; sem fonte, "não informado".
- **À venda no Japão:** primeiro, botões de busca em japonês (Rakuten, Amazon JP, Yahoo! Shopping, YouTube) montados a partir do nome em japonês; sem API, sem afiliado, sem preços. Depois, se o Nik quiser, busca ao vivo reaproveitando `src/lib/garimpo-core.js` do Jigpedia.

## Pontos em aberto (decidir com o Nik antes de construir)
1. Nome de exibição do painel (o endereço está decidido; "Ajing Lab" já é o nome do jogo).
2. Tecnologia (a sugestão é a mesma do Jigpedia: Astro estático em Cloudflare Workers, dados em JSON).
3. Direitos de imagem das fotos oficiais, a conferir marca a marca.
4. Idiomas: PT, EN e JA como no Jigpedia, ou só PT e EN no começo.

## Etapas propostas
1. **Dados:** transformar o inventário do relatório em JSON (`data/marcas/`, `data/produtos/`), com campo `fonte` e `verificado` em cada URL. Verificar cada URL por HTTP e por conteúdo (páginas de erro com status 200).
2. **Modelo:** definir os campos de ficha (material, tamanho, peso, quantidade por pacote, foco, cores) e de pareamento jighead + worm.
3. **Protótipo:** lista com filtros (tipo, material, foco, peso/tamanho, descontinuado), ficha e busca; prévia para o Nik aprovar o layout.
4. **Publicação:** Worker próprio e Custom domain exato; só então ligar o link no menu do Jigpedia.

## Cuidados com os dados do relatório
- Os links individuais de produto não foram verificados; só catálogos e algumas fichas.
- Marcas citadas sem URL oficial (BG/BackLash, Maria descontinuada) ficam sem link até haver fonte.
- Lista de marcas e modelos de 2026 deve ser reconferida contra os sites oficiais antes de publicar.

## Fotos no R2 (25/12/2026)
- Bucket `ajing-fotos` (conta Cloudflare do dono), domínio público `fotos-ajing.jigpedia.com` (Custom domain exato do bucket; nenhuma rota `*.jigpedia.com/*`).
- Chave: `<marca>/<id>.webp`. As 13 fotos da DUO TETRA WORKS foram enviadas; o manifesto `data/fotos-manifesto.json` guarda origem, assinatura e data.
- Certificado e propriedade do domínio ficaram "pending" logo após a criação; conferir `status` antes de usar no site.

## Decisões de 25/12/2026 (Nik)
- **Nome da seção:** Light Game (dentro do Jigpedia). O repositório continua `Ajing`.
- **Idiomas:** os mesmos do Jigpedia: português (raiz), inglês (/en/) e japonês (/ja/).
- **Publicação:** o site pode ficar público a qualquer momento, mesmo incompleto.
- **Home do Jigpedia:** não mexer agora. O link no menu só entra quando o Nik achar o site pronto.
- **Imagens e textos:** qualquer imagem serve; traduções em português feitas por Claude (a revisar). Imagens públicas em `fotos-ajing.jigpedia.com`.
- **Falta:** home da seção Light Game (prévia antes de construir), Worker `ajing`, Custom domain exato `ajing.jigpedia.com`, conexão do repositório à Cloudflare (feita pelo Nik no painel; o token da sessão não tem permissão para domínios nem para builds).

## Rotina automática de marcas (25/12/2026, decisão do Nik)
Marca concluída: relatório curto e **segue direto para a próxima, sem pedir confirmação**, até acabar a lista. Só parar se algo bloquear (site com 403, captcha, marca estrangeira, dúvida de dados). Por marca: coletar páginas oficiais, extrair, baixar fotos (coletar-fotos.py), traduzir (data/traducoes.json), subir ao R2, atualizar a prévia (montar-prototipo.py), publicar a prévia com as imagens novas, commit e push na main. Só marcas japonesas (JDM). Concluídas (25/12/2026): 34, Dream-Up, Clear Blue, Issei, Yarie, Aqua Wave, Gamakatsu/Yoihime, Azzurro, Bait Breath, BlueBlue, Magbite, Monsoon, Progre, Reins, Owner, odz/Dohitomi, Arukazik, Jungle Gym, Mizar. Pendentes: BG Backlash e Maria/Yamaria (sem site oficial na lista, buscar ou dispensar); bloqueadas (aguardam o Antigravity): Shimano, Decoy/Katsuichi.


## Mudança de rumo (25/12/2026, Nik)
Daqui por diante: só marcas grandes, famosas, comerciais e fáceis de achar à venda. Diferença para o Jigpedia (enciclopédia): o Ajing serve para aprender a comprar e usar. Sem GPT/Gemini: a pesquisa é feita direto nos sites oficiais. Nova categoria: plugs/minnows (tipo `plug`). Ordem: Smith (feito), Daiwa, Jackall, Major Craft, Duo, Apia, Bassday, Ima.

## Home do Light Game (25/12/2026)
Prévia criada (artefato "Light Game — prévia da home"), gerada de `ferramentas/home-lightgame.html`. Seções: hero, 3 passos (aprender, escolher, comprar), tipos de isca, por peixe, destaques, marcas, como achar à venda no Japão. Aguardando aprovação do Nik antes de virar página real. Nomes de marca unificados na prévia do catálogo (DAIWA, JACKALL, MAJOR CRAFT).

### Home v2 (25/12/2026, pedido do Nik)
Removidos: seção Aprender, peixes, números e passos. Home simples: tipos de isca, marcas, cards com link do fabricante e das lojas do Japão (Rakuten, Amazon, Yahoo!), busca. Fonte: `ferramentas/home-lightgame.html`.

### Home aprovada (26/12/2026, Nik)
Home v3 (busca, tipos, marcas, cards com links, ficha flutuante) aprovada pelo Nik. Próximo: montar o site real (Astro, PT na raiz, /en/ e /ja/), com todas as 415 iscas. Análise de UI/UX do Antigravity pendente (docs/PROMPT-ANTIGRAVITY-HOME.md).

### Home v4 (26/12/2026, aprovada pelo Nik: card com links)
Visual do Jigpedia atual, 419 iscas, contagens pelo filtro ativo, chips de tipo, seletor de marca no celular. Card mantém o link do fabricante e três lojas; a ficha tem também o YouTube. Fonte: `ferramentas/home-v4/` (substitui `ferramentas/home-lightgame.html`). Gerar com `python3 ferramentas/home-v4/montar.py prototipo-home` (fotos direto do R2). Auditoria: `docs/AUDITORIA-UI-HOME.md`.

### Regra do Nik (26/12/2026): Rudie's sempre entra
Rudie's (rudies.co.jp) entra no catálogo mesmo sendo marca menor. Relatórios do GPT (jigheads e micro plugs) servem como mapa de nomes e endereços; cada ficha é conferida na página oficial.

- GPT relatório de metal jigs (26/12): 21 itens conferidos nas páginas oficiais entraram (metal-light.json). Faltam: APIA Seiryu Bits (navegador), Evergreen Chum Jig, Brassvy, Breaden Metalmaru, DAISO, Aqua Wave, Ocean Ruler, ima Gun Kichi, Jazz, Xesta, Lumica, Five Star, Runa Hisano, Dragon.

- Regra do Nik (26/12): metal jigs entram só até 9 g (SeaRide Mini 3/6/9 g; After Burner Mini 3/5/7 g). Rigs e peças (snaps, sinkers, floats, líderes) fora do escopo por ora.

## Fase 0 — dados consolidados (26/12/2026)
Dado único do site em `data/consolidado/iscas.json`, gerado por `ferramentas/consolidar.py`. Detalhes e pendências em `docs/FASE0-DADOS.md`.
Aguarda aprovação do dono antes de começar a Fase 1 (Astro).

# Ecossistema do autor (Jigpedia, Light Game, Ajing Lab, Bora 2.0)

Projetos independentes, cada um com repositório e Worker próprios, na mesma conta Cloudflare (plano gratuito). Este repositório é o **Light Game** (`nagramos/Ajing`).

| Projeto | Repositório | Worker | Endereço |
|---|---|---|---|
| Jigpedia | `nagramos/projeto-jig` | `projeto-jig` | `jigpedia.com` |
| Light Game (catálogo de iscas leves para aji e mebaru; neste repositório, "Ajing") | `nagramos/Ajing` (público) | `ajing` | `ajing.jigpedia.com` (PT na raiz, `/en/`, `/ja/`) |
| Ajing Lab (jogo de pesca de ajing, MacroJig) | `nagramos/ajing-lab` (privado) | `ajing-lab` | `ajinglab.jigpedia.com` |
| Bora 2.0 (carta tática costeira: maré, vento, ondas, batimetria) | `nagramos/bora-v2` (privado) | `bora-v2` | `bora.jigpedia.com` |

## Quem é quem
- **Light Game** é o catálogo (488 iscas, 37 marcas; site Astro estático; fotos no R2 `ajing-fotos`, em `fotos-ajing.jigpedia.com`). **Ajing Lab** é o jogo. Nos textos, dizer sempre "catálogo Light Game" e "jogo Ajing Lab" para não confundir.
- **Bora 2.0** é o app de maré, vento e ondas (PWA instalável).
- O **Jigpedia** só aponta para os três: menu, home, rodapé e as páginas `/jogos/ajing-lab/` e `/app/bora/`. O Jiglab antigo está desligado. O mapa completo de links e selos "Novo" está em `docs/ECOSSISTEMA.md` do `projeto-jig`.

## Regras comuns
- Cada subdomínio é um Custom domain EXATO, configurado no Worker do próprio projeto. NUNCA criar rota `*.jigpedia.com/*` ou `jigpedia.com/*` para outro Worker, nem Custom domain no apex `jigpedia.com`: isso tira o Jigpedia do ar.
- Não comprar domínio nem usar "Onboard domain" para subdomínios de `jigpedia.com`: a zona já está na conta Cloudflare.
- O limite de 20.000 arquivos por versão e a regra do R2 `fotos.jigpedia.com` valem só para o Jigpedia.
- Push em `main` publica sozinho (Workers Builds): trabalhar em branch e abrir PR; merge só quando o dono pedir.
- Nunca mostrar e-mail do dono nos sites nem em repositórios públicos; contato é pelo Instagram @MacroJig.
- Antes de mexer em um projeto, dizer qual projeto está em jogo.
- Neste projeto: `wrangler.jsonc` com `routes: [{ "pattern": "ajing.jigpedia.com", "custom_domain": true }]` (Custom domain exato). Fotos novas vão para o R2 `ajing-fotos` (`fotos-ajing.jigpedia.com`); a sessão de IA não escreve no R2. Este repositório é público: nada de dados pessoais, chaves ou tokens.

## Histórico
- 2026-12: Light Game no ar em `ajing.jigpedia.com` (PT, EN e JA), com Custom domain exato no `wrangler.jsonc`.
- 2026-12-26: o Jigpedia passa a apontar para o Light Game no menu, na home (hero e faixa "Novo") e no rodapé. Os números e as fotos da faixa ficam fixos em `src/lib/lightgame.js` do `projeto-jig`: avisar o Nik para atualizar quando o catálogo crescer.

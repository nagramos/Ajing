# CLAUDE.md — Ajing (painel Light Game)

Projeto do Nik, independente do Jigpedia (nagramos/projeto-jig), do Bora e do Ajing Lab (o jogo). Antes de começar uma conversa, dizer qual projeto está em jogo.

Regras permanentes:
- Responder em português, com relatório do que entrou, do que ficou de fora e por quê.
- Trabalhar em branch e abrir PR; merge só quando o Nik disser "merge N". (Exceção desta fase 0: o repositório acabou de nascer e o Nik autorizou o push direto na `main` para o primeiro commit.)
- Não inventar dados. Cada produto precisa de fonte verificável (página oficial do fabricante). URL individual não verificada fica marcada como "não verificada"; nunca montar endereço por palpite.
- Nunca contornar captcha, 403, 429 ou 503. Sites bloqueados vão para uma lista de pendências.
- Nunca mostrar e-mail do Nik no site. Este repositório é público: nada de dados pessoais, chaves ou tokens.
- Mostrar prévia e discutir antes de mudar layout.
- Nunca criar rota `*.jigpedia.com/*` ou `jigpedia.com/*` para o Worker deste projeto, nem Custom domain no apex jigpedia.com. O endereço do painel é um Custom domain EXATO de subdomínio, configurado no `wrangler.jsonc` deste projeto (ver docs/ECOSSISTEMA.md no repositório projeto-jig).
- Não vender nem usar link afiliado sem decisão explícita do Nik (o Jigpedia não vende nada).

Site (Astro): ver docs/FASE1-SITE.md e docs/FASE2-EN-MINIS.md. Idiomas: PT (raiz), EN (`/en/`), JA (`/ja/`). Miniaturas: `npm run minis` depois de trocar foto.
- Comandos: `npm run build` (gera `dist/`; o Worker publica essa pasta), `npm run dev`, `npm run validar` (dados) e `npm run dados` (regenera `data/consolidado/`).
- O site lê só `data/consolidado/*.json`. Nunca editar esses arquivos à mão: mude `data/produtos`, `traducoes.json` ou as ferramentas e rode `npm run dados`.
- PT na raiz, EN em `/en/`, JA em `/ja/`. Toda frase nova de interface entra em `src/lib/i18n.js` nos três idiomas no mesmo PR.
- Limite de 20.000 arquivos por versão: conferir `find dist -type f | wc -l` antes de PR que adicione páginas.

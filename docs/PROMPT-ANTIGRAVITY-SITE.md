# Prompt para o Antigravity — análise e ideias para o site Ajing (Light Game)

Copie tudo abaixo da linha e cole no Antigravity.

---

Você vai analisar e propor ideias para o **Ajing (Light Game)**, um site novo, parte do ecossistema Jigpedia, que será o catálogo de iscas de light game (aji e mebaru) de marcas japonesas (JDM). **Não altere nenhum arquivo.** Entregue só a análise, em português, num arquivo `docs/ANALISE-ANTIGRAVITY-SITE.md` dentro do repositório `nagramos/Ajing` (se não puder gravar, entregue no chat).

## 1. Onde está o contexto (leia antes de opinar)

**Repositório do Ajing** (público): https://github.com/nagramos/Ajing
- `CLAUDE.md` — regras do projeto (não inventar dados, sem links de venda/afiliado, sem e-mail do dono, domínio exato).
- `docs/PLANO.md` — decisões do dono, escopo e histórico.
- `docs/AUDITORIA-UI-HOME.md` — auditoria de UI já feita (compare com a sua).
- `docs/PROMPT-ANTIGRAVITY-HOME.md` — o pedido anterior que você recebeu sobre a home.
- `prototipo-home/` — home v4 aprovada (abra `index.html`; dados em `dados.js`, 488 iscas, 37 marcas).
- `prototipo/` — catálogo completo de prévia.
- `data/produtos/*.json` — um arquivo por marca (campos: id, marca, tipo, nome, nomeJa, url, fotoOrigem, descricaoJa, resumo{tamanho, pesoG, anzol, pecas, precoMin, precoMax}); `data/traducoes.json` (PT); `data/fotos-manifesto.json` (fotos no R2: https://fotos-ajing.jigpedia.com/<marca>/<id>.webp).
- `ferramentas/home-v4/` — gerador da home (modelo.html, montar.py, pacotes.js).

**Histórico e padrão visual do Jigpedia** (repositório `nagramos/projeto-jig`):
- `CLAUDE.md` e `docs/ECOSSISTEMA.md` — regras de domínio, Worker e rotas (leia antes de sugerir qualquer coisa de domínio ou deploy).
- `docs/guia-de-trabalho.md` — fluxo de trabalho, limite de 20.000 arquivos por versão, fotos no R2.
- `.claude/skills/jigpedia-ui/SKILL.md` — padrão de interface do Jigpedia (atenção: partes desatualizadas; o site real hoje usa fundo washi `#f7f5f0`, linhas `#d8d3c8`, fonte Plus Jakarta Sans, cabeçalho claro, cards 4:3 — confira em `src/styles/global.css`).
- `src/` (Astro), `src/lib/i18n.js` (PT, EN, JA), `src/components/` (JigCard, SecaoCab) e as páginas de marca (`src/views/Fabricante.astro`).
- Histórico de PRs e commits (merge de PRs 390, 391, 392 etc.) mostra as decisões do dono e o que ele rejeitou.

**Prévias vivas** (abra no navegador, 390 px e 1280 px):
- Catálogo: https://claude.ai/artifact/EJQ9d3f4GmFbCNmEzhEyuV
- Home v4 (versão anterior, v3): https://claude.ai/artifact/Ma2dnj42qrZw745NefduLp

## 2. O que o site é e o que não é

- Endereço futuro: `ajing.jigpedia.com` (Worker próprio; **não** é o jogo Ajing Lab, `ajinglab.jigpedia.com`).
- Idiomas: PT na raiz, `/en/` e `/ja/`.
- É uma **enciclopédia para aprender, comprar e usar**: o visitante escolhe marca e tipo de isca, vê o card, abre a ficha (foto, para que serve, medidas, resumo em PT, texto original em japonês) e vai ao site do fabricante ou às buscas japonesas (Rakuten, Amazon JP, Yahoo! Shopping, YouTube).
- **Sem loja, sem preço de varejo, sem link de afiliado.** Só preço de tabela do fabricante quando existir.
- Escopo do catálogo: worms, jigheads, plugs/minnows e metais/vibração, só marcas JDM, só aji e mebaru; metais só até 9 g. Rigs e peças (snaps, sinkers, floats, líderes) ficam fora por ora.
- Dados: ~490 produtos, 37 marcas, uma foto por produto.
- O dono quer **mais simples e mais direto que o Jigpedia**. Decisões dele: sem "aprender", sem filtro por tipo de peixe na home, home só com seleção de iscas e fabricantes; marca + tipo + card + links do fabricante e das lojas no Japão.
- Restrições: site estático (Astro, Cloudflare Workers), 20.000 arquivos por versão, fotos no R2, nada de e-mail do dono.

## 3. O que eu quero de você

1. **Análise crítica da home v4** (`prototipo-home/`) e do fluxo catálogo → ficha, comparando com a sua leitura do Jigpedia real. O que já está bom, o que falha no celular (390 px), o que é desnecessário.
2. **Ideias novas e específicas para este site** (não genéricas). Para cada ideia: o problema que resolve, como fica na tela (descrição curta ou wireframe em texto), custo de implementação (baixo/médio/alto) e risco. Pense em:
   - Como um pescador iniciante acha a isca certa sem entender japonês (nome comum primeiro, japonês embaixo).
   - Como comparar iscas parecidas (peso, tamanho, tipo) sem virar tabela pesada.
   - Como o botão de busca no Japão deve funcionar (termos japoneses prontos por isca, por marca) sem virar link de afiliado nem de loja específica.
   - Navegação por marca (37 marcas) e por tipo no celular.
   - Ficha mais útil: "para que serve", faixa de peso, como pescar, marcas equivalentes.
   - SEO e idiomas: estrutura de URLs para PT/EN/JA, dados estruturados, páginas de marca e de tipo.
   - Desempenho: 490 fichas × 3 idiomas dentro do limite de arquivos; o que gerar estaticamente e o que carregar sob demanda.
3. **O que cortar** do Jigpedia (o que não deve ser copiado para o Ajing) e o que reaproveitar (tokens, componentes, padrões).
4. **Riscos** (dados faltando, fotos fracas, traduções "a revisar", marcas bloqueadas como Shimano, Decoy e APIA).
5. **Proposta de estrutura do site**: lista de páginas/rotas, componentes e ordem de construção em fases (MVP primeiro), indicando o que depende de decisão do dono.
6. **Perguntas** que você precisa que o dono responda antes da construção (no máximo 8, objetivas, com sua recomendação).

## 4. Formato da entrega

Documento em Markdown, em português, com seções numeradas, tabela de ideias priorizadas (impacto × esforço) e uma recomendação final de "o que construir primeiro". Seja direto: sem introdução longa, sem repetir o que já está nos documentos.

## 5. Regras

- Não invente dados de produto nem de marca. Marque tudo que for suposição.
- Não contorne bloqueios de site (403, captcha). Não proponha links de afiliado nem de loja.
- Nunca mostre o e-mail do dono.
- Não crie rotas `*.jigpedia.com/*` nem Custom domain no apex; o Ajing usa o domínio exato `ajing.jigpedia.com`.
- Não altere código nem dados; só leia e escreva a análise.

# Pedido de análise de UI/UX — home do Light Game

Repositório público: https://github.com/nagramos/Ajing (branch `main`)
Página para analisar: `prototipo-home/index.html` (abrir direto no navegador; as imagens estão em `prototipo-home/img/`).
Capturas prontas: `prototipo-home/captura-desktop-1280.png` e `prototipo-home/captura-celular-390.png`.
Regras do projeto: `CLAUDE.md` e `docs/PLANO.md`. Visual herdado do Jigpedia (tokens em `ferramentas/home-lightgame.html`, bloco `:root`).

## Prompt

Você é um(a) designer de UX/UI sênior, com experiência em catálogos de produtos e comparadores de loja. Analise a home do Light Game (prévia em `prototipo-home/index.html`) e entregue uma auditoria prática. Não altere os arquivos do repositório: só analise e proponha.

Contexto: o Light Game é um guia de iscas de pesca leve (aji e mebaru) de marcas japonesas. A função do site é só esta: o visitante escolhe o tipo de isca e a marca, vê o card da isca e vai ao site do fabricante ou a uma loja do Japão (Rakuten, Amazon JP, Yahoo! Shopping) para comprar. Não vendemos nada, não há afiliado e não mostramos preço de loja. O público inicial lê português e vai comprar no Japão. A versão final terá PT, EN e JA, e 415 iscas de 29 marcas (a prévia mostra só 82). A home precisa ser simples e objetiva.

Faça, nesta ordem:
1. Abra a página em 390 px e em 1280 px e confira: rolagem lateral, imagens quebradas, botões com menos de 44 px de altura, contraste, foco visível por teclado.
2. Avalie o caminho "chegar, achar a isca, ir comprar": quantos toques e o que atrapalha. Diga se a ordem (busca, tipos, marcas, cards) é a melhor.
3. Avalie o card: hierarquia, tamanho da foto, nome, medidas, os quatro links (fabricante, Rakuten, Amazon, Yahoo!). O rótulo "Comprar no Japão" é claro? Os botões de loja parecem botões? Qual a melhor ordem e peso visual?
4. Avalie as 29 marcas como botões: é melhor lista rolável, menu, ou outro padrão? Como lidar com 29 marcas no celular e com nomes longos?
5. Avalie filtros: tipo e marca podem ser combinados; o estado ativo é claro? O visitante sabe como limpar? Há resultado vazio útil?
6. Avalie fotos: fundos pretos, embalagens e iscas muito pequenas em fundo branco. Sugira um tratamento de enquadramento que não edite o produto.
7. Pense em japonês e inglês: textos mais longos quebram o layout? Os links de loja funcionam com o nome em japonês?
8. Liste mudanças priorizadas (alto impacto e baixo esforço primeiro), cada uma com o motivo, o trecho da tela e, se ajudar, um esboço em HTML/CSS ou um mockup. Separe "corrigir agora" de "ideias para depois".

Restrições: não propor links de afiliado, preços de loja, seção "Aprender", filtro por peixe, nem marcas de fora do Japão (decisões do dono). Não propor mudar a home nem o menu do Jigpedia. Linguagem simples, em português. Entregue em um arquivo `docs/ANALISE-UX-HOME.md` ou em resposta na conversa, como preferir.

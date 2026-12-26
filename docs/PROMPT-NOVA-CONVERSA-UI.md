# Prompt para abrir uma nova conversa e rodar a UI/UX do Jigpedia no Light Game

Abra uma sessão nova do Claude Code neste repositório (nagramos/Ajing, branch main). A skill `jigpedia-ui` já está em `.claude/skills/jigpedia-ui` e carrega sozinha.

## Prompt

Use a skill jigpedia-ui. Faça uma análise total de UI e UX da home do Light Game em `prototipo-home/index.html` (gerada de `ferramentas/home-lightgame.html`), igualando o padrão visual do Jigpedia no desktop (1280 px) e no celular (390 px).

Problemas já vistos pelo dono, a corrigir:
1. No celular, os botões de tipo (Worms, Jigheads, Plugs, Metal e vibração) são enormes. Devem ser compactos (uma linha rolável ou chips pequenos).
2. Os botões de marca ocupam muita altura no celular (29 marcas em várias linhas). Propor lista rolável ou seletor.
3. Os números de cada tipo e de cada marca devem refletir o filtro ativo (ex.: marca JACKALL selecionada, os tipos mostram só as iscas do JACKALL; tipo selecionado, as marcas mostram só as daquele tipo).
4. A prévia mostra uma amostra de 82 das 419 iscas, então os números não batem com os cards e "Mostrar mais" não traz nada. O correto é a home usar todos os dados (data/produtos/*.json) e todas as fotos.

Entregue: auditoria (o que funciona, o que quebra o padrão, o que falha no celular, com capturas), depois a prévia corrigida em artifact para o dono aprovar. Não mexa na home nem no menu do Jigpedia. Regras: `CLAUDE.md` e `docs/PLANO.md`. Responda em português.

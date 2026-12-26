# Fase 0 — higienização e consolidação dos dados

Parte do plano aprovado em `docs/ANALISE-ANTIGRAVITY-SITE.md` (decisão 7: fonte única de dados).
Resultado: um único arquivo que o site vai ler, gerado e validado por script a partir de `data/produtos/*.json`.

## Como rodar

```bash
python3 -I ferramentas/consolidar.py            # gera data/consolidado/* e valida (sai com erro 1 se algo trava)
python3 -I ferramentas/consolidar.py --validar  # só valida, não grava
python3 -I ferramentas/fase0-correcoes.py       # correções pontuais (idempotente; já aplicadas, fica como registro)
```

## Arquivos

| Arquivo | Para quê |
|---|---|
| `data/produtos/*.json` | Fonte por marca (o que a página oficial diz). Única entrada humana de dados. |
| `data/traducoes.json`, `data/fotos-manifesto.json` | Texto em PT e fotos no R2 (agora com `fundoEscuro` e `fundoCor`). |
| `ferramentas/itens.py` | Normaliza cada marca (spec, preço, alvo, termo de busca em japonês). Não depende mais de `/tmp` nem de `prototipo/index.html`. |
| `ferramentas/lib_dados.py` | Higienização: texto japonês, spec JP→PT (glossário fixo), preço, linha do card. |
| `ferramentas/consolidar.py` | Junta tudo, valida e grava `data/consolidado/`. |
| `data/consolidado/iscas.json` | **Dado único do site**: 488 iscas já higienizadas (chave, rota, marca, tipo, spec em PT, `resumoCard`, `pt`, `ja`, `jaCurto`, foto R2, fundo escuro, notas). |
| `data/consolidado/marcas.json` | 37 marcas com contagem por tipo. |
| `data/consolidado/pendencias.json` | Avisos que não travam, para revisão humana. |

A home v4 (`ferramentas/home-v4/montar.py`) e a prévia do catálogo agora saem do mesmo dado. `prototipo/index.html` deixa de ser intermediário.

## O que a validação trava (erro)

Chave duplicada · tipo inválido · sem nome/nome em japonês · URL do fabricante inválida · sem termo de busca · sem foto no R2 · sem texto em PT ·
japonês solto na spec · rodapé/menu na descrição japonesa · nota de imposto repetida no preço · metal ou vibração acima de 9 g.
Estado atual: **0 erros**.

## O que mudou nos dados

| Item da análise | Situação |
|---|---|
| 92 campos de spec em japonês | **0 restantes.** Glossário fixo (elastômero, PVC, sinking/flutuante/suspending, tipos de anzol). Nome próprio fica entre parênteses, ex.: `Sakusasu (サクサス)`. |
| 3 textos da DUO com lixo | Na prática eram 4 descrições da DUO com rodapé do site: GRAPPER, BOKEBOKE, MOVVY e Toto Fat (esta no `duo-plug`). MOVVY e GRAPPER traziam a lista de reportagens ("STAFF REPORT"); BOKEBOKE, o menu ("CEOダイアリー"). Cortados. Também saiu a tabela colada em 3 descrições da Daiwa e `PRODUCT MOVIE` na TICT Azisuta. |
| `(com imposto) (c/ imposto)` | Não existe mais no dado atual (já corrigido antes). A validação passa a barrar o problema e o normalizador está em `lib_dados.normalizar_preco`. |
| 26 cards sem medida | **4 restantes** (Azzurro AZW-H, AZW-F, Light Premium e Premium Long: a fonte não traz medida). 22 resolvidos: parte com medida, peso ou anzol lidos nas páginas oficiais, parte pela linha de reserva do card (anzol, embalagem, variações). |
| Fotos de fundo escuro | A análise citava 6 plugs da JACKALL. Medindo a borda de todas as fotos: **71 fotos** (os 6 plugs incluídos) têm fundo escuro. Ficam marcadas no manifesto com `fundoEscuro` e `fundoCor` (cor média da borda). Aplicar o fundo é Fase 1. |
| Chibiuo 42 (14 g) | **Confirmado na página oficial** (`標準自重 14`, nas 9 cores). Mantido, com nota de revisão (valor alto para 42 mm). |
| Dual Beam `2 / 500 pol.` | Era bug do extrator: 3 cores vêm com células em branco e duas foram juntadas numa linha. Tabela refeita (16 cores); resumo correto: 2 pol., 10 unid., elastômero, ¥500. |
| 8 itens sem texto japonês | 4 preenchidos (Arukazik Jack Upper, Jack Upper HW, Round Rock, Multi Rock, com tradução PT nova). Restam 4 (Reins j114 e w582, Arukazik Nama Jako PT e ST). |
| DUO SnipHead e PeasHead | Tamanhos SS–L e faixa de peso estavam só no texto; agora na spec (o campo de anzol guardava a lista de tamanhos). |

## Pendências (em `pendencias.json`, nada disso trava)

- **Medida ausente** (4): Azzurro AZW-H, AZW-F, Light Premium, Light Premium Long.
- **Texto japonês ausente** (4) e **texto PT provisório** (2: Nama Jako PT e ST dizem "preencher depois").
- **Fotos pequenas** (7, lado maior < 350 px): Xesta Velvet Star 2022 e Ajing Needle 2022, Bait Breath Needle Real Fry e Fish Tail Ringer, Reins w603 e w641, Tackle House Shores Jig.
- **Fotos muito largas** (34, proporção > 3:1) e várias fotos que são banner ou foto do peixe, não do produto. Exigem decisão de foto, não de código.
- **Escopo para o dono decidir:** 16 itens com alvo fora de aji/mebaru (rockfish, kurodai/chinu, modelos de bass Keitech) e 3 jigheads acima de 9 g (Issei Neuo Dama Spin 10–28 g, Aqua Wave A.W. Lock Head até 10 g, Owner Wangan Pro Head até 10 g). A regra de 9 g do dono vale para metal e vibração; para jigheads não há regra escrita.
- **Links só em http** (8, todos Bait Breath): o site do fabricante não responde em https.
- **Texto PT curto** (1): Jackall Tide Ring Head, porque a fonte oficial coletada só diz "亜鉛素材" (zinco).
- **Preço**: 141 sem preço de tabela (não coletado ou preço aberto). Não é erro; a ficha mostra "não informado".
- 3 fotos no manifesto sem isca no catálogo (Ecogear iwashi_head, 3d_jig_head, power_dart_head).

## Regras mantidas

Nada inventado: só valores lidos nas páginas oficiais (arquivos brutos em `ferramentas/brutos/`, fora do git); traduções novas marcadas "tradução livre, a revisar";
sem link de venda nem afiliado; nenhum bloqueio contornado.

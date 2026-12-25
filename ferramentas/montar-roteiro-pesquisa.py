# Gera docs/prompts-pesquisa.md e a página do roteiro (checklist + prompts com botão copiar).
import json, html, sys
OUT = sys.argv[1] if len(sys.argv) > 1 else 'prototipo/roteiro.html'
JDM = """JDM ONLY. I want ONLY lures and tackle from JAPANESE brands (JDM: Japanese domestic market). Reject every foreign brand, even when it is sold in Japan or has a Japan distributor or a "Japan" site (for example Berkley, Rapala, Storm, Savage Gear, Z-Man, Gulp, Keitech-licensed copies made abroad, and any Chinese or Korean generic). Reject products that are made for export only and are not sold in Japan. A brand counts only if it is a Japanese company. If you are not sure the company is Japanese, mark "origin not confirmed" and put it in the doubts list."""
P0 = f"""You are a research assistant for a Japanese light-game fishing catalog (ajing, mebaring, light rockfish, small-fish lure fishing in Japan). I will give you one product category per conversation. Your job is to find EVERY product that exists, not only the famous ones.

Standing rules for this whole conversation:
0. {JDM}
1. Search mainly in Japanese. Use Japanese product terms (for example ワーム, ジグヘッド, マイクロミノー, メタルジグ, ライトゲーム, アジング, メバリング, ロックフィッシュ, 小型, 極小). English is only a fallback.
2. Source priority: (a) the manufacturer's official Japanese site or official PDF catalog, (b) major Japanese retailers (Rakuten, Amazon.co.jp, Yahoo! Shopping, Tsuribito, Fishing Max, Yamashita), (c) Japanese fishing magazines and blogs.
3. NEVER invent a brand, model, size, weight or URL. If you cannot find a value, write "not found". Every row needs at least one link you actually opened.
4. Cover small, regional, shop-brand and discontinued-but-still-sold products. Do not stop at the first page of results. Keep going until you run out of new items.
5. One model per row. If a model comes in several sizes or weights, keep one row and list all of them.
6. Keep product and brand names as written by the manufacturer (Japanese plus romaji). Write everything else in English.
7. No opinions or rankings. Only facts with sources.
8. Output format, always a Markdown table with exactly these columns, in this order:
Brand | Model (EN/romaji) | Model (JA) | Category | Size / weight | Target fish (as stated by the maker) | Official product URL | Source URL | Confidence (high / medium / low)
9. At the end of every answer add two lists: "Brands I could not cover and why" and "Things I am unsure about".

Confirm you understood, then wait for the category."""
TAIL = "\nOnly Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table."
CATS = [
 ("1", "Worms e soft baits", "CATEGORY: soft baits and worms for light game in Japan.\nInclude all shapes, not only the straight worm: straight, ring, shad tail, curly tail, grub, pin tail, twin tail, shrimp or crustacean imitation, crab, bug, nymph, fish-shaped (shirasu, small baitfish), creature, floating elastomer, scented or \"aged\" baits (熟成), biodegradable and salted baits. Size range: roughly 0.5 to 3.5 inch (about 12 to 90 mm), made for aji, mebaru, kasago, small chinu, kamasu, kisu, small hirame and similar light-game targets.\nDo NOT include large bass, seabass, squid-jig or offshore soft baits."+TAIL),
 ("2", "Jigheads e anzóis", "CATEGORY: jigheads and light-game hooks for light game in Japan.\nInclude: round, bullet, dart, swim, wide-gape, finesse and \"kake\" style jigheads for ajing, mebaring and light rockfish; tungsten, lead, tin and zinc heads; weight range about 0.2 g to 5 g (also the heavier bachikon aji heads up to about 10 g); bachikon heads; weedless or rock-guard jigheads; plus assist hooks, single hooks and replacement hooks made for small light-game plugs.\nGive hook size and wire thickness when stated, and any special coating (fluorine, PTFE, etc.).\nDo NOT include heavy jigheads for seabass, grouper or offshore (above about 10 g) unless the maker sells them as light game."+TAIL),
 ("3", "Micro plugs e micro minnows", "CATEGORY: micro plugs for light game in Japan.\nInclude: micro minnows, small sinking pencils, floating and suspending minnows, small shad-type plugs, small vibration plugs, small crankbaits, small poppers and surface plugs, and small heavy-sinking plugs used for mebaring, ajing, chinu, kasago, small seabass and similar light game.\nSize range: about 20 mm to 70 mm, and about 0.5 g to 8 g.\nFor each row also give length, weight, action type (floating, suspending, slow sinking, sinking) and whether it is made for night or day.\nDo NOT include large seabass plugs or plugs above about 70 mm."+TAIL),
 ("4", "Micro jigs de metal", "CATEGORY: micro metal jigs and small casting jigs for light game in Japan.\nInclude: metal jigs, small slow jigs, micro spoons and small casting jigs of about 1 g to 10 g (up to about 14 g only if sold for light game, shore light game, mebaring or aji). Targets: aji, mebaru, small saba, fish feeding on iwashi, kisu, small hirame, finger-size tachiuo and similar.\nGive weight, length, color count if stated, and whether it is made for casting from shore."+TAIL),
 ("5", "Vibração e lâminas", "CATEGORY: micro metal vibration lures, blade baits and small lipless lures for light game in Japan.\nInclude: small metal vibrations, tungsten vibration lures, small blade baits, spin tails, small spinners and tiny spoons, all around 1 g to 10 g and 20 mm to 60 mm, sold for mebaring, ajing, chinu, kasago, kamasu and small seabass."+TAIL),
 ("6", "Rigs e acessórios", "CATEGORY: ready-made rigs and rig parts for light game in Japan.\nInclude: Carolina and Texas rigs for light game, split-shot rigs, drop-shot rigs, float rigs and float-rig sets for mebaring, small sinkers (tungsten and lead, about 0.3 g to 5 g), split shot, bullet weights, light-game swivels and snaps, ready-made fluorocarbon leaders, bachikon rig sets (胴突き), light tenya rigs and pre-rigged soft bait sets."+TAIL),
 ("7", "Iscas de outras pescarias usadas em light game", "CATEGORY: lures that Japanese anglers use for light game but that belong to other fishing styles.\nInclude: small tai-rubber heads and small tenya, small squid jigs (egi) of size 1.0 to 2.0, small ika-metal sinkers and drop-style rigs, small kisu or hirame lures, tiny chinu lures such as rubber jigs, bug baits and crustacean baits, light rockfish rubber baits, and small eel or sandworm imitations.\nFor each row state the original fishing style and which light-game target the maker mentions."+TAIL),
 ("8", "Marcas pequenas, regionais e de loja", "CATEGORY: small, regional and shop-brand makers of light-game lures in Japan.\nList every small Japanese brand, handmade maker, regional brand, tackle-shop private brand and independent builder that sells light-game lures in Japan (worms, jigheads, micro plugs, micro jigs, small spoons and rigs). Include makers that sell only through their own site, Rakuten, Amazon.co.jp or Instagram.\nFor each brand give: brand name (JA and romaji), home page or shop URL, what they make, and 3 to 10 of their model names with links.\nOutput two tables: first the brands (Brand | Name JA | URL | What they make | Source URL | Confidence), then the models table with the standard columns from Step 0.\nOnly Japanese (JDM) brands."),
]
P1 = "You gave me N rows so far. Continue with the brands and models you have NOT covered yet. Do not repeat anything already listed. Before you start, state which brands you already covered and which are still missing. Use the same table columns. Only Japanese (JDM) brands. If you are certain there is nothing left, say \"complete\" and explain how you checked."
P2 = "Now merge everything from this conversation into ONE final Markdown file.\n1. Remove duplicates (same brand and same model). If a model appears more than once, merge the sizes and keep all links.\n2. Sort by Brand, then by Model.\n3. Keep the exact columns and order from Step 0.\n4. Remove any non-Japanese brand.\n5. Put the two closing lists at the end: \"Brands I could not cover and why\" and \"Things I am unsure about\".\n6. Print the whole file in one code block so I can copy it."
P3 = "Re-check the last answer. For every row with confidence \"medium\" or \"low\", open the link again and confirm the model exists, the size and weight are correct, the URL works and the brand is Japanese. Fix or remove rows you cannot confirm. Return only the corrected rows and a list of rows you removed, with the reason."
# ---- Markdown (backup no repositório) ----
md = ["# Roteiro de pesquisa com Gemini ou GPT (iscas de light game, só Japão/JDM)\n",
      "Uma conversa nova por categoria, com pesquisa profunda ligada. Ordem: Passo 0, prompt da categoria, Passo 1 (quantas vezes precisar), Passo 2, Passo 3 se necessário. Traga o MD final para o Claude.\n",
      "## Passo 0: regras (cole primeiro)\n```text\n"+P0+"\n```\n"]
for n,t,p in CATS: md.append(f"## {n}. {t}\n```text\n{p}\n```\n")
md += ["## Passo 1: lacunas\n```text\n"+P1+"\n```\n","## Passo 2: consolidação\n```text\n"+P2+"\n```\n","## Passo 3: verificação\n```text\n"+P3+"\n```\n"]
open('docs/prompts-pesquisa.md','w').write('\n'.join(md))
# ---- HTML ----
def card(pid,titulo,texto,extra=''):
    return f'<div class="pr"><div class="pt"><b>{html.escape(titulo)}</b><button class="cp" data-t="{pid}">Copiar</button></div>{extra}<pre id="{pid}">{html.escape(texto)}</pre></div>'
def chk(cid,label): return f'<label class="ck"><input type="checkbox" data-c="{cid}"><span>{html.escape(label)}</span></label>'
body=[]
body.append('<section><h2>Regras</h2><ul><li><b>Só Japão.</b> Só marcas japonesas (JDM). Nada de marca estrangeira, mesmo vendida no Japão.</li><li>Uma <b>conversa nova por categoria</b>, com pesquisa profunda (Deep Research) ligada.</li><li>Ordem: <b>Passo 0</b>, depois o <b>prompt da categoria</b>, depois o <b>Passo 1</b> quantas vezes precisar, depois o <b>Passo 2</b>. O <b>Passo 3</b> é opcional.</li><li>No fim, traga o MD para o Claude, um arquivo por categoria.</li></ul></section>')
body.append('<section><h2>Passos de todas as categorias</h2>'+card('p0','Passo 0 · regras (cole primeiro)',P0)+card('p1','Passo 1 · lacunas (repita até ele dizer “complete”)',P1)+card('p2','Passo 2 · consolidar em um MD',P2)+card('p3','Passo 3 · verificar (só se precisar)',P3)+'</section>')
for n,t,p in CATS:
    steps=''.join([chk(f'c{n}a','Conversa nova com pesquisa profunda ligada'),chk(f'c{n}b','Passo 0 colado e confirmado'),chk(f'c{n}c','Prompt da categoria colado'),chk(f'c{n}d','Passo 1 feito (até “complete”)'),chk(f'c{n}e','Passo 2: MD consolidado'),chk(f'c{n}f','Passo 3 feito (se precisou)'),chk(f'c{n}g','MD enviado ao Claude')])
    body.append(f'<section class="cat" data-n="{n}"><h2>{n}. {html.escape(t)} <small class="prog" id="g{n}"></small></h2><div class="steps">{steps}</div>'+card(f'cat{n}','Prompt da categoria',p)+'</section>')
doc=f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Roteiro de pesquisa · Light Game</title>
<style>:root{{--paper:#edf0f3;--ink:#121722;--muted:#5f6b80;--line:#d5dbe4;--indigo:#0f1f3d;--shu:#d4432a;--ai:#2b7a8a;--white:#fff}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font-family:Meiryo,Verdana,"Noto Sans JP",sans-serif;line-height:1.5}}
header{{background:var(--indigo);color:#fff;padding:20px}}header h1{{margin:0;font-size:22px}}header p{{margin:6px 0 0;color:#c9d3e6;font-size:14px}}
main{{max-width:900px;margin:0 auto;padding:16px 16px 60px}}section{{background:var(--white);border-radius:14px;padding:16px;margin:14px 0;box-shadow:0 1px 3px rgba(15,31,61,.08)}}
h2{{font-size:18px;margin:0 0 10px}}small.prog{{color:var(--ai);font-weight:400;font-size:13px;margin-left:6px}}
.steps{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:6px 14px;margin-bottom:12px}}
.ck{{display:flex;gap:8px;align-items:flex-start;font-size:14px;min-height:36px;padding:4px 0}}.ck input{{width:20px;height:20px;margin-top:1px;accent-color:var(--ai);flex:none}}.ck:has(input:checked) span{{color:var(--muted);text-decoration:line-through}}
.pr{{border:1px solid var(--line);border-radius:10px;margin:10px 0;overflow:hidden}}.pt{{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:8px 10px;background:#f6f8fa;font-size:14px}}
button.cp{{background:var(--shu);color:#fff;border:0;border-radius:8px;padding:8px 14px;font:inherit;font-size:14px;min-height:40px;cursor:pointer}}button.cp.ok{{background:var(--ai)}}
pre{{margin:0;padding:12px;white-space:pre-wrap;word-break:break-word;font:12.5px/1.5 ui-monospace,Menlo,monospace;max-height:260px;overflow:auto}}
li{{margin:4px 0;font-size:14px}}</style></head><body><header><h1>Roteiro de pesquisa · Light Game</h1><p>Prompts em inglês para o Gemini ou o GPT. Só marcas japonesas (JDM).</p></header><main>{''.join(body)}</main>
<script>
const K='roteiro-lightgame-v1';let S={{}};try{{S=JSON.parse(localStorage.getItem(K)||'{{}}')}}catch(e){{}}
function save(){{try{{localStorage.setItem(K,JSON.stringify(S))}}catch(e){{}}}}
function prog(){{document.querySelectorAll('.cat').forEach(c=>{{const a=c.querySelectorAll('input'),b=[...a].filter(x=>x.checked).length;c.querySelector('.prog').textContent=b+' de '+a.length}})}}
document.querySelectorAll('input[data-c]').forEach(i=>{{i.checked=!!S[i.dataset.c];i.onchange=()=>{{S[i.dataset.c]=i.checked;save();prog()}}}});prog();
document.querySelectorAll('button.cp').forEach(b=>b.onclick=async()=>{{const t=document.getElementById(b.dataset.t).textContent;try{{await navigator.clipboard.writeText(t)}}catch(e){{const r=document.createRange();r.selectNodeContents(document.getElementById(b.dataset.t));const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy')}};b.textContent='Copiado';b.classList.add('ok');setTimeout(()=>{{b.textContent='Copiar';b.classList.remove('ok')}},1500)}});
</script></body></html>'''
open(OUT,'w',encoding='utf8').write(doc);print('ok',len(doc))

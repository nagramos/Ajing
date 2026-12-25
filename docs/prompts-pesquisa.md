# Roteiro de pesquisa com Gemini ou GPT (iscas de light game, só Japão/JDM)

Uma conversa nova por categoria, com pesquisa profunda ligada. Ordem: Passo 0, prompt da categoria, Passo 1 (quantas vezes precisar), Passo 2, Passo 3 se necessário. Traga o MD final para o Claude.

## Passo 0: regras (cole primeiro)
```text
You are a research assistant for a Japanese light-game fishing catalog (ajing, mebaring, light rockfish, small-fish lure fishing in Japan). I will give you one product category per conversation. Your job is to find EVERY product that exists, not only the famous ones.

Standing rules for this whole conversation:
0. JDM ONLY. I want ONLY lures and tackle from JAPANESE brands (JDM: Japanese domestic market). Reject every foreign brand, even when it is sold in Japan or has a Japan distributor or a "Japan" site (for example Berkley, Rapala, Storm, Savage Gear, Z-Man, Gulp, Keitech-licensed copies made abroad, and any Chinese or Korean generic). Reject products that are made for export only and are not sold in Japan. A brand counts only if it is a Japanese company. If you are not sure the company is Japanese, mark "origin not confirmed" and put it in the doubts list.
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

Confirm you understood, then wait for the category.
```

## 1. Worms e soft baits
```text
CATEGORY: soft baits and worms for light game in Japan.
Include all shapes, not only the straight worm: straight, ring, shad tail, curly tail, grub, pin tail, twin tail, shrimp or crustacean imitation, crab, bug, nymph, fish-shaped (shirasu, small baitfish), creature, floating elastomer, scented or "aged" baits (熟成), biodegradable and salted baits. Size range: roughly 0.5 to 3.5 inch (about 12 to 90 mm), made for aji, mebaru, kasago, small chinu, kamasu, kisu, small hirame and similar light-game targets.
Do NOT include large bass, seabass, squid-jig or offshore soft baits.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 2. Jigheads e anzóis
```text
CATEGORY: jigheads and light-game hooks for light game in Japan.
Include: round, bullet, dart, swim, wide-gape, finesse and "kake" style jigheads for ajing, mebaring and light rockfish; tungsten, lead, tin and zinc heads; weight range about 0.2 g to 5 g (also the heavier bachikon aji heads up to about 10 g); bachikon heads; weedless or rock-guard jigheads; plus assist hooks, single hooks and replacement hooks made for small light-game plugs.
Give hook size and wire thickness when stated, and any special coating (fluorine, PTFE, etc.).
Do NOT include heavy jigheads for seabass, grouper or offshore (above about 10 g) unless the maker sells them as light game.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 3. Micro plugs e micro minnows
```text
CATEGORY: micro plugs for light game in Japan.
Include: micro minnows, small sinking pencils, floating and suspending minnows, small shad-type plugs, small vibration plugs, small crankbaits, small poppers and surface plugs, and small heavy-sinking plugs used for mebaring, ajing, chinu, kasago, small seabass and similar light game.
Size range: about 20 mm to 70 mm, and about 0.5 g to 8 g.
For each row also give length, weight, action type (floating, suspending, slow sinking, sinking) and whether it is made for night or day.
Do NOT include large seabass plugs or plugs above about 70 mm.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 4. Micro jigs de metal
```text
CATEGORY: micro metal jigs and small casting jigs for light game in Japan.
Include: metal jigs, small slow jigs, micro spoons and small casting jigs of about 1 g to 10 g (up to about 14 g only if sold for light game, shore light game, mebaring or aji). Targets: aji, mebaru, small saba, fish feeding on iwashi, kisu, small hirame, finger-size tachiuo and similar.
Give weight, length, color count if stated, and whether it is made for casting from shore.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 5. Vibração e lâminas
```text
CATEGORY: micro metal vibration lures, blade baits and small lipless lures for light game in Japan.
Include: small metal vibrations, tungsten vibration lures, small blade baits, spin tails, small spinners and tiny spoons, all around 1 g to 10 g and 20 mm to 60 mm, sold for mebaring, ajing, chinu, kasago, kamasu and small seabass.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 6. Rigs e acessórios
```text
CATEGORY: ready-made rigs and rig parts for light game in Japan.
Include: Carolina and Texas rigs for light game, split-shot rigs, drop-shot rigs, float rigs and float-rig sets for mebaring, small sinkers (tungsten and lead, about 0.3 g to 5 g), split shot, bullet weights, light-game swivels and snaps, ready-made fluorocarbon leaders, bachikon rig sets (胴突き), light tenya rigs and pre-rigged soft bait sets.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 7. Iscas de outras pescarias usadas em light game
```text
CATEGORY: lures that Japanese anglers use for light game but that belong to other fishing styles.
Include: small tai-rubber heads and small tenya, small squid jigs (egi) of size 1.0 to 2.0, small ika-metal sinkers and drop-style rigs, small kisu or hirame lures, tiny chinu lures such as rubber jigs, bug baits and crustacean baits, light rockfish rubber baits, and small eel or sandworm imitations.
For each row state the original fishing style and which light-game target the maker mentions.
Only Japanese (JDM) brands. Start with a list of brands (name only), then go brand by brand with the table.
```

## 8. Marcas pequenas, regionais e de loja
```text
CATEGORY: small, regional and shop-brand makers of light-game lures in Japan.
List every small Japanese brand, handmade maker, regional brand, tackle-shop private brand and independent builder that sells light-game lures in Japan (worms, jigheads, micro plugs, micro jigs, small spoons and rigs). Include makers that sell only through their own site, Rakuten, Amazon.co.jp or Instagram.
For each brand give: brand name (JA and romaji), home page or shop URL, what they make, and 3 to 10 of their model names with links.
Output two tables: first the brands (Brand | Name JA | URL | What they make | Source URL | Confidence), then the models table with the standard columns from Step 0.
Only Japanese (JDM) brands.
```

## Passo 1: lacunas
```text
You gave me N rows so far. Continue with the brands and models you have NOT covered yet. Do not repeat anything already listed. Before you start, state which brands you already covered and which are still missing. Use the same table columns. Only Japanese (JDM) brands. If you are certain there is nothing left, say "complete" and explain how you checked.
```

## Passo 2: consolidação
```text
Now merge everything from this conversation into ONE final Markdown file.
1. Remove duplicates (same brand and same model). If a model appears more than once, merge the sizes and keep all links.
2. Sort by Brand, then by Model.
3. Keep the exact columns and order from Step 0.
4. Remove any non-Japanese brand.
5. Put the two closing lists at the end: "Brands I could not cover and why" and "Things I am unsure about".
6. Print the whole file in one code block so I can copy it.
```

## Passo 3: verificação
```text
Re-check the last answer. For every row with confidence "medium" or "low", open the link again and confirm the model exists, the size and weight are correct, the URL works and the brand is Japanese. Fix or remove rows you cannot confirm. Return only the corrected rows and a list of rows you removed, with the reason.
```

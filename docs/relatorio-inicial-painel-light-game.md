# Relatório Completo — Painel JDM Light Game / Ajing

## 1. Por que não há URL individual verificada para cada produto de cada fabricante?
Em um catálogo com mais de 250–300 SKUs entre Worms e Jigheads no Japão, muitos fabricantes não mantêm URLs estáticas individuais fáceis de mapear sem varrer o site inteiro, reorganizam páginas de produto (ou usam parâmetros dinâmicos/filtros por categoria) e, nas rodadas anteriores, só foram verificados os links de catálogo/categoria ou fichas pontuais citadas durante a auditoria.

Para manter a base confiável para exportação e auditoria externa:
- **Links verificados na conversa** são preservados exatamente como apareceram (majoritariamente portais, categorias ou fichas selecionadas).
- **Links individuais ausentes** ficam marcados como `URL individual não verificada na auditoria` (em vez de inventar endereços que quebrariam em produção).
- **Estratégia recomendada para o painel aberto na web:** gerar buscas em japonês (`Amazon JP`, `Rakuten`, `Yahoo! Shopping`, `YouTube`) a partir do termo em kanji/katakana e preencher URLs individuais via script/API com validação HTTP `200`.

---

## 2. Intenção, Escopo e Decisões Aprovadas
- **Objetivo:** Painel **informativo, educativo e guia de compras** para *Light Game* japonês (*Ajing*, *Mebaring*, *Light Rock*, *Dart / Micro Wind* e *Bachikon*), com seleção de **Jigheads** e **Worms**, fichas técnicas, fotos de produto/embalagem, vídeos/referências, acesso ao site do fabricante e buscas em japonês.
- **Publicação:** **Aberto na web** (priorizar API/afiliado ou referências oficiais verificadas, *fallback* em SVG técnico de silhueta e busca no YouTube).
- **Estrutura de exibição aprovada:** Lista única sem *Tiers* visíveis, ordenação por volume de itens, tag explícita para modelos descontinuados / em estoque.
- **Expansão futura prevista (não detalhada):** Micro Metal Jigs, Plugs de Light Game (*minnows*, *sinking pencils*, *topwaters*), Micro Metal Vibes/Blades e Rigs de arremesso longo (*Float/Caro/Split Shot*).
- **Etapa atual:** Fechamento documental pré-painel (inventário consolidado para handoff/3ª opinião), antes da geração de JSON/CSV final, automação de mídia/API e protótipo web.

---

## 3. Inventário de Worms (26 Marcas Auditadas + Bônus)

1. **reins (`レイン`)**
   - **Material / Foco:** PVC macio | Ajing / Mebaring.
   - **Links verificados:** Catálogo: https://rein-jp.com/pages/33/ | Ficha Aji Ringer: https://rein-jp.com/pages/105/
   - **Modelos e descrições:** Aji Adder (*pin-tail* clássico + *Chibi*, *Pro*, *Skinny*, *Stick*, *Hira*, *2.5" MID*, *Funyafunya*); Aji Ringer (anelado p/ queda lenta + *Pro*, *Fat Pro*, *Shaku*, *MID*, *Victory*, *Knuckle*, *Beaver*, *Chubby*); Aji Meat / Meba Meat; Chibi/Aji/Shaku Caro Swamp; Aji Mata Shad; Aji Ring Shaker; Aji Slender; Aji Bound Stick; Pera Ringer; Aji Zag; Aji Nyoro; Aji Shirashu; Vertical Chirori; O.S.P Collab DoLive S.AJ. *(URLs individuais por SKU: não verificadas na auditoria).*
2. **DAIWA (`ダイワ` — Gekkabijin / Hunter)**
   - **Material / Foco:** Elastômero (alta resistência) + PVC | Ajing / Mebaring / Durabilidade.
   - **Links verificados:** Catálogo: https://www.daiwa.com/jp/product/productlist?category1=%E3%83%AB%E3%82%A2%E3%83%BC&category2=%E3%83%A9%E3%82%A4%E3%83%88SW%E3%83%AB%E3%82%A2%E3%83%BC(%E3%83%A1%E3%83%90%E3%83%AB%E3%83%BB%E3%82%A2%E3%82%B8%EF%BC%89&category3=%E3%83%AF%E3%83%BC%E3%83%A0&search=1&page=1
   - **Modelos e descrições:** Ajing Beam (+ *Kiwami*, *FAT*, *Bachikon Custom/MID/Strong* em PVC); Beam Stick (+ *Kiwami*); Bibibi Beam (+ *Kiwami*); Beam Fish; Shirasu Beam; Sword Beam; Pin Beam; Dual Beam; Move Beam; Breakin' Beam; Level Beam (elastômero c/ sal p/ drift); Hedge; linha Chibi (*Dart*, *Roll*, *Shad*, *Uo 42*); Aji Hunter (*Ring*, *Shirasu*); Mebaru Hunter Shad. *(URLs individuais por SKU: não verificadas na auditoria).*
3. **ECOGEAR (`エコギア` / Marukyu)**
   - **Material / Foco:** PVC + *Jukusei Aqua* (biodegradável em líquido) | Ajing / Mebaring / Light Rock.
   - **Links verificados:** Catálogo PVC: https://ecogear.jp/ecogear/category/ecogear_worm/ | Aqua: https://ecogear.jp/ecogear/category/ecogear_jukusei_aqua/ | Aji Must: https://ecogear.jp/ecogear/aji_shokunin_aji_must/ | Soft Sansun: https://ecogear.jp/ecogear/aji_shokunin_soft_sansun/ | Katsu Aji Straight: https://ecogear.jp/ecogear/ecogear_jukusei_aqua_katsu-aji_straight/ | Shirasu: https://ecogear.jp/ecogear/ecogear-jukusei-aqua-shirasu/ | Bug Ants: https://ecogear.jp/ecogear/ecogear_jukusei_aqua_bugants/ | Rock Claw: https://ecogear.jp/ecogear/ecogear_jukusei_aqua_rock_claw/
   - **Modelos e descrições:** Aji Must (1.6", 1.8" FAT, 2.0", 2.4"), Aji Must LB, Soft Sansun 3", Meba Dart, Minnow, Straw Tail Grub, Power Shirasu, Rock Max, Rock Claw, Bug Ants, Mini Tank; *Jukusei Aqua*: Katsu Aji Straight, Komushi, Mebaru Minnow, Shirasu 2", ST Grub 2", Bug Ants, Rock Claw, Ring Max, Milful, Swim Shrimp, Super Dojou.
4. **Aqua Wave (`アクアウェーブ`)**
   - **Material / Foco:** PVC + Elastômero (*Spark*) | Mebaring / Dart / Ajing.
   - **Links verificados:** Catálogo: https://vivanet.co.jp/aquawave/ | Spark 40: https://vivanet.co.jp/aquawave/spark40/
   - **Modelos e descrições:** Dual Flow (2.2" twin-paddle), Spark 40/55 (elastômero p/ dart), Wriggle Shad, Aji PinPin, Aji PenPen, Super Jaco, Flap EEL, Muscle BUG, Moebi CB, Pila Pila Pilarin.
5. **34 / Thirty Four (`サーティーフォー`)**
   - **Material / Foco:** PVC elástico (*mochi-mochi*) | Ajing técnico (queda/sucção).
   - **Links verificados:** Catálogo: https://34net.jp/products/worm/ | Jr.: https://34net.jp/products/worm/jr/ | Puffnake: https://34net.jp/products/worm/puffnake/ | Tadpole: https://34net.jp/products/worm/tadpole/
   - **Modelos e descrições:** Octopus (1.8"), Jr. (1.3"), Plancton (1.8"), Chimera Bait (2.0"), Turple (1.6"), Oval (2.0"), Orbee (1.6"), Puffnake (2.2"), Tadpole (1.6"), Fishlike (1.5"), Meduza (2.8"), Sea Dragon (3.0").
6. **MAGBITE (`マグバイト`)**
   - **Material / Foco:** PVC + *Hand-Poured* | Ajing / Mebaring / Light Rock.
   - **Links verificados:** Catálogo: https://magbite.jp/category/item/itemgenre/worm
   - **Modelos e descrições:** `MBW05` Booty Shake, `MBW07` Vacuum Ring, `MBW08` Booty Boost, `MBW09` Aminomushi, `MBW10/24/25` Chucky / MD / Rock, `MBW11/18` Tairaba Booty Boost / Tairabamushi, `MBW19/23` Hand Poured Booty / Vacuum, `MBW22` Jamming, `MBW04/06` Snatch Bite Shad/Shrimp, `MBW15/17` Takoashi Ippon, `MBW16/26` Pull Grab. *(URLs individuais por SKU: não verificadas na auditoria).*
7. **TICT (`ティクト` — U.S.B Worm)**
   - **Material / Foco:** PVC técnico | Ajing técnico / Giga Aji.
   - **Links verificados:** Catálogo: https://www.tict-net.com/product/index.html
   - **Modelos e descrições:** Brilliant (1.2"–3.0"), Metabo Brilliant (1.5"), Gyopin (1.7"), Ajibokko (1.5"/2.5"), Bomb Shad (1.5"), Peek-a-Boo (2.2"), Fizit Nude (2.7"/3.7"), Ikashiteru! *(pendente de inclusão no banco; URLs individuais não verificadas).*
8. **AZZURRO (`アズーロ`)**
   - **Material / Foco:** PVC econômico | Econômico / Uso geral.
   - **Links verificados:** Catálogo: https://www.fishingmax-webshop.jp/collections/azzurro/%E3%83%A9%E3%82%A4%E3%83%88%E3%82%B2%E3%83%BC%E3%83%A0
   - **Modelos e descrições:** Tetsuwan Light Game Worm (`AZW-D`, `G`, `H`, `I`, `J`, `L`, `N`).
9. **JACKALL (`ジャッカル`)**
   - **Material / Foco:** PVC + Glow/UV | Ajing noturno / Mebaring.
   - **Links verificados:** Pekering: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/pekering/ | Tide MAX: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/pekering_tidemax/ | Peketail Tidepepper 2": https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/peketail-tidepepper-2/ | AmiAmi: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/amiami/ | Tide Beat: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/tidebeat/ | Tide Curly: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/tidecurly/ | Kibikibi Nago: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/kibikibinago/
   - **Modelos e descrições:** Pekering, Pekering Tide MAX, Peketail Tidepepper 2", PekePeke, AmiAmi, Tide Beat, Tide Curly, Kibikibi Nago, DEKA Kibikibi Nago.
10. **ClearBlue (`クリアブルー`)**
    - **Material / Foco:** *Hand-Poured* + PVC técnico | Ajing extremo / Micro-freio.
    - **Links verificados:** Catálogo: https://clearbluejp.com/products | Ajeel 2.0": https://clearbluejp.com/products/ajeel2-0inch | Fuwari 1.8": https://clearbluejp.com/products/fuwari-1-8inch | Rexy 2.0": https://clearbluejp.com/products/rexy2-0inch
    - **Modelos e descrições:** Ring Bonbon, Sexy-B, Sexy-B Fine, Ajeel, Fuwari, Rexy, Cutter, Decajiru, Piny, Gyarup.
11. **DUO (`デュオ` — Tetra Works)**
    - **Material / Foco:** PVC tático | Ajing / Mebaring / Light Rock / Dart.
    - **Links verificados:** Chop: https://www.duo-inc.co.jp/product/13 | Burny: https://www.duo-inc.co.jp/product/14 | Pipin: https://www.duo-inc.co.jp/product/15 | Deliy: https://www.duo-inc.co.jp/product/16 | MOVVY: https://www.duo-inc.co.jp/product/17 | GRAPPER: https://www.duo-inc.co.jp/product/18 | UBER: https://www.duo-inc.co.jp/product/19 | BOKEBOKE: https://www.duo-inc.co.jp/product/20 | Jam: https://www.duo-inc.co.jp/product/161 | Fuse: https://www.duo-inc.co.jp/product/162
    - **Modelos e descrições:** Chop, Burny (+ *Chibi Burny*), Pipin, Deliy, Jam, Fuse (*dart*), MOVVY, GRAPPER, UBER, BOKEBOKE.
12. **PROGRE (`プログレ`)**
    - **Material / Foco:** HD-PVC c/ marcação de corte | Match the Bait / Custo-benefício.
    - **Links verificados:** Catálogo: https://progre.ltd/ajimilk/
    - **Modelos e descrições:** Aji Milk (*Squid 15*, *Microbait 17*, *Streamer 20*, *Bachi 25*, *Shirasu 30*) e Mega Milk.
13. **issei Umitaro (`一誠・海太郎`)**
    - **Material / Foco:** PVC hidrodinâmico | Ajing / Dart / Light Rock.
    - **Links verificados:** Catálogo: https://issei.tv/umitaro/lure | Spatula: https://issei.tv/umitaro/1098.html
    - **Modelos e descrições:** Spatula, Bulky Spatula, Hane Ebi (+ *Micro/Deka*), Katakuchi Worm, Silky Shad, Han-Han Trailer, Jaco Bug, Neuo Mushi Heavy Salt.
14. **Bait Breath (`ベイトブレス`)**
    - **Material / Foco:** PVC + atrativo *BYS-MIX* | Ajing / Mebaring / Light Rock.
    - **Links verificados:** Catálogo: http://www.baitbreath.net/saltwater.html
    - **Modelos e descrições:** Needle, Fish Tail, Fish Tail Ringer, AJ-R, Ikachu, ST-R, Laggy (+ *Bugsy*, *Getter Bug*, *Rockin' Crab*, *Rush Craw*, *Betanko* em Rock).
15. **DreemUp (`ドリームアップ`)**
    - **Material / Foco:** *Hand-Poured* + PVC firme | Shaku Aji / Micro Wind (*Dart*).
    - **Links verificados:** Catálogo: https://dreem-up.com/item/ | maccam: https://dreem-up.com/item/maccam/ | DEKA maccam: https://dreem-up.com/item/deka-maccam/ | GLILIN: https://dreem-up.com/item/glilin/ | DART8: https://dreem-up.com/item/dart8/
    - **Modelos e descrições:** maccam, DEKA maccam, GLILIN, DART8/DD8, Petit SHAD, Pixy SHAD, Lean SHAD.
16. **Berkley (`バークレイ` — Gulp! SW)**
    - **Material / Foco:** Biodegradável em líquido | Baixa atividade / Coringa.
    - **Links verificados:** Catálogo JP: https://berkley-fishing.jp/collections/gulp | Baby Sardine 2": https://berkley-fishing.jp/products/gulp-saltwater-baby-sardine-2inch | Sand Sardine 1.8": https://berkley-fishing.jp/products/gulp-sand-sardine-18inch | Sandworm 2": https://berkley-fishing.jp/products/gulp-saltwater-sandworm-2inch
    - **Modelos e descrições:** Baby Sardine 2", Sand Sardine 1.8", Sandworm 2", Minnow 2", Floating Light Crawler 2.5", Middle Sardine 2.7" (+ *Isome 4"*, *Salty Nipper*, *Turbo Shrimp*, *PulseWorm*, *Adjust Hunt*, *PulseCraw*, *Hawg*).
17. **Shimano (`シマノ` — Soare)**
    - **Material / Foco:** Elastômero / freio hidrodinâmico | Ajing / Mebaring.
    - **Links verificados:** Portal: https://fish.shimano.com/ja-JP/content/special_contents/bland/soare/index.html
    - **Modelos e descrições:** Momo Aji, Cup Ring, Slow Diver (*Paddle Kunen* histórico/estoque).
18. **Major Craft (`メジャークラフト`)**
    - **Material / Foco:** PVC + Quitosana (*Bio Bait*) | Ajing / Custo-benefício.
    - **Links verificados:** Aji-Do: https://www.majorcraft.co.jp/lure/adw-zr/ | Bio Bait: https://www.majorcraft.co.jp/lure/baio-ai2/ | Histórico ParaWorm: https://www.majorcraft.co.jp/lure/pw/
    - **Modelos e descrições:** Aji-Do Worm Zero Resist, Bio Bait Ai-Tail; ParaWorm (descontinuado/estoque).
19. **YARIE (`ヤリエ`)**
    - **Material / Foco:** PVC c/ UV | Micro-plâncton / Ajing fino.
    - **Links verificados:** Catálogo: https://yarie.net/jp/products_SALT.html
    - **Modelos e descrições:** Ajibaku Worm (1.8", 2.0", 2.8"), AmiBaits (0.9").
20. **KEITECH (`ケイテック`)**
    - **Material / Foco:** PVC sem sal c/ lula | Ajing / Mebaring.
    - **Links verificados:** Catálogo: https://keitech.co.jp/pages/466/ | Easy Shaker: https://keitech.co.jp/pages/549/ | Swing Impact: https://keitech.co.jp/pages/39/ | Crazy Flapper: https://keitech.co.jp/pages/381/ | Little Spider: https://keitech.co.jp/pages/455/
    - **Modelos e descrições:** Easy Shaker, Swing Impact, Easy Shiner, Crazy Flapper, Little Spider.
21. **BG / BackLash**
    - **Material / Foco:** PVC econômico | Referência de baixo custo em lojas Rakuten.
    - **Links verificados:** URL oficial não fornecida (referência de loja Rakuten BackLash).
    - **Modelos e descrições:** BG Light Salt Worm (*Grub 2"*, *Micro Shad 1.5"*).
22. **BlueBlue (`ブルーブルー`)**
    - **Material / Foco:** PVC firme c/ *ball-tail* + tentáculos | Mebaring / Ajing / Dart.
    - **Links verificados:** Ficha Qrilun: https://www.bluebluefishing.com/item/detail/006524/ | Categoria Jighead Rig: https://www.bluebluefishing.com/item/category/001013/
    - **Modelos e descrições:** Qrilun 1.7".
23. **MONSOON (`モンスーン`)**
    - **Material / Foco:** Nicho | Padrão larva *noresore*.
    - **Links verificados:** Ficha: https://www.turigu.co.jp/item-bbeel.html | Rakuten Okabayashi: https://item.rakuten.co.jp/tsuriguno-okabayashi/4580200070233/
    - **Modelos e descrições:** BB-EEL 2.7".
24. **XESTA (`ゼスタ`)**
    - **Material / Foco:** Light Game | Ajing / Mebaring / Dart / Light Rock.
    - **Links verificados:** Portal: https://xesta.jp/xesta-light-game/ | Rigs: https://xesta.jp/xesta-rig/ | Velvet Star: https://xesta.jp/velvet-star-2022/ | Ajing Crawler: https://xesta.jp/ajing-crawler/ | Abare Iwashi: https://xesta.jp/abare-iwashi/
    - **Modelos e descrições:** Velvet Star, Ajing Needle, Aji Crawler, Ikura Mushi, Abare Iwashi, Shad Star / Slim, Creepy Hog.
25. **Maria / YAMARIA (`マリア`)**
    - **Material / Foco:** Descontinuado/estoque | Referência histórica.
    - **Links verificados:** URL oficial de linha descontinuada não fornecida.
    - **Modelos e descrições:** Mama Worm / Soft (*Aji Flutter*, *Slim Crawler*, *Shirauo*, *Action Fish*, *Fish 1.5"*).
26. **Gamakatsu / LUXXE (`がまかつ・宵姫`)**
    - **Material / Foco:** Elastômero + PVC c/ *Q.S.S.* | Ajing / Mebaring.
    - **Links verificados:** Noresore 1.8": https://www.gamakatsu.co.jp/products/19241/ | Noresore 3.0": https://www.gamakatsu.co.jp/products/19327/ | Tremolo AJ 2.0": https://www.gamakatsu.co.jp/products/19261/ | Tremolo AJ 2.6": https://www.gamakatsu.co.jp/products/19306/ | Ekubo 2.2": https://www.gamakatsu.co.jp/products/19-347/ | Ami Shad (hist.): https://www.gamakatsu.co.jp/products/19240/
    - **Modelos e descrições:** Noresore (1.8" elastômero / 3.0" PVC), Tremolo AJ (2.0" / 2.6"), Ekubo (2.2"); Ami Shad (descontinuado).

- **Bônus anotados para o banco (Worms):** MIZAR (*BS-PRO*, *RunnyNose 2*, *WaveTail II*, *ZEKE*), JUNGLE GYM (*Marico Custom*, *Yuri*, *Jaco-Ichi*), Arukazik Japan (*Namajako PT/ST*, *Umigera*, *Syakutorimushi*, *Sankaku*, *Makinago*).

---

## 4. Inventário de Jigheads (23 Marcas Auditadas + Bônus)

1. **OWNER / C'ultiva (`オーナー`)**
   - **Materiais:** Chumbo.
   - **Links verificados:** Catálogo: https://www.owner.co.jp/search/category/cultiva/list/?c=491 | JH-84: https://www.owner.co.jp/search/874/ | JH-87: https://www.owner.co.jp/search/889/ | JH-83: https://www.owner.co.jp/search/758/ | JH-85: https://www.owner.co.jp/search/782/ | JH-88: https://www.owner.co.jp/search/856/ | JH-80: https://www.owner.co.jp/search/778/ | JH-12: https://www.owner.co.jp/search/26391/
   - **Modelos e descrições:** `JH-84` Aji Dangan, `JH-87` Mame Aji Dangan, `JH-83` Mebaru Dangan, `JH-85` Nagare Dangan, `JH-88` Balancer Head, `JH-86` Cross Head, `JH-82` Mebaru Shot, `JH-80` Bottom Shot, `JH-78` Bachikon Power Head, `JH-12` Range Roller, `JH-70` Wangan Pro Head, `JH-89/90` Mushi Head / Power.
2. **issei Umitaro (`一誠・海太郎`)**
   - **Materiais:** Chumbo + Liga alta densidade.
   - **Links verificados:** Catálogo: https://issei.tv/umitaro/lure | Leveling Head: https://issei.tv/umitaro/568.html | Futojiku Kinbari: https://issei.tv/umitaro/540.html | Hayagake: https://issei.tv/umitaro/69577.html | Hane Ebi Head: https://issei.tv/umitaro/531.html | Micro Hane Ebi: https://issei.tv/umitaro/527.html | Neuo Dama L.G. Football: https://issei.tv/umitaro/71009.html
   - **Modelos e descrições:** Leveling Head (padrão, *Futojiku Kinbari*, *Kobari*, *Hayagake*, *Power*), Hane Ebi Head Kinbari, Micro Hane Ebi Head Kobari, Neuo Dama (padrão, *Kobari*, *L.G. Football Head*, *Swimming*, *Spin*).
3. **DECOY / Katsuichi (`デコイ`)**
   - **Materiais:** Chumbo.
   - **Links verificados:** Catálogo: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game | SV-56: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/557-sv-56 | SV-70: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/811-sv-70 | SV-52: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/555-sv-52 | SV-51: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/395-sv-51 | SV-51H: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/554-sv-51h | SV-57: https://www.katsuichi.co.jp/decoy/decoy-list/jigheads/for-light-game/561-sv-57
   - **Modelos e descrições:** `SV-55` Aji Drive, `SV-56` Mini Drive, `SV-58` Aji-Caro Head, `SV-70` Rocket Magic, `SV-52` Round Magic, `SV-51/51H` Delta Magic / Heavy, `SV-45` Slide Bomb, `SV-46` Slidin' Head, `SV-57` Rock Bomb, `SV-38` Violence Jighead; `SV-69` Rocket Plus (descontinuado).
4. **ClearBlue (`クリアブルー`)**
   - **Materiais:** Chumbo + Tungstênio.
   - **Links verificados:** Catálogo: https://clearbluejp.com/products | Saikoro: https://clearbluejp.com/products/sikorohead | SOKU: https://clearbluejp.com/products/sikorohead_soku | Jr.: https://clearbluejp.com/products/saikorohead_jr | Jr-TG: https://clearbluejp.com/products/saikorohead_jr-tg | Tough: https://clearbluejp.com/products/saikorohead_tough | ACE-EX: https://clearbluejp.com/products/saikorohead_aceex
   - **Modelos e descrições:** Saikoro Head (Normal, `SOKU`, `mini`, `Jr.`, `Jr-TG`, `Fine`, `FineTG`, `Tough`, `Tough-TG`, `ACE-EX`, `ACE TG EX`).
5. **JUNGLE GYM (`ジャングルジム`)**
   - **Materiais:** Tungstênio + Chumbo.
   - **Links verificados:** Catálogo: https://junglegym-world.net/category/item/itemgenre/jighead/ | Jaco Head TG: https://junglegym-world.net/2138/
   - **Modelos e descrições:** `J310/311` Jaco Head TG, `J313` TG SS, `J312` TG Micro, `J320` Atom Head, `J305` DX Blader, `JGG008` Carousel, `J309` Omutouch, `JGG006/007/J304/J303` Sleeper (padrão, *Macho!*, *Hold*, *Macho! DX*).
6. **MAGBITE (`マグバイト`)**
   - **Materiais:** Chumbo + Tungstênio.
   - **Links verificados:** Catálogo: https://magbite.jp/category/item/itemgenre/jighead | MB01G: https://magbite.jp/10778 | MB03: https://magbite.jp/4982
   - **Modelos e descrições:** `MB18` Uppercut Kakesiki, `MB15` Uppercut TG, `MB01G` Uppercut Gou, `MB03/MB03V` Koakuma (+ Value Pack), `MB17` Bachikon Float, `MB07` Kurukuru Blading, `MB11/16/13/14` MD Head (padrão, *Strong*, *Heavy*, *Flat Custom*).
7. **DAIWA (`ダイワ` — Gekkabijin)**
   - **Materiais:** Chumbo + Tungstênio + Estanho.
   - **Links verificados:** Catálogo: https://www.daiwa.com/jp/product/productlist?category1=%E3%83%AB%E3%82%A2%E3%83%BC%E3%83%95%E3%83%83%E3%82%AF%E3%83%BB%E3%82%B8%E3%82%B0%E3%83%98%E3%83%83%E3%83%89%E3%83%BB%E3%83%AB%E3%82%A2%E3%83%BC%E7%94%A8%E5%B0%8F%E7%89%A9&category2=%E3%83%AB%E3%82%A2%E3%83%BC%E7%94%A8%E3%83%95%E3%83%83%E3%82%AF%E3%83%BB%E3%82%B8%E3%82%B0%E3%83%98%E3%83%83%E3%83%89&search=1&page=1 | SS Rei: https://www.daiwa.com/jp/product/ctgo6m8 | SS: https://www.daiwa.com/jp/product/jxjwn2o | Bachikon: https://www.daiwa.com/jp/product/1snef2h
   - **Modelos e descrições:** Ajing Jighead TG, Jighead SS TG, Ajing Jighead, Jighead SS Rei, SW Light Jighead SS, Ajing Jighead X, Jighead SS, Verticon/Bachikon Jighead.
8. **34 / Thirty Four (`サーティーフォー`)**
   - **Materiais:** Chumbo + Resina s/ chumbo.
   - **Links verificados:** Ajing: https://34net.jp/products/ajing-jighead/ | Mebaring: https://34net.jp/products/mebaring-jighead/ | ZeroGra: https://34net.jp/products/ajing-jighead/zerogra-head/
   - **Modelos e descrições:** Stream Head, Diamond Head, ZeroGra Head, The Mame, Azuki-chan, Glitter Head, B.K Head, Driver Head (Mebaring).
9. **YARIE (`ヤリエ`)**
   - **Materiais:** Chumbo.
   - **Links verificados:** Catálogo: https://yarie.net/jp/products_SALT.html | Ajibaku JH: https://yarie.net/jp/Salt_product_page/Hook/products_Hook_645_646AjibakuJH_jp.html | Ajimebagachi JH: https://yarie.net/jp/Salt_product_page/Hook/products_Hook_637AjimebaGachiJH_jp.html
   - **Modelos e descrições:** Ajibaku JH, Mebary Hayagake JH, Ajimeba Rider JH, Ajimeba Ami JH, Ajimebagachi JH, JH-ND, Mebary Barbless JH, Minimini JH Neo Keeper.
10. **ECOGEAR (`エコギア`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Referência: https://ecogear.jp/ecogear/shirasu_head/ | Jighead: https://ecogear.jp/ecogear/ecogear_jig_head/
    - **Modelos e descrições:** Aji Chon Head, Shirasu Head, Shirasu Head Fine, Ecogear Jighead, Iwashi Head, 3D Jighead, Power Dart Head.
11. **XESTA (`ゼスタ`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** Portal: https://xesta.jp/xesta-light-game/ | Rigs: https://xesta.jp/xesta-rig/ | Bullet Rib TG: https://xesta.jp/bullet-rib-head-tg/ | Star Head Touch Down: https://xesta.jp/star-head-touch-down/
    - **Modelos e descrições:** Bullet Rib Head TG, Bullet Rib Head, Star Head Touch Down, Diver Down, Diver Down EX, Slow Down (+ *Hyper Head*, *Magnum*, *Touch Down Strong*).
12. **Arukazik Japan (`アルカジック`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Catálogo: https://arukazik.com/jig-head/ | Jack Upper: https://arukazik.com/jackupper/ | Jack Upper HW: https://arukazik.com/jackupperhv/
    - **Modelos e descrições:** Ar.Head Jack Upper (padrão, *OP*, *HW*, *Nano*), Round Rock, Multi Rock (*Swimming Delta* mais pesado).
13. **Major Craft (`メジャークラフト`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** Catálogo: https://www.majorcraft.co.jp/lure/?lure_cate=jig-head | Aji-Do Head: https://www.majorcraft.co.jp/lure/ad-head/ | Gekisasu Head: https://www.majorcraft.co.jp/lure/gshead/ | Ultra Head: https://www.majorcraft.co.jp/lure/uthead/
    - **Modelos e descrições:** Aji-Do Head, Aji-Do Head Mame Aji, Aji-Do Bachikon Head, Gekisasu Head, Gekisasu Head TG, Ultra Head.
14. **DreemUp (`ドリームアップ`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Catálogo: https://dreem-up.com/item/ | Peaky-Head: https://dreem-up.com/item/peaky-head/ | Mosa-Head Dart: https://dreem-up.com/item/masa-head-dart/ | Mosa-Head Pro: https://dreem-up.com/item/mosa-head-pro/ | Buriburi-Head: https://dreem-up.com/item/buriburi-head/
    - **Modelos e descrições:** PEAKY-HEAD, MOSA-HEAD/DART, MOSA-HEAD/PRO, MOSA-HEAD/GIGA, DD-HEAD25, BURIBURI-HEAD.
15. **Gamakatsu / Yoihime (`がまかつ・宵姫`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** AJ Custom: https://www.gamakatsu.co.jp/products/68-759/ | AJ Custom TG Round: https://www.gamakatsu.co.jp/products/80-719/ | Cobra: https://www.gamakatsu.co.jp/products/68-585/ | Round: https://www.gamakatsu.co.jp/products/68-593/ | Stealth Glide: https://www.gamakatsu.co.jp/products/69-034/ | Jig 29: https://www.gamakatsu.co.jp/products/67-635/
    - **Modelos e descrições:** Yoihime AJ Custom (`68-759`), AJ Custom TG Round (`80-719`), Cobra (`68-585`), Round (`68-593`), Stealth Glide (`69-034`).
16. **odz / Dohitomi (`土肥富`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Catálogo: https://dohitomi.com/category/item/itemcategory/itemcat-odz | ZH-38: https://dohitomi.com/297 | ZH-39: https://dohitomi.com/296 | ZH-44: https://dohitomi.com/295
    - **Modelos e descrições:** `ZH-38` Range Cross Head / `ZH-38HW` GIGA, `ZH-39` Flow Drive Head, `ZH-44` Rush Head, `ZH-68` Range Shoot Head.
17. **Shimano Soare (`シマノ・ソアレ`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** Portal: https://fish.shimano.com/ja-JP/content/special_contents/bland/soare/index.html | Catálogo: https://fish.shimano.com/ja-JP/product/lure/lightgame/worm_jighead.html | Kakegami: https://fish.shimano.com/ja-JP/product/lure/lightgame/worm_jighead/a155f00000c5cylqav_p.html | TG Fine Head: https://fish.shimano.com/ja-JP/product/lure/lightgame/worm_jighead/a155f00000drzneqab.html
    - **Modelos e descrições:** Kakegami (+ *TG*, *Day Edition*), TG Fine Head, Skip Head, Drag Head (*Sfera Head* histórico).
18. **JACKALL (`ジャッカル`)**
    - **Materiais:** Chumbo + Tungstênio + Zinco.
    - **Links verificados:** LG Swim: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/lghead-type-swim/ | Futojiku: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/lghead-type-swim_thick-shaft/ | Dart: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/lghead-type-dart/ | TG: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/lghead-type-tg/ | Ajimame Micro: https://www.jackall.co.jp/saltwater/shore-casting/products/lure/azi/ajimamemicro_jh/
    - **Modelos e descrições:** LG HEAD Type SWIM, Futojiku, DART, TG, AJIMAMEMICRO JIGHEAD (*SuiSui Swim* e *Kibikibi Dart* históricos).
19. **TICT (`ティクト`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** Catálogo: https://www.tict-net.com/product/index.html | Bull Head: https://tict-net.com/product/bullhead.html | Mebasta!: https://tict-net.com/product/mebasuta.html
    - **Modelos e descrições:** Azista!, Azista! TG, Bull Head (+ *Futojiku*), Mebasta! (+ *Bachikon*), Caro Kabura.
20. **DUO Tetra Works (`デュオ`)**
    - **Materiais:** Chumbo + Tungstênio.
    - **Links verificados:** SnipHead: https://www.duo-inc.co.jp/product/21 | PeasHead: https://www.duo-inc.co.jp/product/22 | SnipHead TG: https://www.duo-inc.co.jp/product/166
    - **Modelos e descrições:** SnipHead, SnipHead TG, PeasHead.
21. **Aqua Wave (`アクアウェーブ`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Catálogo: https://vivanet.co.jp/aquawave/ | Lock Head: https://vivanet.co.jp/aquawave/aw-lock-head/ | Swim Head: https://vivanet.co.jp/aquawave/aw-swim-head/ | Nanban Head: https://vivanet.co.jp/aquawave/nanban-head/
    - **Modelos e descrições:** A.W. LOCK HEAD, A.W. SWIM HEAD, Nanban HEAD.
22. **MIZAR (`ミザール`)**
    - **Materiais:** Chumbo.
    - **Links verificados:** Loja: https://mizar1091.shop/ | TERNS HEAD: https://mizar1091.shop/products/terns-head
    - **Modelos e descrições:** TERNS HEAD (S e M) + anzol Ajisashi.
23. **Maria / YAMARIA (`マリア`)**
    - **Materiais:** Estanho + Chumbo (descontinuado/estoque).
    - **Links verificados:** URL oficial de linha descontinuada não fornecida.
    - **Modelos e descrições:** Submarine Head, Beak Head.

- **Bônus anotados para o banco (Jigheads):** PROGRE (*BB-Search R/L*, *Micro-Search*, *Inazuma-Dart*, *Sureajie*, *Down-Force*), reins (*Aji Ringer JH*, *Base/Ball*, *Meba*, *Zag*, *Adder Swimming*), BlueBlue (*Shaku Head D-Type*).

---

## 5. Prompt para 3ª Opinião / Auditoria em Outra IA
```text
Audite este projeto de painel web aberto (PT-BR/EN) sobre JDM Light Game / Ajing (foco em Worms e Jigheads, com previsão futura de plugs, micro jigs, blades e rigs). Avalie: (1) lacunas de marcas/modelos ativos no Japão em 2026, (2) compatibilidade técnica de materiais/armazenagem (PVC vs. elastômero vs. hand-poured vs. líquido biodegradável) e densidade de cabeças (resina, estanho/zinco, chumbo, tungstênio), (3) arquitetura de dados (JSON/CSV) para filtros cruzados e recomendação de pareamento Jighead+Worm, e (4) estratégia legal e técnica de mídia/preços para site aberto usando API Rakuten Ichiba, busca direta Amazon JP/Rakuten/Yahoo! Shopping e fallback SVG. Contexto aprovado: lista única sem tiers, ordenação por volume, inclusão de descontinuados/estoque com tag, 26 marcas de Worms e 23 marcas de Jigheads listadas acima.
```
# Major Craft: textos lidos de ferramentas/brutos/majorcraft; medidas e preços copiados da tabela SPEC de cada página.
import re, html, json
U='https://www.majorcraft.co.jp/wp-content/uploads/'
P=[ # id, tipo, nome, nomeJa, foto, resumo
 ('adw-zr','worm','Aji-Do Worm Zero Resist','鯵道ワーム ゼロレジスト',U+'2026/10/ADW-ZR3_01.png',dict(tamanho=['3 pol.'],pecas=['8'],preco=480)),
 ('baio-ai2','worm','Bio Bait Ai-Tail','バイオベイト アイテール',U+'2024/10/BAIO-2.png',dict(tamanho=['2 pol.'],pecas=['8'],preco=730)),
 ('ad-head','jighead','Aji-Do Head','鯵道ヘッド',U+'2025/04/ajido-head-1.png',dict(pesoG=['0.4','0.6','0.8','1.0','1.25','1.5','1.75','2.0'],anzol=['金針 M (0.4–1.0 g)','金針 L (1.5–3.0 g)'],pecas=['5'],preco=380)),
 ('ad-head-mame','jighead','Aji-Do Head Mame Aji','鯵道ヘッド 豆アジ',U+'2025/04/ajido-head-mame-1.png',dict(pesoG=['0.4','0.6','0.8','1.0','1.25','1.5'],anzol=['金針 SS','金針 S'],pecas=['5'],preco=380)),
 ('ad-bachhead','jighead','Aji-Do Bachikon Head','鯵道 バチコンヘッド',U+'2025/04/ajido-bachikon-head_pake.png',dict(pesoG=['0.2','0.3','0.4','0.5'],anzol=['L (金)'],pecas=['5'],preco=440)),
 ('gshead','jighead','Rock Liver Gekisasu Head','ロックライバー ゲキサスヘッド',U+'2025/04/hekisus-head-1.png',dict(pesoG=['0.6','0.8','1.0','1.25','1.5','1.75','2.0','2.5','3.0'],anzol=['ゲキサスフック #6'],pecas=['5'],preco=410)),
 ('gshead-tg','jighead','Rock Liver Gekisasu Head TG','ロックライバー ゲキサスヘッドTG',U+'2024/10/gekisasu-head_2-1.png',dict(pesoG=['0.6','0.8','1.0','1.25','1.5','2.0','2.5','3.0'],anzol=['ゲキサスフック #8','ゲキサスフック #6'],pecas=['3'],preco=490)),
]
out=[]
for i,tipo,nome,ja,foto,r in P:
    s=open(f'ferramentas/brutos/majorcraft/{i}.html',errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t));L=[x.strip() for x in t.split('\n') if x.strip()]
    b=L.index('SPEC')
    a=next(n for n,x in enumerate(L) if n>100 and any(c in x for c in '。！') )-1
    desc=' '.join(x for x in L[a+1:b] if not x.startswith('＜') and x not in ('SALT','LIGHT GAME','MAJOR CRAFT FACTORY','LURE','JIG・HEAD','NEW','NEW COLOR') and not x.startswith('※') and not x.startswith('サイズ比較'))
    pm=r.pop('preco',None)
    out.append(dict(id=i,marca='major-craft',tipo=tipo,nome=nome,nomeJa=ja,categoria=['ライトゲーム'],url=f'https://www.majorcraft.co.jp/lure/{i}/',fotoOrigem=foto,descricaoJa=desc[:700],
        resumo=dict(tamanho=r.get('tamanho',[]),pesoG=r.get('pesoG',[]),anzol=r.get('anzol',[]),pecas=r.get('pecas',[]),precoMin=pm,precoMax=None)))
# ultra head (7 a 42 g) e outros jigheads pesados ficaram de fora: não são light game
json.dump(out,open('data/produtos/major-craft.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['id'],'|',p['descricaoJa'][:150])

# Xesta: textos de ferramentas/brutos/xesta; medidas, pacotes e preços copiados das tabelas de cada página.
import re, html, json
U='https://xesta.jp/wp/wp-content/uploads/'
P=[ # id, tipo, nome, nomeJa, foto, tamanho, pesoG, anzol, pecas, preco(¥ sem imposto)
 ('velvet-star-2022','worm','Velvet Star 2022','ビロードスター',U+'2022/11/v02los.jpg',['2.5 inch','3.25 inch'],[],[],['7','6'],400),
 ('ajing-needle-2022','worm','Ajing Needle 2022','アジングニードル',U+'2022/11/a02los5.jpg',['2.2 inch','3.2 inch'],[],[],['7','6'],400),
 ('ajing-crawler','worm','Aji Crawler','アジクローラー',U+'2022/11/ajiingcrawler.jpg',['2.0 inch','3.0 inch'],[],[],['7','6'],400),
 ('abare-iwashi','worm','Abare Iwashi','暴れイワシ',U+'2024/12/image-5.jpg',['1.75 inch','2.75 inch'],[],[],['5','4'],620),
 ('ikura-mushi','worm','Ikura Mushi','イクラ虫',U+'2024/12/02.LOS_.jpg',['1.2 inch'],[],[],['6'],650),
 ('creepy-hog','worm','Creepy Hog','クリーピーホッグ',U+'2023/03/creepy.jpg',['2.5 inch','3.5 inch'],[],[],['5'],None),
 ('barret-rib-head','jighead','Bullet Rib Head','バレットリブヘッド',U+'2020/02/barret_img1-1.jpg',[],['0.6','0.8','1.0','1.2','1.5','2.0','2.5','3.0','3.5'],['#8 (0.6–1.5 g)','#6 (1.5–3.5 g)'],['4'],390),
 ('bullet-rib-head-tg','jighead','Bullet Rib Head TG','バレットリブヘッド TG',U+'2025/08/TG_image.jpg',[],['1.5','2.0','2.5','3.0','3.5'],['#8 (1.5, 2.0 g)','#6 (1.5–3.5 g)'],[],None),
 ('star-head-touch-down','jighead','Star Head Touch Down','スターヘッド タッチダウン',U+'2022/07/touchdown1.jpg',[],['0.4','0.6','0.8','1.0','1.2','1.5','2.0','2.5','3.0','3.5'],['#12','#10','#8','#6'],[],390),
 ('star-head-diver-down-ex','jighead','Star Head Diver Down EX','スターヘッド ダイバーダウンEX',U+'2021/10/diverdownex.jpg',[],['0.2','0.4','0.6','0.8','1.0','1.2','1.5','2.0','2.5','3.0','3.5','4.0'],['S #8','M #6','L #4'],[],440),
]
out=[]
for i,tipo,nome,ja,foto,tam,pesos,anz,pcs,preco in P:
    s=open(f'ferramentas/brutos/xesta/{i}.html',errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t));L=[x.strip() for x in t.split('\n') if x.strip()]
    a=L.index('ONLINESHOP') if 'ONLINESHOP' in L else 0
    fim=next((n for n,x in enumerate(L) if n>a and x in ('サイズ','スペック表','ラインナップ','HEAD','カラーバリエーション')),a+12)
    desc=' '.join(x for x in L[a+1:fim] if x not in ('VELVET STAR','BULLET RIB HEAD TG') and not re.fullmatch(r'[A-Z0-9 .\-]+',x))
    out.append(dict(id=i,marca='xesta',tipo=tipo,nome=nome,nomeJa=ja,categoria=['ライトゲーム'],url=f'https://xesta.jp/{i}/',fotoOrigem=foto,descricaoJa=desc[:700],
        resumo=dict(tamanho=tam,pesoG=pesos,anzol=anz,pecas=pcs,precoMin=preco,precoMax=None)))
# de fora: Bullet Rib Magnum, Touch Down Strong (28 a 42 g), After Burner Mini, Venus Crew, Shad Star (3.5 a 6 pol.): não são light game
json.dump(out,open('data/produtos/xesta.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['id'],'|',p['descricaoJa'][:110])

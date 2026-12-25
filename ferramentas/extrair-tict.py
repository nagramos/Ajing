# Tict: lê as páginas de ferramentas/brutos/tict e gera data/produtos/tict.json (medidas, pacotes e preços da tabela de cada página).
import re, html, json
B='https://www.tict-net.com/product/'
IDS=[('briliant12','worm'),('briliant18','worm'),('briliant2','worm'),('briliant25','worm'),('briliant3','worm'),('ajibokko15','worm'),('ajibokko25','worm'),('metabo15','worm'),('bombshad15','worm'),('gyopin17','worm'),('peekaboo22','worm'),('fisitnude27','worm'),('fisitnude37','worm'),('ikashiteru','worm'),
     ('azisuta','jighead'),('azisutatg','jighead'),('bullhead','jighead'),('mebasuta','jighead'),('mebasuta_vc','jighead'),('carokabura','jighead')]
out=[]
for i,tipo in IDS:
    b=open(f'ferramentas/brutos/tict/{i}.html','rb').read()
    try: s=b.decode('utf8')
    except: s=b.decode('cp932','ignore')
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t));L=[x.strip() for x in t.split('\n') if x.strip()]
    a=max(n for n,x in enumerate(L) if x=='PARTS LIST')
    nome=L[a+1]; b2=a+2+(L[a+2]=='ツイート')
    fim=next((n for n,x in enumerate(L) if n>b2 and x in ('カラー詳細','商品名','商品詳細') and False),None)
    corpo=L[b2:]
    cut=next((n for n,x in enumerate(corpo) if x in ('商品名','カラー詳細')),len(corpo))
    if cut==0 or '商品詳細' in corpo[:cut+60]:
        k=corpo.index('商品詳細') if '商品詳細' in corpo else None
        if k is not None and not corpo[:cut]:
            fin=next((n for n,x in enumerate(corpo) if n>k and (x.startswith('【1Pack') or x in ('商品名','カラー詳細'))),k+8)
            corpo=corpo[k:fin]+corpo[fin:]; cut=fin-k
    desc=' '.join(x for x in corpo[:cut] if x not in ('商品詳細','▲クリックで画像変更▲') and not x.startswith('≫'))[:700]
    tab=' '.join(corpo[cut:cut+260])
    pcs=sorted(set(re.findall(r'\d+pcs\.?',tab)),key=lambda x:int(re.match(r'\d+',x).group()))
    precos=sorted({int(x.replace(',','')) for x in re.findall(r'￥([\d,]+)',tab)})
    pesos=list(dict.fromkeys(re.findall(r'\b(\d(?:\.\d+)?)g\b',tab)))
    tam=list(dict.fromkeys(re.findall(r'(\d(?:\.\d)?)\s?(?:インチ|inch|")',nome)))
    if i=='bullhead':
        k=L.index('■ 全サイズ ■'); pesos=re.findall(r'(\d\.\d+)g',' '.join(L[k:k+30])); pesos=list(dict.fromkeys(pesos)); pcs=['5pcs.','15pcs. (HEAVY PACK)']
    if i=='carokabura': tam=['#10','#10-BL','#11','#12']; pcs=['5pcs.']
    img=[x for x in re.findall(r'src="([^"]+\.jpg)"',s) if not x.startswith('s_images/banner')]
    out.append(dict(id=i,marca='tict',tipo=tipo,nome=nome,nomeJa=nome,categoria=['ライトゲーム'],url=B+i+'.html',fotoOrigem=(B+img[0]) if img else None,descricaoJa=desc,
        resumo=dict(tamanho=tam,pesoG=pesos,anzol=[],pecas=pcs,precoMin=precos[0] if precos else None,precoMax=precos[-1] if len(precos)>1 else None)))
json.dump(out,open('data/produtos/tict.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['id'],'|',p['nome'],'|',p['resumo']['tamanho'],p['resumo']['pesoG'][:6],p['resumo']['pecas'],p['resumo']['precoMin'],'|',(p['fotoOrigem'] or 'SEM FOTO')[-34:],'|',p['descricaoJa'][:70])

# Azzurro (Fishing Max): lê ferramentas/brutos/azzurro/prod.json (Shopify) e gera data/produtos/azzurro.json
import json, re, html
d={p['handle']:p for p in json.load(open('ferramentas/brutos/azzurro/prod.json'))['products']}
def tx(p): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',p['body_html'] or ''))).strip()
W=[h for h,p in d.items() if re.search(r'AZW-[A-N]\b',p['title']) and 'AZW-N' not in p['title'] or 'AZW-N' in p['title']]
W=[h for h in W if re.search(r'AZW-[A-N]',d[h]['title'])]
W+=['4549106085710','4549106058509','4549106081309']
J=['4549106106101']
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for h in lista:
        p=d[h]; t=tx(p); ti=p['title']
        m=re.search(r'AZW-([A-N])',ti)
        nome=('Tetsuwan Light Game Worm AZW-'+m.group(1)) if m else {'4549106085710':'Tetsuwan Light Premium','4549106058509':'Tetsuwan Light Premium Short','4549106081309':'Tetsuwan Light Premium Long','4549106106101':'Tetsuwan Light Jighead TG mini'}[h]
        nomeJa=re.sub(r'【AZZURRO】|\s+(アジ|メバ|ガシ).*$','',ti).replace('～','').strip()
        nomeJa=re.sub(r'\s+(アジング|ライトロック).*$','',nomeJa)
        tam=re.findall(r'(\d(?:\.\d)?)\s?inch',ti)+re.findall(r'約\s?(\d(?:\.\d)?)インチ',t)+re.findall(r'約\s?1\.2インチ',t)
        cm=re.search(r'約\s?(\d(?:\.\d)?)\s?cm',t)
        pcs=re.search(r'(\d+)個入り',t)
        pesos=[]
        if tipo=='jighead': pesos=list(dict.fromkeys(re.findall(r'(\d(?:\.\d)?)g',' '.join(v['title'] for v in p['variants']))))
        img=p['images'][0]['src'].split('?')[0] if p['images'] else None
        out.append(dict(id=h,marca='azzurro',tipo=tipo,nome=nome,nomeJa=nomeJa,categoria=['アジング','メバリング'],url='https://www.fishingmax-webshop.jp/products/'+h,fotoOrigem=img,descricaoJa=t[:900],
          resumo=dict(tamanho=[x+' in' for x in dict.fromkeys(tam)][:1],comprimentoCm=cm.group(1) if cm else None,pesoG=pesos,anzol=[],pecas=[pcs.group(1)] if pcs else [],precoMin=None,precoMax=None)))
json.dump(out,open('data/produtos/azzurro.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'][-6:],'|',p['nome'],'|',p['nomeJa'][:30],p['resumo']['tamanho'],p['resumo']['comprimentoCm'],p['resumo']['pesoG'],p['resumo']['pecas'],'|',(p['fotoOrigem'] or 'SEM')[-24:])

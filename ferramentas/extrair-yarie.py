# Yarie: lê ferramentas/brutos/yarie e gera data/produtos/yarie.json
import re, html, json, urllib.parse
B='https://yarie.net/jp/Salt_product_page/'
W=[('Lure','products_Ajibaku18_jp'),('Lure','products_Ajibaku20_jp'),('Lure','products_Ajibaku28_jp'),('Lure','products_AmiBaits09_jp')]
J=[('Hook',x) for x in ('products_Hook_567AjimebagachJHND_jp','products_Hook_615MiniminiJH_jp','products_Hook_616_619MebaryHayagakeJH_jp','products_Hook_617MebaryBarblessJH_jp','products_Hook_634_635AjimebaRiderJH_jp','products_Hook_637AjimebaGachiJH_jp','products_Hook_645_646AjibakuJH_jp','products_Hook_647AjimebaAmiJH_jp')]
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for d,sl in lista:
        s=open(f'ferramentas/brutos/yarie/{sl}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        k=L.index('CONTACT'); nome=L[k+1]; nomeJa=L[k+2]
        f=L.index('Feature')
        desc=[]
        for x in L[f+1:]:
            if x in ('Buy','Specification') or x.startswith('推奨ジグヘッド') or x.startswith('Hook #') or x=='Target Fish': 
                if desc: break
            desc.append(x)
            if len(' '.join(desc))>700: break
        tf=''
        if 'Target Fish' in L: tf=L[L.index('Target Fish')+1]
        txt=' '.join(L)
        pesos=sorted(set(float(x) for x in re.findall(r'(\d\.\d+)g',txt))) if tipo=='jighead' else []
        tam=re.findall(r'(\d\.\d)inch',nome+' '+nomeJa)
        pack=re.search(r'Standard Pack\s+(\d+) pcs',txt)
        hooks=sorted(set(re.findall(r'Hook #(\d+)',txt)))
        m=re.search(r'content="(https://yarie.net/img/Salt_products/[^"]+\.(?:png|jpg))"',s)
        img=m.group(1) if m else None
        out.append(dict(id=sl.replace('products_','').replace('_jp',''),marca='yarie',tipo=tipo,nome=nome,nomeJa=nomeJa,categoria=['アジング','メバリング'],url=B+d+'/'+sl+'.html',fotoOrigem=img,descricaoJa=' '.join(desc)[:900],alvoJa=tf,
          resumo=dict(tamanho=[x+' in' for x in tam[:1]],pesoG=[str(x) for x in pesos],anzol=['#'+h for h in hooks],pecas=[pack.group(1)] if pack else [],precoMin=None,precoMax=None)))
json.dump(out,open('data/produtos/yarie.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],'|',p['nomeJa'],p['resumo']['tamanho'],p['resumo']['pesoG'][:12],p['resumo']['anzol'],p['resumo']['pecas'],'|',p['alvoJa'],'|',(p['fotoOrigem'] or 'SEM')[-30:],len(p['descricaoJa']))

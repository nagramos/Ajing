# Dreem-Up: lê ferramentas/brutos/dreemup e gera data/produtos/dreemup.json
import re, html, json
W=['maccam','deka-maccam','glilin','dart8','petit-shad','pixy-shad','lean-shad','dorizarie']
J=['dd-head25','peaky-head','masa-head-dart','mosa-head-pro','mosa-head-giga']
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for sl in lista:
        s=open(f'ferramentas/brutos/dreemup/{sl}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        j=next(n for n,x in enumerate(L) if x=='最近の記事')
        i=L.index('ITEM',30); body=L[i+1:j]
        nome=next(x for x in body if x not in ('SOFT LURE','JIG HEAD','HARD LURE','GEARS'))
        k=max(n for n,x in enumerate(body) if x==nome)
        rest=body[k+1:]
        desc=[];
        for x in rest:
            if x.startswith('Color Chart') or x.startswith('●') or re.match(r'^[\d０-９.．]+\s*ｇ',x): break
            desc.append(x)
        desc=' '.join(desc)
        full=' '.join(rest)
        tam=re.findall(r'(\d(?:\.\d)?)\s?inch',' '.join(rest+[nome]))
        tam=list(dict.fromkeys(tam))
        z=str.maketrans('０１２３４５６７８９．','0123456789.')
        pesos=[re.sub(r'ｇ.*','',x.translate(z)).strip() for x in rest if re.match(r'^[\d０-９.．]+\s*ｇ',x)]
        pesos=list(dict.fromkeys(pesos))
        img=[x for x in dict.fromkeys(re.findall(r'src="(https://dreem-up.com/wp-content/uploads/[^"]+\.(?:jpg|png))"',s)) if not re.search(r'logo|staffbn|post\d+ic|-\d+x\d+\.|sticker|bnr|banner',x,re.I)]
        out.append(dict(id=sl,marca='dreemup',tipo=tipo,nome=nome,nomeJa=nome,categoria=['アジング','メバリング'],url=f'https://dreem-up.com/item/{sl}/',fotoOrigem=img[0] if img else None,descricaoJa=desc[:900],
          resumo=dict(tamanho=[x+' in' for x in tam],pesoG=pesos,anzol=[],pecas=[],precoMin=None,precoMax=None)))
json.dump(out,open('data/produtos/dreemup.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],p['resumo']['tamanho'],p['resumo']['pesoG'],'|',(p['fotoOrigem'] or 'SEM')[-26:],'|',len(p['descricaoJa']),p['descricaoJa'][:40])

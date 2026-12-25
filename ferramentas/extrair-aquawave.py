# Aqua Wave (Vivanet): lê ferramentas/brutos/aquawave e gera data/produtos/aqua-wave.json
import re, html, json
W=['dualflow','spark40','spark55','wriggle-shad','aji-pinpin','aji-penpen','super-jaco','flap-eel','muscle-bug','moebi-cb','pila-pila-pilarin','creeper-bug','short-cut-grub']
J=['aw-lock-head','aw-swim-head','nanban-head']
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for sl in lista:
        s=open(f'ferramentas/brutos/aquawave/{sl}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        k=next(n for n,x in enumerate(L) if '（' in x and n>4 and ('/ ' not in x) and len(x)<60) if False else None
        # título: primeira linha após o menu que vem antes de uma linha com "/ ￥"
        j=next(n for n,x in enumerate(L) if '￥' in x)
        nome_ln=L[j-1]
        e=next((n for n,x in enumerate(L) if x=='Product Details'),j+10)
        bloco=L[j-1:e]
        precos=[int(x.replace(',','')) for x in re.findall(r'￥([\d,]+)',' '.join(bloco))]
        tam=re.findall(r'(\d(?:\.\d)?)inch',' '.join(bloco)); pcs=re.findall(r'［(\d+)本入り］',' '.join(bloco))
        pesos=list(dict.fromkeys(re.findall(r'(\d(?:\.\d+)?)g',' '.join(bloco).replace('，',','))))
        desc=[x for x in L[j-1:e] if len(x)>14 and '￥' not in x and not x.startswith('（税別')]
        desc=' '.join(x for x in desc if x!=nome_ln)
        f2=next((n for n,x in enumerate(L) if n>e and x in ('Color Chart','Size Chart','How to Use','Hook Size')),e+12)
        desc=(desc+' '+' '.join(x for x in L[e+1:f2] if len(x)>8))[:900]
        m=re.match(r'(.+?)（(.+?)）',nome_ln); nome=m.group(1) if m else nome_ln; nomeJa=m.group(2) if m else nome_ln
        imgs=[x for x in dict.fromkeys(re.findall(r'https://vivanet.co.jp/wordpress/wp-content/uploads/[^"\s)]+\.(?:jpg|png)',s)) if not re.search(r'-\d+x\d+\.|logo|topics|hakko',x)]
        out.append(dict(id=sl,marca='aqua-wave',tipo=tipo,nome=nome,nomeJa=nomeJa,categoria=['アジング','メバリング'],url=f'https://vivanet.co.jp/aquawave/{sl}/',fotoOrigem=imgs[0] if imgs else None,descricaoJa=desc[:900],
          resumo=dict(tamanho=[x+' in' for x in dict.fromkeys(tam)],pesoG=pesos if tipo=='jighead' else [],anzol=[],pecas=list(dict.fromkeys(pcs))[:2],precoMin=min(precos) if precos else None,precoMax=max(precos) if precos else None)))
json.dump(out,open('data/produtos/aqua-wave.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],'|',p['nomeJa'],p['resumo']['tamanho'],p['resumo']['pesoG'][:9],p['resumo']['pecas'],p['resumo']['precoMin'],'|',(p['fotoOrigem'] or 'SEM')[-22:],len(p['descricaoJa']))

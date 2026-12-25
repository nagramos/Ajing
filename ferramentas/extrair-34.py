# 34 (THIRTY34FOUR): lê ferramentas/brutos/34 e gera data/produtos/34-thirty-four.json.
import re, html, json
W=['jr','octpus','octpus30','plankton','chimerabait','oval-2','orbee','puffnake','tadpole','fishlike','medusa','seadragon','beady']
J=['stream-head','diamond-head','zerogra-head','the-mame','komame','gritterhead','bkhead','driver-head']
def ler(f):
    s=open(f,errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
    return s,[x.strip() for x in t.split('\n') if x.strip()]
out=[]
for tipo,lista,pre,base in (('worm',W,'w_','worm/'),('jighead',J,'jh_','ajing-head/')):
    for sl in lista:
        s,L=ler(f'ferramentas/brutos/34/{pre}{sl}.html' if tipo=='worm' else f'ferramentas/brutos/34/jh_{sl}.html')
        i=max((n for n,x in enumerate(L) if x=='会社概要' and n<80),default=20)
        # título: linha logo após o breadcrumb
        k=next((n for n,x in enumerate(L) if n>i and x=='>' and L[n-1] in ('ワーム','アジング用ジグヘッド','メバリング用ジグヘッド')),None)
        if k is None: print('SEM ESTRUTURA',sl,L[:12]); continue
        nome=L[k+1]
        fim=next((n for n,x in enumerate(L) if n>k and x in ('Color variation','lineup')),k+30)
        corpo=L[k+2:fim]
        corpo=[x for x in corpo if x!=nome and not re.fullmatch(r'[A-Za-z. 0-9]+in\.?',x)]
        desc=' '.join(corpo)
        if tipo=='jighead' or len(desc)<80:
            extra=next((n for n,x in enumerate(L) if x=='ONLINE SHOP'),None)
        rest=' '.join(L[fim:fim+60])
        pesos=list(dict.fromkeys(re.findall(r'(\d(?:\.\d+)?)g',rest))) if tipo=='jighead' else []
        pcs=re.findall(r'入数\s*(\d+)',rest)+re.findall(r'1Pac入数\s*(\d+)',rest)
        pcs=list(dict.fromkeys(pcs)) or re.findall(r'(\d+)(?:個|本|匹)入',rest)[:1]
        pr=re.findall(r'(\d[\d,]*)円',rest) or re.findall(r'(\d[\d,]*)円',' '.join(L))
        tam=re.findall(r'(\d(?:\.\d)?)\s?in',' '.join(L[k:k+5])) if tipo=='worm' else []
        img=[x for x in dict.fromkeys(re.findall(r'(https://34net.jp/wp-content/uploads/[^"\s]+\.(?:jpg|png))',s)) if not re.search(r'-\d+x\d+\.|wormcolor|logo',x)]
        out.append(dict(id=sl,marca='34-thirty-four',tipo=tipo,nome=nome,nomeJa=nome,categoria=['アジング'],url=f"https://34net.jp/products/{base}{sl}",fotoOrigem=img[0] if img else None,descricaoJa=desc[:700],
            resumo=dict(tamanho=[t+' in' for t in tam],pesoG=pesos,anzol=[],pecas=pcs[:1],precoMin=int(pr[0].replace(',','')) if pr else None,precoMax=None)))
json.dump(out,open('data/produtos/34-thirty-four.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],'|',p['resumo']['tamanho'],p['resumo']['pesoG'][:6],p['resumo']['pecas'],p['resumo']['precoMin'],'|',(p['fotoOrigem'] or 'SEM FOTO')[-28:],'|',p['descricaoJa'][:50])

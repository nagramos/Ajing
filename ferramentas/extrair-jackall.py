# Lê as páginas da Jackall (ferramentas/brutos/jackall) e gera data/produtos/jackall.json (worms e jigheads de light game).
import re, html, json, unicodedata
WORMS = ['mellow-ring','pekering','pekering_tidemax','peketail-tidepepper-2','amiami','tidebeat','tidecurly','kibikibinago','deka-kibinago-4755']
JIGS = ['lghead-type-swim','lghead-type-swim_thick-shaft','lghead-type-dart','lghead-type-tg','tideringhead','ajimamemicro_jh']
def uniq(v):
    v=[x for x in dict.fromkeys(v) if x]
    try: return sorted(v,key=lambda x: float(re.sub(r'[^\d.]','',x)))
    except Exception: return v
out=[]
for tipo,lista in (('worm',WORMS),('jighead',JIGS)):
    for sl in lista:
        s=open(f'ferramentas/brutos/jackall/{sl}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        ic=L.index('CATEGORY：'); nome=re.search(r'<title>([^<]*)',s).group(1); nome=html.unescape(nome).split(' - ')[0]
        pre=L[:ic]; ja=next((x for x in reversed(pre) if re.search(r'[ぁ-んァ-ン一-龥]',x) and not x.startswith('SIZE') and x!=nome),'')
        n=ic+1; cats=[]
        KN={'アジ','メバル','フック・ジグヘッド・シンカー','クロダイ (チヌ)','ライトゲーム'}
        while n<len(L) and L[n]!='FEATURE' and L[n]!='SPEC': cats.append(L[n]); n+=1
        tag=next((x for x in cats if x not in KN),''); cats=list(dict.fromkeys(x for x in cats if x in KN))
        cab=[]; rows=[]
        for a in [i for i,x in enumerate(L) if x=='Name']:
            if 'Price' not in L[a:a+8]: continue
            c=[]; m=a
            while L[m]!='Price': c.append(L[m]); m+=1
            c.append('Price'); m+=1
            if L[m]=='JAN': c.append('JAN'); m+=1
            N=len(c); r=[]
            while m+N<=len(L) and L[m]!='Name' and re.search(r'\d',L[m+N-1] or '') and (c[-1]!='JAN' or re.fullmatch(r'\d{13}',L[m+N-1])): r.append(L[m:m+N]); m+=N
            if r and len(c)>=4 and not rows: cab,rows=c,r
        if True:  # tabela só no formato campo/valor (versão celular da página)
            i=0; kv=[]
            while i<len(L):
                if L[i]=='Name' and i+1<len(L) and L[i+1] not in ('Price','Weight','Length') :
                    d={}; j=i
                    while j+1<len(L) and (j==i or L[j]!='Name') and L[j] in ('Name','Weight','Hook','Length','Quantity','Price','JAN'): d[L[j]]=L[j+1]; j+=2
                    if 'Price' in d: kv.append(d)
                    i=j
                else: i+=1
            if kv and len(kv)>len(rows):
                cab=[k for k in ('Name','Weight','Length','Hook','Quantity','Price','JAN') if k in kv[0]]
                rows=[[d.get(k,'') for k in cab] for d in kv]
        col=lambda *k: next((i for i,h in enumerate(cab) if any(x in h for x in k)),None)
        vals=lambda *k: uniq([unicodedata.normalize('NFKC',r[col(*k)]) for r in rows]) if col(*k) is not None else []
        pr=[int(re.sub(r'\D','',x)) for x in vals('Price') if re.search(r'\d',x)]
        sz=vals('Size','Length','サイズ')
        c=next((int(re.search(r'\d+',L[i+1]).group()) for i,x in enumerate(L[:ic]) if x=='COLOR'),None) if False else None
        og=re.search(r'og:image" content="([^"]+)"',s)
        # texto: slogan + frases longas depois de COLOR
        k=L.index('COLOR',n) if 'COLOR' in L[n:] else n
        longas=[x for x in L[k:k+40] if len(x)>45][:3]
        out.append(dict(id=sl,marca='jackall',tipo=tipo,nome=nome,nomeJa=ja,categoria=cats,slogan=tag,url=f'https://www.jackall.co.jp/saltwater/shore-casting/products/lure/{"hook-jighead" if sl in ("bigbacker-jig-sabiki",) else "azi"}/{sl}/',
            fotoOrigem=og.group(1) if og else None,cab=cab,tabela=rows,descricaoJa=(tag+' '+' '.join(longas))[:700],
            resumo=dict(pesoG=vals('Weight'),anzol=vals('Hook'),tamanho=sz,pecas=vals('Quantity'),material=[],precoMin=min(pr) if pr else None,precoMax=max(pr) if pr else None,variacoes=len(rows))))
json.dump(out,open('data/produtos/jackall.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],'|',p['nomeJa'][:14],'|',p['categoria'],'|',p['resumo'],'|','foto' if p['fotoOrigem'] else 'SEM')

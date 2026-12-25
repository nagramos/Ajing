# Issei (Umitaro): lê ferramentas/brutos/issei e gera data/produtos/issei-umitaro.json
import re, html, json
W=['1098','1076','57944','1044','57950','1064','1026','993','956','64977','66828']
J=['568','540','535','69577','70064','531','527','523','71009','66970','519','515']
STOP=('サイズ','JANコード','フック','入数')
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for n in lista:
        s=open(f'ferramentas/brutos/issei/p{n}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        k=L.index('CONTACT'); nome=L[k+1]
        desc=[]
        for x in L[k+2:]:
            if x.startswith('#') or x in STOP or (len(x)<=9 and x.endswith('系')) or x.startswith('→') or x.startswith('オリジナルジグフック') or x=='ヘッド形状': break
            if x in ('NEW SIZE','NEW COLOR COMING SOON','NEW COLOR') or x.startswith('専用設計'): continue
            desc.append(x)
        tab=L[k+2:]
        tam=list(dict.fromkeys(re.findall(r'^(\d(?:\.\d+)?)\s?in$',' \n'.join(tab).replace(' \n','\n'),flags=re.M)))
        pesos=list(dict.fromkeys(re.findall(r'^(\d(?:\.\d+)?)g$','\n'.join(tab),flags=re.M)))
        pr=[int(x.replace(',','')) for x in re.findall(r'^¥([\d,]+)$','\n'.join(tab),flags=re.M)]
        pcs=list(dict.fromkeys(re.findall(r'^(\d{1,2})$','\n'.join(tab),flags=re.M)))[:1]
        og=re.search(r'og:image" content="([^"]+)"',s); img='https://issei.tv'+og.group(1) if og and og.group(1).startswith('/') else (og.group(1) if og else None)
        out.append(dict(id=n,marca='issei-umitaro',tipo=tipo,nome=nome.replace('海太郎 ',''),nomeJa=nome.replace('海太郎 ',''),categoria=['SWライトゲーム'],url=f'https://issei.tv/umitaro/{n}.html',fotoOrigem=img,descricaoJa=' '.join(desc)[:900],
          resumo=dict(tamanho=[x+' in' for x in tam],pesoG=pesos,anzol=[],pecas=pcs,precoMin=min(pr) if pr else None,precoMax=max(pr) if pr else None)))
json.dump(out,open('data/produtos/issei-umitaro.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],p['resumo']['tamanho'],p['resumo']['pesoG'],p['resumo']['pecas'],p['resumo']['precoMin'],'|',(p['fotoOrigem'] or 'SEM')[-24:],'|',len(p['descricaoJa']))

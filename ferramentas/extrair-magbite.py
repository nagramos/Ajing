# Magbite: lê ferramentas/brutos/magbite/p<ID>.html e gera data/produtos/magbite.json
import re, html, json
W=['8113','14435','63587','4251','4957','13006','6459','14449','16085','16087','7124','6161','63720']
J=['10778','16083','4982','6847','57689']
out=[]
for tipo,L in (('worm',W),('jighead',J)):
    for n in L:
        s=open(f'ferramentas/brutos/magbite/p{n}.html',errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
        t=html.unescape(re.sub(r'<[^>]+>','\n',t)); l=[x.strip() for x in t.split('\n') if x.strip()]
        i=l.index('商品概要'); nome=l[i-2]; nomeJa=l[i-1]
        j=next((k for k,x in enumerate(l) if x in('ラインナップ','このアイテムを購入する')),i+40)
        k2=next((k for k,x in enumerate(l) if x=='このアイテムを購入する'),j)
        desc=' '.join(x for x in l[i+1:k2] if x!='ラインナップ')
        spec=' | '.join(l[i+1:k2])
        pr=[int(x.replace(',','')) for x in re.findall(r'¥([\d,]+)',' '.join(l[k2:k2+80]))]
        tam=list(dict.fromkeys(re.findall(r'(\d(?:\.\d)?)\s?inch',nomeJa,re.I)))
        pm=re.search(r'weight\s*[:：]\s*([0-9.g /]+)',spec,re.I)
        pesos=list(dict.fromkeys(re.findall(r'(\d+(?:\.\d+)?)\s?g',pm.group(1)))) if pm else []
        imgs=[u for u in dict.fromkeys(re.findall(r'(?:src|data-src)="(https://magbite\.jp/wp-content/uploads/[^"]+\.(?:jpg|png))"',s)) if not re.search(r'logo|banner|icon|common|header',u,re.I)]
        foto=(imgs[0] if '__' in imgs[0] else re.sub(r'-\d+x\d+(?=\.\w+$)','',imgs[0])) if imgs else None
        out.append(dict(id='mb'+n,marca='magbite',tipo=tipo,nome=nome.title() if nome.isupper() else nome,nomeJa=nomeJa,categoria=['アジ・メバル'],url=f'https://magbite.jp/{n}',fotoOrigem=foto,descricaoJa=desc[:900],
          resumo=dict(tamanho=[x+' in' for x in tam],pesoG=pesos,anzol=[],pecas=re.findall(r'(\d+)pcs',spec)[:1],precoMin=min(pr) if pr else None,precoMax=max(pr) if pr else None),_spec=spec[:400]))
for p in out:
    # pasta 2023/03 e 2023/11 do site devolve 403: usa foto da mesma série
    if p['id']=='mb14435': p['fotoOrigem']='https://magbite.jp/wp-content/uploads/2021/10/MBW10.jpg'
    if p['id']=='mb14449': p['fotoOrigem']='https://magbite.jp/wp-content/uploads/2021/10/MBW08.jpg'
    if p['id']=='mb10778': p['resumo']['pesoG']=['0.3','0.5','0.6','0.8','1.3','2.0','2.5']
json.dump(out,open('data/produtos/magbite.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['id'],'|',p['nome'],'|',p['nomeJa'][:40],'|',p['resumo']['tamanho'],p['resumo']['pecas'],p['resumo']['precoMin'],p['resumo']['precoMax'],'|',(p['fotoOrigem'] or 'SEM')[-30:]);print('    ',p['_spec'][:230])

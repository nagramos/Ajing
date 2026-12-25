# Clear Blue: lê ferramentas/brutos/clearblue e gera data/produtos/clearblue.json
import re, html, json, os
W=['ajeel2-0inch','fuwari-1-8inch','kunoji-1-2inch','rexy2-0inch','ringbonbon1-6inch','ringbonbon2-8inch','sexy-b3-0','sexy-b_2inch','sexy-bsupersoft_2inch','shaddy-2inch','mizoon2-0','namii2-0','curlymonster2-0inch']
J=['sikorohead','sikorohead_soku','saikoroheadmini','saikorohead_jr','saikorohead_jr-tg','saikorohead_fine','saikorohead_finetg','saikorohead_tough','saikorohead_tough-tg','saikorohead_aceex','saikorohead_acetgex','pechankohead_tgex']
z=str.maketrans('０１２３４５６７８９．ｇ','0123456789.g')
out=[]
for tipo,lista in (('worm',W),('jighead',J)):
    for sl in lista:
        f=f'ferramentas/brutos/clearblue/{sl}.html'
        if not os.path.exists(f): print('FALTA',sl); continue
        s=open(f,errors='ignore').read()
        t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S);t=html.unescape(re.sub(r'<[^>]+>','\n',t))
        L=[x.strip() for x in t.split('\n') if x.strip()]
        k=L.index('会社概要'); nome=L[k+1]
        ini=L.index('ホーム',k)+2
        fim=next((n for n,x in enumerate(L) if n>ini and x in ('名前の由来','MOVIE','カラーラインナップ','サイズラインナップ')),ini+40)
        corpo=[x for x in L[ini:fim] if len(x)>=12 or x.startswith('【')]
        desc=' '.join(corpo)
        tam=re.findall(r'(\d(?:\.\d)?)\s*(?:inch|インチ)',nome.translate(z)+' '+sl.replace('-','.'))
        pesos=list(dict.fromkeys(re.findall(r'・(\d(?:\.\d+)?)g',' '.join(L).translate(z) if False else ' '.join(x.translate(z) for x in L))))
        pcs=re.findall(r'(\d+)PCS',' '.join(L))
        imgs=[x for x in dict.fromkeys(re.findall(r'(https://clearbluejp.com/wordpress/wp/wp-content/uploads/[^"\s]+\.(?:jpg|png))',s)) if not re.search(r'-\d+x\d+\.|80428c|logo|pti\.|pro_ti|2016/10/top|nalii',x)]
        out.append(dict(id=sl,marca='clearblue',tipo=tipo,nome=nome,nomeJa=nome,categoria=['アジング'],url=f'https://clearbluejp.com/products/{sl}',fotoOrigem=imgs[0] if imgs else None,descricaoJa=desc[:900],
          resumo=dict(tamanho=[x+' in' for x in tam[:1]],pesoG=pesos,anzol=[],pecas=pcs[:1],precoMin=None,precoMax=None)))
json.dump(out,open('data/produtos/clearblue.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['tipo'][:4],p['id'],'|',p['nome'],p['resumo']['tamanho'],p['resumo']['pesoG'],p['resumo']['pecas'],'|',(p['fotoOrigem'] or 'SEM')[-30:],'|',len(p['descricaoJa']))

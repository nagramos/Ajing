# Coleta as páginas de produto da Daiwa (worms de light game e jigheads) em ferramentas/brutos/daiwa/.
# Lê só páginas públicas, uma de cada vez, com pausa. Uso: python3 -I ferramentas/coletar-daiwa.py
import json, re, subprocess, time, os, html
D='ferramentas/brutos/daiwa'; os.makedirs(D, exist_ok=True)
def get(u):
    r=subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}',u],capture_output=True); c,cod=r.stdout.rsplit(b'\n',1)
    return c.decode('utf8','ignore') if cod==b'200' else None
achados={}
for tipo in ('worms','jigheads'):
    base=json.load(open(f'data/marcas/{tipo}/daiwa.json'))['links'][0]['url']
    for pg in range(1,8):
        s=get(re.sub(r'page=\d+',f'page={pg}',base)); time.sleep(1)
        if not s: break
        ids=[i for i in dict.fromkeys(re.findall(r'/jp/product/([a-z0-9]{7})"',s))]
        novos=[i for i in ids if (tipo,i) not in achados]
        print(tipo,pg,len(ids),len(novos))
        if not novos: break
        for i in novos: achados[(tipo,i)]=1
out=[]
for (tipo,i) in achados:
    p=f'{D}/{i}.html'
    if not os.path.exists(p):
        s=get(f'https://www.daiwa.com/jp/product/{i}'); time.sleep(1.2)
        if not s: print('falhou',i); continue
        open(p,'w').write(s)
    s=open(p,errors='ignore').read()
    t=html.unescape(re.search(r'<title>([^<]*)',s).group(1)).split('｜')[0]
    out.append(dict(lista=tipo,id=i,titulo=t))
json.dump(out,open(f'{D}/_indice.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['lista'],o['id'],o['titulo'])

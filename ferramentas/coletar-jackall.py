# Coleta páginas de produto da Jackall (categorias アジ e フック・ジグヘッド) em ferramentas/brutos/jackall/. Só páginas públicas, com pausa.
import re, subprocess, time, os, html, json
D='ferramentas/brutos/jackall'; B='https://www.jackall.co.jp/saltwater/shore-casting/products/'
def get(u):
    r=subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}',u],capture_output=True); c,cod=r.stdout.rsplit(b'\n',1)
    return c.decode('utf8','ignore') if cod==b'200' else None
urls=[]
for cat in ('azi','hook-jighead'):
    for pg in (1,2,3):
        s=get(B+f'category/{cat}/'+('' if pg==1 else f'page/{pg}/')); time.sleep(1)
        if not s: break
        novos=[u for u in dict.fromkeys(re.findall(r'products/lure/(?:azi|hook-jighead)/[a-z0-9_-]+/',s)) if u not in urls]
        if not novos: break
        urls+=novos
out=[]
for u in urls:
    slug=u.strip('/').split('/')[-1]; p=f'{D}/{slug}.html'
    if not os.path.exists(p):
        s=get(B[:-9]+u if False else 'https://www.jackall.co.jp/saltwater/shore-casting/'+u); time.sleep(1.2)
        if not s: print('falhou',u); continue
        open(p,'w').write(s)
    s=open(p,errors='ignore').read()
    t=html.unescape(re.search(r'<title>([^<]*)',s).group(1)).split(' - ')[0]
    out.append(dict(slug=slug,url='https://www.jackall.co.jp/saltwater/shore-casting/'+u,titulo=t))
json.dump(out,open(f'{D}/_indice.json','w'),ensure_ascii=False,indent=1)
for o in out: print(o['slug'],'|',o['titulo'])

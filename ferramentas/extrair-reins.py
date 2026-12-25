# Reins (レイン): lê ferramentas/brutos/reins/{w,j}<ID>.html e gera data/produtos/reins.json
import re, html, json, glob, os
out=[]
def nome_en(t): return t
for f in sorted(glob.glob('ferramentas/brutos/reins/[wj]*.html')):
    b=os.path.basename(f); tipo='worm' if b[0]=='w' else 'jighead'; rid=b[1:-5]
    if (tipo=='jighead' and rid in ('104','117')) or (tipo=='worm' and rid in ('1152','567','1116','583')): continue
    s=open(f,errors='ignore').read()
    t=re.sub(r'<script.*?</script>|<style.*?</style>','',s,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',t)); l=[x.strip() for x in t.split('\n') if x.strip()]
    i=l.index('一覧へ戻る'); nome=l[i+1] if l[i+1]!='NEW' else l[i+2]
    k=l.index('製品情報') if '製品情報' in l else len(l)
    desc=' '.join(x for x in l[i+2:k] if x!=nome and x!='NEW')
    k2=next((n for n,x in enumerate(l) if x.startswith('商品画像') or x=='備考' or x=='BASS'),len(l))
    tab=' | '.join(l[k:k2])
    sizes=list(dict.fromkeys(re.findall(r'(\d(?:\.\d+)?)\s?inch',tab)))
    pesos=list(dict.fromkeys(re.findall(r'（(\d+(?:\.\d+)?)g）',tab)))
    pcs=list(dict.fromkeys(re.findall(r'(\d+)\s?[本個]',tab)))[:2]
    pr=[int(x) for x in re.findall(r'(\d+)円\(税込',tab)]
    im=[u for u in re.findall(r'<img[^>]+src="(/files/libs/\d+/[pm]/[^"?]+)',s)]
    pim=[u for u in im if '/p/' in u and '/4848/' not in u]; im=[u for u in im if '/4848/' not in u]
    foto='https://rein-jp.com'+(pim[0] if pim else (im[0] if im else '')) if (pim or im) else None
    if not foto: continue
    out.append(dict(id=('w' if tipo=='worm' else 'j')+rid,marca='reins',tipo=tipo,nome=nome,nomeJa=nome,categoria=['アジング'],url=f'https://rein-jp.com/pages/33?detail=1&b_id={"191" if tipo=="worm" else "95"}&r_id={rid}',fotoOrigem=foto,descricaoJa=desc[:900],
      resumo=dict(tamanho=[x+' in' for x in sizes][:3],pesoG=pesos,anzol=[],pecas=pcs,precoMin=min(pr) if pr else None,precoMax=max(pr) if pr else None),_tab=tab[:200]))
json.dump(out,open('data/produtos/reins.json','w'),ensure_ascii=False,indent=1)
for p in out: print(p['id'],p['nome'][:22],p['resumo']['tamanho'],p['resumo']['pesoG'][:3],p['resumo']['pecas'],p['resumo']['precoMin'],(p['fotoOrigem'] or 'SEM')[-30:])

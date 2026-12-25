# Copia a foto principal de cada produto (campo fotoOrigem) para fotos/<marca>/<id>.webp e registra no manifesto.
# O manifesto (data/fotos-manifesto.json) fica no git; as imagens não (vão para o R2). Só lê o endereço oficial, sem contornar bloqueios.
# Uso: python3 -I ferramentas/coletar-fotos.py data/produtos/duo-tetraworks.json
import json, sys, hashlib, subprocess, os, datetime, io
from PIL import Image
M = 'data/fotos-manifesto.json'
man = json.load(open(M)) if os.path.exists(M) else {}
for arq in sys.argv[1:]:
    for p in json.load(open(arq)):
        if not p.get('fotoOrigem'): continue
        chave = f"{p['marca']}/{p['id']}"
        r = subprocess.run(['curl','-s','-m','40','-w','\n%{http_code}',p['fotoOrigem']],capture_output=True)
        corpo, cod = r.stdout.rsplit(b'\n',1)
        if cod != b'200': print('FALHOU', chave, cod); continue
        im = Image.open(io.BytesIO(corpo))
        if im.mode in ('RGBA','LA','P'):  # PNG com transparência: fundo branco (senão vira preto)
            im = im.convert('RGBA'); fundo = Image.new('RGBA', im.size, (255,255,255,255)); fundo.alpha_composite(im); im = fundo
        im = im.convert('RGB'); im.thumbnail((900,900))
        os.makedirs(f"fotos/{p['marca']}", exist_ok=True)
        im.save(f"fotos/{chave.split('/')[0]}/{p['id']}.webp", 'WEBP', quality=85)
        man[chave] = dict(produto=p['nome'], origem=p['fotoOrigem'], paginaFabricante=p['url'], sha256Original=hashlib.sha256(corpo).hexdigest(),
                          bytesOriginal=len(corpo), larguraAltura=list(im.size), copiadoEm=datetime.date.today().isoformat(), r2=None)
        print('ok', chave, im.size, len(corpo))
json.dump(man, open(M,'w'), ensure_ascii=False, indent=1)

#!/usr/bin/env python3
"""Monta a home do Light Game a partir do catálogo completo.

Entrada: a lista D de prototipo/index.html, data/fotos-manifesto.json e modelo.html.
Saída (pasta escolhida): index.html, dados.js, fontes/, img/ e, com --baixar, fotos/.
A prévia publicada usa --previa --baixar --pacotes (poucos arquivos; fotos carregadas por marca).

  python3 ferramentas/home-v4/montar.py SAIDA --previa --baixar   # prévia com fotos locais
  python3 ferramentas/home-v4/montar.py SAIDA                     # site: fotos do R2
"""
import argparse, base64, json, pathlib, re, shutil, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent

ap = argparse.ArgumentParser()
ap.add_argument('saida')
ap.add_argument('--previa', action='store_true', help='faixa de prévia e fotos em caminho relativo')
ap.add_argument('--pacotes', action='store_true', help='fotos agrupadas por marca (só para publicar a prévia)')
ap.add_argument('--baixar', action='store_true', help='baixa as fotos do R2 para SAIDA/fotos')
a = ap.parse_args()
saida = pathlib.Path(a.saida)

html = (RAIZ / 'prototipo/index.html').read_text(encoding='utf8')
ini = html.index('[', re.search(r'const D=\[', html).start())
D, _ = json.JSONDecoder().raw_decode(html[ini:])
fotos = json.loads((RAIZ / 'data/fotos-manifesto.json').read_text(encoding='utf8'))

# nome curto para chips e cards; o nome completo (com a linha) aparece na ficha
CURTO = {'DUO · TETRA WORKS': 'DUO', 'Gamakatsu (Yoihime)': 'Gamakatsu', 'odz (Dohitomi)': 'odz', 'Arukazik Japan': 'Arukazik'}
ALVO = {'Mebaru e Aji': 'Aji e Mebaru'}


def sem_marca(nome, marca):
    """Tira a marca repetida do começo do nome (o card já mostra a marca)."""
    curto = re.sub(r'^%s\s+' % re.escape(marca), '', nome, flags=re.I)
    return curto or nome


def resumo(spec):
    """Uma linha para o card: tamanho; sem tamanho, peso."""
    d = dict(spec)
    for k in ('Comprimento', 'Tamanho', 'Tamanhos', 'Peso', 'Pesos'):
        v = d.get(k)
        if not v:
            continue
        partes = v.split(' / ')
        if len(partes) > 2:
            return f'{partes[0]} a {partes[-1]}'
        itens = v.split(', ')
        if len(itens) > 2:
            return f'{itens[0]} a {itens[-1]}'
        return v
    return ''


out, sem_foto = [], []
for p in D:
    f = fotos.get(p['chave'], {}).get('r2')
    if not f:
        sem_foto.append(p['chave'])
        continue
    m = CURTO.get(p['marcaNome'], p['marcaNome'])
    out.append(dict(
        n=sem_marca(p['nome'], m), nj=p['nomeJa'], m=m, ml=p['marcaNome'], t=p['tipo'], k0=p['chave'],
        f=f'fotos/{p["chave"]}.webp' if a.previa else f, r2=f, r=resumo(p['spec']), al=ALVO.get(p['alvo'], p['alvo']),
        sp=p['spec'], pr=p['preco'], pt=p['pt'], ja=p['ja'], u=p['url'], b=p['busca']))
if sem_foto:
    sys.exit(f'sem foto no manifesto: {sem_foto}')

saida.mkdir(parents=True, exist_ok=True)
for pasta in ('fontes', 'img'):
    shutil.copytree(AQUI / pasta, saida / pasta, dirs_exist_ok=True)

if a.baixar:
    def baixa(p):
        destino = saida / f'fotos/{p["k0"]}.webp'
        if destino.exists() and destino.stat().st_size:
            return None
        destino.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(p['r2'], headers={'User-Agent': 'Mozilla/5.0 (montar-home)'})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                destino.write_bytes(r.read())
        except Exception as e:  # não insistir nem contornar bloqueio
            return f'{p["r2"]}: {e}'
    with ThreadPoolExecutor(6) as ex:
        erros = [e for e in ex.map(baixa, out) if e]
    if erros:
        print(len(erros), 'fotos falharam, ex.:', erros[:3], file=sys.stderr)

CARREGADOR = ''
if a.pacotes:
    packs = {}
    for p in out:
        pasta, nome = p['k0'].split('/')
        packs.setdefault(pasta, {})[nome] = base64.b64encode((saida / f'fotos/{p["k0"]}.webp').read_bytes()).decode()
        p['f'] = 'data:image/gif;base64,R0lGODlhAQABAAAAACwAAAAAAQABAAA=#k=' + p['k0']
    (saida / 'pacotes').mkdir(exist_ok=True)
    for pasta, fotos_ in packs.items():
        (saida / f'pacotes/{pasta}.json').write_text(json.dumps(fotos_), encoding='utf8')
    CARREGADOR = (AQUI / 'pacotes.js').read_text(encoding='utf8')

for p in out:
    del p['k0'], p['r2']
(saida / 'dados.js').write_text('const D=' + json.dumps(out, ensure_ascii=False, separators=(',', ':')).replace('},{', '},\n{') + ';\n', encoding='utf8')

MARCA = ('<svg class="marca" viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="22" r="21" fill="#d4432a"/><g stroke-linecap="round">'
         '<path d="M9 30 L24 12" stroke="#fff" stroke-width="5"/><path d="M13 35 L30 16" stroke="#6fb3bf" stroke-width="5"/><path d="M19 38 L35 21" stroke="#0f1f3d" stroke-width="5"/></g>'
         '<g fill="#d4432a"><circle cx="24" cy="12" r="1.4"/><circle cx="30" cy="16" r="1.4"/><circle cx="35" cy="21" r="1.4"/></g></svg>')
FAIXA = ('<div class="previa" id="pv"><div class="wrap"><strong>Prévia para aprovar.</strong><span>Card:</span>'
         '<button type="button" class="chip" data-card="limpo" aria-pressed="true">limpo</button>'
         '<button type="button" class="chip" data-card="links" aria-pressed="false">com links</button></div></div>')
pag = (AQUI / 'modelo.html').read_text(encoding='utf8').replace('<!--MARCA-->', MARCA).replace('<!--PREVIA-->', FAIXA if a.previa else '')
if CARREGADOR:
    pag = pag.replace('</body>', f'<script>\n{CARREGADOR}</script>\n</body>')
(saida / 'index.html').write_text(pag, encoding='utf8')
print(len(out), 'iscas,', len({p['m'] for p in out}), 'marcas →', saida)

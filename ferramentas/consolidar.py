#!/usr/bin/env python3
"""Consolida e valida os dados do Light Game. Gera o dado único que o site (Astro) vai ler.

Entrada : data/produtos/*.json (um por marca) + data/traducoes.json + data/fotos-manifesto.json
Saída   : data/consolidado/iscas.json     (uma entrada por isca, já higienizada)
          data/consolidado/marcas.json    (marcas, contagens por tipo)
          data/consolidado/pendencias.json (avisos que não travam, para revisão humana)

Uso (a partir da raiz do repositório):
  python3 -I ferramentas/consolidar.py            # gera os arquivos e valida
  python3 -I ferramentas/consolidar.py --validar  # só valida (não grava); sai com código 1 se houver erro

Erro trava (código 1). Aviso vai para pendencias.json. Nada aqui inventa dado: só traduz o glossário fixo
de lib_dados.py, limpa lixo de página e normaliza formato.
"""
import json, re, sys, unicodedata
from collections import Counter

sys.path.insert(0, 'ferramentas')
import itens as _itens
from lib_dados import (japones_fora_de_parenteses, ja_curto, limpar_ja, normalizar_preco, resumo_card, spec_ptbr, CORTES_JA)

SO_VALIDAR = '--validar' in sys.argv
TIPOS = {'worm', 'jighead', 'plug', 'metal'}
LIMITE_METAL_G = 9          # regra do dono (26/12): metal e vibração só até 9 g
FOTO_PEQUENA = 350          # lado maior, em px

# nome curto para chips e cards; o nome completo (com a linha) aparece na ficha
CURTO = {'DUO · TETRA WORKS': 'DUO', 'Gamakatsu (Yoihime)': 'Gamakatsu', 'odz (Dohitomi)': 'odz', 'Arukazik Japan': 'Arukazik'}
ALVO = {'Mebaru e Aji': 'Aji e Mebaru'}


def sem_marca(nome, marca):
    """Tira a marca repetida do começo do nome (o card já mostra a marca)."""
    curto = re.sub(r'^%s\s+' % re.escape(marca), '', nome, flags=re.I)
    return curto or nome


def slug(txt):
    s = unicodedata.normalize('NFKD', txt).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def pesos_g(spec):
    """Todos os pesos (g) escritos nas linhas Peso/Pesos da spec."""
    out = []
    for k, v in spec:
        if k in ('Peso', 'Pesos'):
            out += [float(x) for x in re.findall(r'(\d+(?:\.\d+)?)', v.replace(',', '.').replace('g', ' '))]
    return out


manifesto = json.load(open('data/fotos-manifesto.json', encoding='utf8'))
brutos = _itens.carregar()

# notas de revisão que vêm do JSON da marca (campo "notas")
notas = {}
import glob
for f in glob.glob('data/produtos/*.json'):
    for p in json.load(open(f, encoding='utf8')):
        if p.get('notas'):
            notas[f"{p.get('marca')}/{p['id']}"] = p['notas']

erros, avisos = [], []
iscas = []
vistas = set()
for b in brutos:
    ch = b['chave']
    marca = CURTO.get(b['marcaNome'], b['marcaNome'])
    spec = spec_ptbr(b['spec'])
    ja = limpar_ja((b['ja'] or '').replace('\n', ' '))
    f = manifesto.get(ch, {})
    preco = normalizar_preco(b['preco']) or None
    aberto = bool(preco and 'aberto' in preco)          # fabricante não publica preço de tabela (オープン価格)
    if preco and ('não informado' in preco or aberto):
        preco = None
    item = dict(
        chave=ch, marcaDir=ch.split('/')[0], id=ch.split('/', 1)[1], rota=f'/iscas/{ch}/',
        marca=marca, marcaSlug=slug(marca), marcaNome=b['marcaNome'],
        tipo=b['tipo'], nome=b['nome'], nomeCurto=sem_marca(b['nome'], marca), nomeJa=b['nomeJa'],
        alvo=ALVO.get(b['alvo'], b['alvo']), alvoJa=b['alvoJa'],
        preco=preco, precoAberto=aberto,
        spec=spec, resumoCard=resumo_card(spec),
        pt=b['pt'], ja=ja or None, jaCurto=ja_curto(ja) or None,
        url=b['url'], busca=b['busca'],
        foto=f.get('r2'), fotoOrigem=f.get('origem'), fotoLarguraAltura=f.get('larguraAltura'),
    )
    if f.get('fundoEscuro'):
        item['fundoEscuro'] = True
        item['fundoCor'] = f['fundoCor']
    if ch in notas:
        item['notas'] = notas[ch]
    iscas.append(item)

    # ------------------------------------------------------------ validação
    def erro(msg): erros.append(f'{ch}: {msg}')
    def aviso(tipo, msg): avisos.append(dict(chave=ch, nome=item['nome'], tipo=tipo, detalhe=msg))

    if ch in vistas: erro('chave duplicada')
    vistas.add(ch)
    if item['tipo'] not in TIPOS: erro(f"tipo inválido: {item['tipo']}")
    if not item['nome'] or not item['nomeJa']: erro('sem nome ou nome em japonês')
    if not re.match(r'https?://', item['url'] or ''): erro(f"url do fabricante inválida: {item['url']}")
    elif item['url'].startswith('http://'): aviso('link sem https', 'o site do fabricante só responde em http')
    if not item['busca']: erro('sem termo de busca em japonês')
    if not item['foto']: erro('sem foto no R2 (manifesto)')
    if not item['pt']: erro('sem texto em português')
    for k, v in spec:
        if japones_fora_de_parenteses(v): erro(f'spec com japonês: {k}: {v}')
    if ja and re.search('|'.join(CORTES_JA), ja): erro('descrição japonesa ainda tem rodapé/menu')
    if item['preco'] and re.search(r'imposto\)\s*\(', item['preco']): erro(f"nota de imposto repetida: {item['preco']}")
    if item['tipo'] == 'metal':
        pg = pesos_g(spec)
        if pg and max(pg) > LIMITE_METAL_G: erro(f'metal com peso acima de {LIMITE_METAL_G} g: {max(pg)} g')
    if item['marcaSlug'] == '': erro('marca sem slug')

    # avisos (não travam)
    if not item['resumoCard']: aviso('card sem medida', 'não há tamanho, peso, anzol nem embalagem na fonte coletada')
    if not item['ja']: aviso('sem texto japonês', 'a página oficial coletada não trouxe descrição')
    if not spec: aviso('sem spec', 'nenhuma medida estruturada')
    if not item['preco']: aviso('sem preço de tabela', 'preço aberto (o fabricante não publica)' if item['precoAberto'] else 'não coletado')
    if item['pt'] and len(item['pt']) < 40: aviso('texto PT curto', item['pt'])
    if item['pt'] and 'preencher depois' in item['pt']: aviso('texto PT provisório', 'menciona "preencher depois"')
    la = item['fotoLarguraAltura']
    if la and max(la) < FOTO_PEQUENA: aviso('foto pequena', f'{la[0]}×{la[1]} px')
    if la and la[1] and la[0] / la[1] > 3: aviso('foto muito larga', f'{la[0]}×{la[1]} px (proporção > 3:1)')
    if not re.search(r'Aji|Mebaru|Light game', item['alvo']): aviso('alvo fora de aji/mebaru', item['alvo'])
    if item['tipo'] == 'jighead' and pesos_g(spec) and max(pesos_g(spec)) > LIMITE_METAL_G: aviso('jighead acima de 9 g', f'até {max(pesos_g(spec)):g} g (a regra de 9 g do dono vale para metal; conferir se este entra)')
    if ch in notas: aviso('nota de revisão', ' '.join(notas[ch]))

# fotos no manifesto sem isca (sobra)
for ch in manifesto:
    if ch not in vistas: avisos.append(dict(chave=ch, nome=manifesto[ch].get('produto'), tipo='foto sem isca', detalhe='está no manifesto mas não entra no catálogo'))

# marcas
marcas = {}
for it in iscas:
    m = marcas.setdefault(it['marcaSlug'], dict(slug=it['marcaSlug'], nome=it['marca'], nomeCompleto=it['marcaNome'], total=0, tipos=Counter()))
    m['total'] += 1
    m['tipos'][it['tipo']] += 1
lista_marcas = sorted(({**m, 'tipos': dict(m['tipos'])} for m in marcas.values()), key=lambda m: (-m['total'], m['nome'].lower()))

resumo = Counter(a['tipo'] for a in avisos)
print(f'{len(iscas)} iscas, {len(lista_marcas)} marcas | tipos: {dict(Counter(i["tipo"] for i in iscas))}')
print(f'erros: {len(erros)} | avisos: {len(avisos)} {dict(resumo)}')
for e in erros[:40]:
    print('  ERRO', e)

if erros:
    sys.exit(1)
if not SO_VALIDAR:
    import os
    os.makedirs('data/consolidado', exist_ok=True)
    json.dump(iscas, open('data/consolidado/iscas.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(lista_marcas, open('data/consolidado/marcas.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(avisos, open('data/consolidado/pendencias.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('gravado em data/consolidado/')

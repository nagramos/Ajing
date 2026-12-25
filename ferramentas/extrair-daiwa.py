# Lê as páginas da Daiwa em ferramentas/brutos/daiwa e gera data/produtos/daiwa-gekkabijin.json (worms e jigheads de light game).
# Só usa o que a página diz: categoria, tabela de especificações (uma linha por variação), texto do fabricante e foto principal (og:image).
import re, html, json
IND = json.load(open('ferramentas/brutos/daiwa/_indice.json'))
FORA = {'0jtl9pr', '764d2en'}  # sinker de bachicon e assist hook: não é jighead
LIGHT = lambda o: o['lista']=='worms' or (o['lista']=='jigheads' and ('月下美人' in o['titulo']) and o['id'] not in FORA and 'リーダー' not in o['titulo'] and 'アシストフック' not in o['titulo'])
def linhas(s):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = t.replace('\u3000', ' ')
    return [x.strip() for x in t.split('\n') if x.strip()]
saida = []
for o in IND:
    if not LIGHT(o): continue
    s = open(f"ferramentas/brutos/daiwa/{o['id']}.html", errors='ignore').read(); L = linhas(s)
    i0 = next(n for n, x in enumerate(L) if x == 'メニューの開閉')
    nome = L[L.index('製品情報', i0) + 1]
    en = L[L.index('製品情報', i0) + 3]
    cat = L[L.index('製品情報', i0) + 4:L.index('製品情報', i0) + 7]
    # texto do fabricante: depois do parágrafo padrão da linha Gekkabijin até 製品詳細
    fim = next((n for n, x in enumerate(L) if x == '製品詳細'), len(L))
    padrao = next((n for n, x in enumerate(L) if '月下美人の艶やかな輝き' in x), None)
    ini = (padrao + 1) if padrao else L.index('製品情報', i0) + 8
    desc = ' '.join(L[ini:fim])[:700]
    # tabela de especificações
    a = next((n for n, x in enumerate(L) if x in ('製品スペック', 'スペック')), None)
    cab, linhas_t = [], []
    if a is not None and L[a + 1] == 'アイテム':
        n = a + 1
        while not re.search(r'月下美人|ハンター|ビーム', L[n]) or L[n] == 'アイテム' or len(cab) < 2: cab.append(L[n]); n += 1
        N = len(cab)
        while n + N <= len(L) and re.fullmatch(r'\d{13}', L[n + N - 1] or ''):
            linhas_t.append(L[n:n + N]); n += N
    og = re.search(r'og:image" content="([^"]+)"', s)
    prod = dict(id=o['id'], marca='daiwa-gekkabijin', tipo='worm' if o['lista']=='worms' else 'jighead', nome=nome, nomeEn=en, categoria=cat,
                url=f"https://www.daiwa.com/jp/product/{o['id']}", fotoOrigem=html.unescape(og.group(1)) if og else None,
                tabelaCabecalho=cab, tabela=linhas_t, descricaoJa=desc)
    saida.append(prod)
json.dump(saida, open('data/produtos/daiwa-gekkabijin.json', 'w'), ensure_ascii=False, indent=1)
for p in saida: print(p['tipo'][:4], p['id'], p['nome'][:28], '|', p['categoria'][-1][:14], '|', len(p['tabela']), 'var |', ','.join(p['tabelaCabecalho'][1:4])[:40], '|', 'foto' if p['fotoOrigem'] else 'SEM FOTO')

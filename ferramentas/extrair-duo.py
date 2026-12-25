# Lê as páginas oficiais da DUO baixadas em ferramentas/brutos/duo e gera data/produtos/duo-tetraworks.json
import re, json, html, sys
ids = [13,14,15,16,17,18,19,20,161,162,21,22,166]
out = []
for i in ids:
    s = open(f'ferramentas/brutos/duo/{i}.html', errors='ignore').read()
    t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S)
    txt = re.sub(r'<[^>]+>', '\n', t); txt = html.unescape(txt)
    txt = re.sub(r'[ \t\u00a0]+', ' ', txt); txt = re.sub(r'\n ?', '\n', txt); txt = re.sub(r'\n+', '\n', txt)
    a = txt.find('\nSALT\n', txt.find('ホーム'))
    j = txt.find('M\nOVIE')
    b = txt[a:j].split('\n')
    b = [x.strip() for x in b if x.strip()]
    nome = b[1] if len(b) > 1 else ''
    # bloco após "（テトラワークス）"
    k = b.index('（テトラワークス）') if '（テトラワークス）' in b else 0
    cat = b[k+1:k+4]
    preco = next((x for x in b if x.startswith('¥')), '')
    cores = [x for x in b if re.match(r'^S\d{3} ', x)]
    def pega(rot):
        for n, x in enumerate(b):
            if x == rot and n+1 < len(b): return b[n+1]
    item = dict(id=i, url=f'https://www.duo-inc.co.jp/product/{i}', nome=nome.replace('TETRA WORKS ','').replace('TETRAWORKS ',''),
                nomeCompleto=nome, nomeJa=b[4] if len(b)>4 else '', categoria=cat, preco=preco, coresN=len(cores),
                comprimento=pega('Length'), pecas=pega('Pieces'), peso=pega('Weight'), tamanho=pega('Size'), anzol=pega('Hook'))
    d = b.index('製品説明') if '製品説明' in b else next((n for n,x in enumerate(b) if x.endswith('製品説明')), -1)
    item['descricaoJa'] = '\n'.join(b[d+1:]) if d>=0 else ''
    out.append(item)
json.dump(out, open('/tmp/duo_extraido.json','w'), ensure_ascii=False, indent=1)
for o in out: print(o['id'], o['nome'], '|', o['nomeJa'], '|', o['categoria'], o['preco'], o['coresN'], o['comprimento'], o['pecas'], o['peso'], o['tamanho'], o['anzol'], '|', o['descricaoJa'][:50].replace('\n',' '))

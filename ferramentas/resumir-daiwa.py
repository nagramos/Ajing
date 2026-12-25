# Resume a tabela de variações da Daiwa em campos simples para a ficha (valores únicos, ordenados) e grava data/produtos/daiwa-gekkabijin.json
import json, re, unicodedata
P = json.load(open('data/produtos/daiwa-gekkabijin.json'))
def uniq(v):
    v = [x for x in dict.fromkeys(v) if x]
    try: return sorted(v, key=lambda x: float(re.sub(r'[^\d.]', '', x)))
    except Exception: return v
for p in P:
    cab = p['tabelaCabecalho']; rows = p['tabela']
    col = lambda *ns: next((i for i, h in enumerate(cab) if any(n in h for n in ns)), None)
    def vals(*ns):
        i = col(*ns); return uniq([r[i] for r in rows]) if i is not None else []
    p['resumo'] = dict(tamanhoInch=vals('inch'), tamanhoMm=vals('（mm）'), tamanho=vals('サイズ') if not vals('inch') and not vals('（mm）') else [], pesoG=vals('自重'),
                       anzol=vals('針）サイズ', 'フックタイプ'), pecas=vals('入数'), material=vals('素材'), tipo=vals('タイプ'))
    if not p['resumo']['pesoG']:  # fallback: peso e tamanho de anzol escritos dentro do nome do item ou das células
        txt = [unicodedata.normalize('NFKC', c) for r in rows for c in r]
        p['resumo']['pesoG'] = uniq([m.group(1) for c in txt for m in [re.search(r'(\d+(?:\.\d+)?)\s*g(?![a-z])', c)] if m])
        if not p['resumo']['anzol']: p['resumo']['anzol'] = uniq([m.group(0) for c in txt for m in [re.search(r'#\d+', c)] if m])
    pr = [int(x.replace(',', '')) for x in vals('価格') if re.fullmatch(r'[\d,]+', x)]
    p['resumo']['precoMin'] = min(pr) if pr else None; p['resumo']['precoMax'] = max(pr) if pr else None
    p['resumo']['variacoes'] = len(rows)
json.dump(P, open('data/produtos/daiwa-gekkabijin.json', 'w'), ensure_ascii=False, indent=1)
for p in P[:3] + P[26:30]: print(p['nome'], p['resumo'])

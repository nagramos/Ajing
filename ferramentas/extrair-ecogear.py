# Lê as páginas da Ecogear (ferramentas/brutos/ecogear) e gera data/produtos/ecogear.json.
import re, html, json
W = ['aji_shokunin_aji_must','aji_shokunin_aji_must-lb','aji_shokunin_soft_sansun','mebaru_shokunin_mebadart','mebaru_shokunin_minnow_ss','mebaru_shokunin_power_shirasu','mebaru_shokunin_straw_tail_grub','ecogear_jukusei_aqua_katsu-aji_straight','ecogear_jukusei_aqua_katsu-aji_komushi','ecogear_jukusei_aqua_katsu-mebaru_minnow','ecogear-jukusei-aqua-shirasu','ecogear_jukusei_aqua_st_grub']
J = ['aji_chon_head','shirasu_head','shirasu_head_fine','ecogear_jig_head',]  # iwashi_head, 3d_jig_head e power_dart_head ficaram de fora: são para peixes maiores (robalo, peixe-sabre)
out = []
for tipo, lista in (('worm', W), ('jighead', J)):
    for sl in lista:
        s = open(f'ferramentas/brutos/ecogear/{sl}.html', errors='ignore').read()
        t = re.sub(r'<script.*?</script>|<style.*?</style>', '', s, flags=re.S); t = html.unescape(re.sub(r'<[^>]+>', '\n', t)); t = t.replace('\u3000', ' ')
        L = [x.strip() for x in t.split('\n') if x.strip()]
        # nome JP = primeira linha após 'JP'; nome EN = linha após 'ECOGEAR'/série, antes de 「
        nomeJa = next(x for x in L if ' | ECOGEAR' in x).split(' | ')[0].strip()
        k = next((n for n, x in enumerate(L) if x == '「' + nomeJa + '」'), None)
        if k is None: k = next(n for n, x in enumerate(L) if x.startswith('「') and n > 3)
        nomeEn = sl.replace('_', ' ').replace('-', ' ').title().replace('Aji Shokunin ', '').replace('Mebaru Shokunin ', '').replace('Ecogear Jukusei Aqua', 'Jukusei Aqua')
        fim = L.index('SPECS') if 'SPECS' in L else len(L)
        desc = ' '.join(x for x in L[k + 1:fim] if x != '■')
        specs = L[fim + 1:L.index('製品一覧', fim)] if '製品一覧' in L[fim:] else []
        og = [x for x in re.findall(r'src="(https://ecogear.jp/wp/wp-content/uploads/[^"]+)"', s) if 'MAIN_' in x]
        pecas = [x for x in specs if re.fullmatch(r'\d+\s*pcs\.', x)]
        inch = [x for x in specs if re.search(r'[″”"] ?(FAT)?\s*/ \d+mm', x)]
        pesos = [re.search(r'\(([\d.]+g)\)', x).group(1) for x in specs if re.search(r'/\d+oz\.\([\d.]+g\)', x.replace(' ', ''))] or [re.search(r'\(([\d.]+g)\)', x).group(1) for x in specs if re.search(r'oz\.\(([\d.]+g)\)', x)]
        anzol = [x for x in specs if re.fullmatch(r'#\d+', x)]
        out.append(dict(id=sl, marca='ecogear', tipo=tipo, nome=nomeEn, nomeJa=nomeJa, categoria=['ライトゲーム'], url=f'https://ecogear.jp/ecogear/{sl}/',
                        fotoOrigem=og[0] if og else None, descricaoJa=desc[:700],
                        resumo=dict(pesoG=list(dict.fromkeys(pesos)), anzol=list(dict.fromkeys(anzol)), tamanho=[re.sub(r'\s+', ' ', x) for x in inch], pecas=list(dict.fromkeys(pecas)), material=[], precoMin=None, precoMax=None, variacoes=len(inch) or len(pesos))))
json.dump(out, open('data/produtos/ecogear.json', 'w'), ensure_ascii=False, indent=1)
for p in out: print(p['tipo'][:4], p['id'], '|', p['nome'], '|', p['nomeJa'], '|', p['resumo']['tamanho'] or p['resumo']['pesoG'], p['resumo']['anzol'], p['resumo']['pecas'], '|', 'foto' if p['fotoOrigem'] else 'SEM')

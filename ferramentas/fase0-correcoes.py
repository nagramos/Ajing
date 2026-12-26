#!/usr/bin/env python3
"""Correções de dados da Fase 0 (higienização). Idempotente: pode rodar de novo sem estragar nada.

Cada correção cita a fonte (página oficial ou arquivo bruto em ferramentas/brutos, que não vai para o git).
Roda a partir da raiz do repositório:  python3 -I ferramentas/fase0-correcoes.py
Mexe em: data/produtos/*.json, data/traducoes.json e data/fotos-manifesto.json.
"""
import glob, json, os, sys

sys.path.insert(0, 'ferramentas')
from lib_dados import limpar_ja

RAIZ_PROD = 'data/produtos'
relatorio = []


def carregar(nome):
    return json.load(open(f'{RAIZ_PROD}/{nome}.json', encoding='utf8'))


def salvar(nome, dados):
    json.dump(dados, open(f'{RAIZ_PROD}/{nome}.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)


def achar(dados, id_):
    return next(p for p in dados if str(p['id']) == str(id_))


# 1) Texto japonês: tira rodapé, menu e tabela colados no fim da descrição ------------------------------
for f in sorted(glob.glob(f'{RAIZ_PROD}/*.json')):
    d = json.load(open(f, encoding='utf8'))
    mudou = 0
    for p in d:
        t = p.get('descricaoJa')
        if t:
            novo = limpar_ja(t)
            if novo != t:
                p['descricaoJa'] = novo
                mudou += 1
                relatorio.append(f"descrição limpa: {os.path.basename(f)} {p['id']} ({len(t)} → {len(novo)} caracteres)")
    if mudou:
        json.dump(d, open(f, 'w', encoding='utf8'), ensure_ascii=False, indent=1)

# 2) DAIWA Gekkabijin Dual Beam: 3 cores com células vazias na tabela oficial -----------------------------
# Fonte: https://www.daiwa.com/jp/product/rr8e0og (tabela de 16 linhas; as 3 últimas vêm com tamanho,
#入数 e 素材 em branco, que valem os da linha de cima: 2 pol., 10 unid., elastômero). O extrator antigo
# descartava células vazias e juntava duas cores numa linha, gerando "2 / 500 pol." e "10, 4550133647338 unid.".
dw = carregar('daiwa-gekkabijin')
db = achar(dw, 'rr8e0og')
if len(db['tabela'][-1]) != 6 or db['tabela'][-1][1] == '500':
    base = db['tabela'][0]
    cores = [('ドットＵＶレッド', '4550133647338'), ('グロードットＵＶグリーン', '4550133647345'), ('ミックスドットＵＶ', '4550133647352')]
    db['tabela'] = db['tabela'][:13] + [[f'月下美人デュアルビーム２ {c}', base[1], base[2], base[3], '500', jan] for c, jan in cores]
    r = db['resumo']
    r.update(tamanhoInch=['2'], pecas=['10'], material=['エラストマー'], precoMin=500, precoMax=500, variacoes=16)
    db['notas'] = ['Tabela oficial: as 3 últimas cores vêm sem tamanho/入数/素材; valem os da linha de cima (conferido na página em 26/12/2026).']
    relatorio.append('Dual Beam (rr8e0og): tabela refeita (16 cores); resumo agora 2 pol., 10 unid., elastômero, ¥500')

# 3) DAIWA Gekkabijin Chibiuo 42: peso 14 g conferido na página oficial ------------------------------------
cb = achar(dw, 'nmoyr33')
cb['notas'] = ['Peso 14 g conforme a tabela oficial (標準自重, 9 cores, todas iguais). Conferido na página em 26/12/2026; '
               'valor alto para 42 mm, então vale revisar antes de destacar o peso na ficha.']
relatorio.append('Chibiuo 42 (nmoyr33): 14 g confirmado na página oficial; nota de revisão registrada')

# 4) DAIWA Chibi Roll: tamanho está só no nome do item (稚美ロール１．７) ---------------------------------------
cr = achar(dw, '8o6exan')
tam = sorted({n.translate(str.maketrans('０１２３４５６７８９．', '0123456789.')).split('稚美ロール')[1].split()[0] for n, *_ in cr['tabela']})
if not cr['resumo']['tamanhoInch'] and len(tam) == 1:
    cr['resumo']['tamanhoInch'] = tam
    relatorio.append(f'Chibi Roll (8o6exan): tamanho {tam[0]} pol. (nome dos 11 itens da tabela oficial)')
salvar('daiwa-gekkabijin', dw)

# 5) Resumos que estavam vazios: valores lidos nas páginas oficiais (ferramentas/brutos) --------------------
ENRIQ = {
    'aqua-wave': {
        'spark40': dict(tamanho=['40 mm']),
        'spark55': dict(tamanho=['55 mm']),
        'aw-swim-head': dict(pesoG=['0.3', '0.6', '0.8', '1.0', '1.25', '1.5', '2.0', '3.0', '4.5'], anzol=['#6', '#8']),
        'nanban-head': dict(pesoG=['0.3', '0.6', '0.8', '1.0'], anzol=['#16']),
    },
    'reins': {
        'j115': dict(pesoG=['0.6', '0.9', '1.2', '1.5', '2.0', '2.5', '3.0', '3.5'], anzol=['#4', '#6', '#8']),
        'j116': dict(pesoG=['1.2', '1.5', '2.0', '2.5'], anzol=['#4', '#6']),
        'j118': dict(pesoG=['0.3', '0.5', '0.75', '1.0', '1.25']),
        'w601': dict(tamanho=['57 mm']),
    },
    'ecogear': {
        'aji_chon_head': dict(pesoG=['0.4', '0.6', '0.9', '1.2', '1.5', '2.0', '2.5']),
    },
    'arukazik': {
        'jackupper': dict(pesoG=['0.4', '0.6', '0.8', '1.0', '1.3', '1.5'], anzol=['#6', '#8', '#10']),
        'jackupper-hw': dict(pesoG=['2.0', '2.5', '3.5'], anzol=['#7']),
        'round-rock': dict(pesoG=['0.4', '0.6', '1.0', '1.5'], anzol=['#4', '#6']),
        'multi-rock': dict(pesoG=['0.6', '0.8', '1.0', '1.3', '1.5', '2.0', '3.0', '5.0'], anzol=['#4', '#6']),
    },
    'issei-umitaro': {
        '515': dict(pesoG=['10', '14', '21', '28']),
    },
    'azzurro': {
        '4549106079818': dict(comprimentoCm='4'),   # AZW-K: 全長4cm (texto do produto)
        '4549106079696': dict(comprimentoCm='8'),   # AZW-I: 全長8cm
        '4549106079337': dict(comprimentoCm='5'),   # AZW-C: 全長5cm
    },
}
for arq, itens in ENRIQ.items():
    d = carregar(arq)
    for id_, campos in itens.items():
        r = achar(d, id_)['resumo']
        for k, v in campos.items():
            if not r.get(k):
                r[k] = v
                relatorio.append(f'{arq}/{id_}: {k} = {v}')
    salvar(arq, d)

# Arukazik: textos oficiais dos 4 jigheads (a página traz o texto; a tradução anterior dizia só "preencher depois")
ARUK = {
    'jackupper': '『Ar.ヘッドジャックアッパー』は、鯵を釣るために生み出されたエサ釣用の“アジ鈎”をベースに、アジング用ジグヘッドとして進化させました。フッキング性能の向上をはかるだけでなく、アジが吸込みやすく上顎に刺さりやすいように設計。【鯵には、“アジ鈎”!!】それがアルカジックジャパンの導き出した結論です！ ●ファインワイヤー採用により、鋭い刺さりと吸込みの良さを実現。貫通性に優れ、フッキング時の総合強度を確保 ●アジ鈎をベースにした形状は、フックポイントをネムらせることで、吸込まれすぎても上顎にフッキングしやすい設計',
    'jackupper-hw': 'アジを強く意識した『ジャックアッパー』の形状をベースに細さと強度の最大公約数から導き出した線径のワイヤーを採用。フィールドから導き出したウエイトの2.0g・2.5g・3.5gをラインアップ。例えば、激流のボトム付近で「ストーン」とした縦の動きにしか反応しない、セレクティブなパターンの大型アジを攻略するためのアイテムです。また、ジャックアッパーの鋭く刺さるフッキング性能を継承。',
    'round-rock': '鈎は魚との唯一の接点！だからこそ信頼のおけるものを使いたい。魚をかけることを追求し、研究しつくされて生まれてきた様々な「鈎」。しかし、奇をてらうようなカタチのものは時の流れと共に淘汰されていきます。理にかなっているからこそ、スタンダードとして存在する。『ラウンドロック』のコンセプトは、ここにあるのです。',
    'multi-rock': 'ライトゲームでは、実に様々なターゲットと出会うことが出来ます。アジ、メバルはもちろん、サバやカマス、小型の根魚など、ライトゲームは多くの魚たちと触れ合います。魚種ごとの食性や、時には同魚種でもコンディションの違いによって異なるアプローチを求められるシーンは決して少なくありません。『マルチロック』のヘッドに備えた2つのアイは、そんな幅広いライトゲームシーンに対応する「拡張性」を発揮します。',
}
ak = carregar('arukazik')
for id_, txt in ARUK.items():
    p = achar(ak, id_)
    if not p.get('descricaoJa'):
        p['descricaoJa'] = txt
        relatorio.append(f'arukazik/{id_}: descrição oficial em japonês incluída')
salvar('arukazik', ak)

# DUO SnipHead / PeasHead: tamanhos e pesos estavam no texto, não na spec -------------------------------------
duo = carregar('duo-tetraworks')
TAM = 'SS 12.5 mm / S 14.5 mm / M 17.5 mm / L 19.5 mm'   # "■サイズ/SS:12.5mm、S:14.5mm、M:17.5mm、L:19.5mm" no texto oficial
for o in duo:
    if o['id'] in (21, 22):
        o['tamanho'] = TAM
        if o['id'] == 21:
            o['anzol'] = None                           # antes guardava a lista de tamanhos no campo errado
            o['peso'] = '0.15 g a 3.0 g'                # SS 0.15 g ... L 3.0 g (texto oficial)
            o['pecas'] = o.get('pecas') or '5本入り'     # "■入数/5本" no texto oficial
        else:
            o['peso'] = '0.3 g a 3.0 g'
salvar('duo-tetraworks', duo)
relatorio.append('DUO SnipHead (21) e PeasHead (22): tamanhos SS–L e faixa de peso passam a constar na spec')

# 6) Traduções: Arukazik (texto oficial agora existe) ---------------------------------------------------------
T = json.load(open('data/traducoes.json', encoding='utf8'))
REV = ' (tradução livre, a revisar)'
T.update({
    'arukazik/jackupper': 'Jighead de cabeça esférica da Arukazik para ajing. Nasceu do “anzol de aji” usado na pesca com isca natural e foi desenvolvido para o aji sugar com facilidade e o anzol cravar no maxilar superior. Arame fino para penetrar bem e sugar bem; a ponta do anzol é inclinada para dentro (nemurase), o que ajuda a fisgar o maxilar superior mesmo se o peixe engolir fundo. Pesos de 0,4 a 1,5 g, anzol #6, #8 e #10.' + REV,
    'arukazik/jackupper-hw': 'Versão pesada (HW) do Jack Upper, com pesos de 2,0, 2,5 e 3,5 g e fio de diâmetro escolhido entre finura e resistência. Pensada para o aji grande e seletivo que só reage a movimentos verticais secos perto do fundo, em correnteza forte. Mantém o fisgamento afiado do Jack Upper, útil também em light game de mebaru quando se prioriza o fisgamento. Anzol #7.' + REV,
    'arukazik/round-rock': 'Jighead de cabeça redonda da Arukazik para light rock. O conceito: o anzol é o único ponto de contato com o peixe, então precisa ser confiável; formas extravagantes somem com o tempo e só o que faz sentido permanece como padrão. Pesos de 0,4 a 1,5 g, anzol #4 e #6.' + REV,
    'arukazik/multi-rock': 'Jighead da Arukazik para light rock com dois olhais na cabeça, que dão “expansibilidade” para cenas variadas do light game: além de aji e mebaru, saba (cavala), kamasu (barracuda) e pequenos peixes de pedra, cada um pedindo uma abordagem diferente. Pesos de 0,6 a 5,0 g, anzol #4 e #6.' + REV,
})
json.dump(T, open('data/traducoes.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)

# 7) Fundo escuro das fotos: mede a borda de cada foto e grava no manifesto ----------------------------------
try:
    from PIL import Image
except ImportError:
    Image = None
mf = json.load(open('data/fotos-manifesto.json', encoding='utf8'))
if Image is not None and os.path.isdir('fotos'):
    escuras = 0
    for chave, m in mf.items():
        f = f'fotos/{chave}.webp'
        if not os.path.exists(f):
            continue
        im = Image.open(f).convert('RGB'); w, h = im.size; px = im.load()
        pts = ([px[x, 0] for x in range(0, w, max(1, w // 24))] + [px[x, h - 1] for x in range(0, w, max(1, w // 24))]
               + [px[0, y] for y in range(0, h, max(1, h // 24))] + [px[w - 1, y] for y in range(0, h, max(1, h // 24))])
        media = tuple(sum(c[i] for c in pts) / len(pts) for i in range(3))
        lum = 0.2126 * media[0] + 0.7152 * media[1] + 0.0722 * media[2]
        m.pop('fundoEscuro', None); m.pop('fundoCor', None)
        if lum < 100:
            m['fundoEscuro'] = True
            m['fundoCor'] = '#%02x%02x%02x' % tuple(round(c) for c in media)
            escuras += 1
    relatorio.append(f'fundo escuro: {escuras} fotos marcadas no manifesto (a análise inicial citava só 6 plugs da JACKALL)')
    json.dump(mf, open('data/fotos-manifesto.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
else:
    relatorio.append('fundo escuro: PIL ou pasta fotos/ ausente, manifesto não alterado')

print('\n'.join(relatorio))

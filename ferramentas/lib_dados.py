"""Funções de higienização usadas pela consolidação e pelas montagens de prévia.

Regra do projeto: não inventar dado. Aqui só se traduz o que a ficha oficial já diz (glossário fixo),
se limpa lixo de página (menu, rodapé) e se normaliza o formato. Nome próprio japonês fica entre parênteses.
"""
import re

JA = re.compile(r'[\u3040-\u30ff\u3400-\u9fff\uff66-\uff9f]')

# ---------------------------------------------------------------- texto japonês da ficha

# Trechos que não pertencem à descrição (rodapé, menu, vídeo, tabela colada). O texto é cortado no primeiro deles.
CORTES_JA = [
    r'\s*S\s?TAFF\s?REPORT', r'\s*スタッフレポート', r'\s*CEOダイアリー', r'\s*プライバシーポリシー',
    r'\s*PRODUCT\s+MOVIE', r'\s*VIDEO\s+製品スペック', r'\s*VIDEO\s*$', r'\s*製品スペック\s+アイテム',
]
_CORTES = re.compile('|'.join(CORTES_JA))


def limpar_ja(txt):
    """Corta rodapé e menu colados no fim da descrição e normaliza espaços."""
    if not txt:
        return txt
    t = re.sub(r'\s+', ' ', txt).strip()
    m = _CORTES.search(t)
    if m:
        t = t[:m.start()].rstrip()
    return t


def ja_curto(txt, limite=260):
    """Primeiras frases do texto japonês, sem cortar no meio de uma frase (só corta no limite se não houver fim de frase)."""
    t = limpar_ja(txt) or ''
    if len(t) <= limite:
        return t
    corte = max(t.rfind(c, 0, limite) for c in '。！？!?')
    return t[:corte + 1] if corte >= limite // 2 else t[:limite].rstrip()


# ---------------------------------------------------------------- spec em japonês -> português

MATERIAL = {'エラストマー': 'Elastômero', '塩ビ': 'PVC (塩ビ)', 'PVC': 'PVC'}
FLUTUACAO = {
    'ヘビーシンキング': 'Heavy sinking (afunda rápido)', 'スローシンキング': 'Slow sinking (afunda devagar)',
    'シンキング': 'Sinking (afunda)', 'フローティング': 'Flutuante', 'サスペンド': 'Suspending (fica parado na água)',
    'ワーム素材ボディ': 'Corpo de material de worm',
}
# Ordem importa: do trecho mais longo para o mais curto.
ANZOL = [
    ('サクサス加工太軸トレブル', 'Treble de haste grossa com tratamento Sakusasu (サクサス) '),
    ('サクサス加工トレブル', 'Treble com tratamento Sakusasu (サクサス) '),
    ('サクサストレブルフック', 'Treble Sakusasu (サクサス) '),
    ('サクサストレブル', 'Treble Sakusasu (サクサス) '),
    ('サクサスフック', 'Anzol Sakusasu (サクサス) '),
    ('サクサス', 'Sakusasu (サクサス)'),
    ('ゲキサスフック', 'Anzol Gekisasu (ゲキサス) '),
    ('シラスミノーフック', 'Anzol Shirasu Minnow '),
    ('メバルフック', 'Anzol Mebaru '),
    ('フッ素コート', 'Revestimento de flúor '),
    ('トリプルフック', ' (triplo)'),
    ('トレブル', ' (treble)'),
    ('フロント/リア', 'Frente/traseiro '),
    ('フロント:', 'Frente: '), ('リア:', 'traseiro: '),
    ('オリジナル', 'Original'),
    ('カルティバ', 'Cultiva'),
    ('金針', 'Anzol dourado (金針)'),
    ('（', ' ('), ('）', ')'),
    ('×2本', ' (×2)'),
    ('(金)', '(dourado)'),
]
_MAPA_ANZOL = dict(ANZOL)
_RE_ANZOL = re.compile('|'.join(re.escape(k) for k, _ in ANZOL))
EMBALAGEM = [('フック付ボディ：2/スペアボディ：1', '2 corpos com anzol + 1 corpo reserva')]


def _limpa(s):
    return re.sub(r'\s+', ' ', s).replace(' )', ')').replace('( ', '(').replace(' ,', ',').strip()


def traduzir_valor(chave, valor):
    """Devolve o valor da spec em português. Valores já em português passam sem mudar."""
    if not JA.search(valor):
        return valor
    if chave == 'Material':
        partes = [p.strip() for p in valor.split(',')]
        return ', '.join(MATERIAL.get(p, p) for p in partes if p in MATERIAL) or valor
    if chave == 'Tipo':
        partes = [p.strip() for p in valor.split('/')]
        out = []
        for p in partes:
            base, _, resto = p.partition(' (')
            t = FLUTUACAO.get(base.strip(), base)
            out.append(t + (' (' + resto if resto else ''))
        return ' / '.join(out)
    if chave == 'Na embalagem':
        for ja, pt in EMBALAGEM:
            valor = valor.replace(ja + ' unid.', pt).replace(ja, pt)
        return valor
    if chave == 'Tamanho':
        v = re.sub(r'(\d+)\s+pol\.\s*under\s*\(約(\d+)mm\)', r'\1 pol. ou menos (cerca de \2 mm)', valor)
        return v
    if chave == 'Anzol':
        v = _RE_ANZOL.sub(lambda m: _MAPA_ANZOL[m.group(0)], valor).replace('_', ' / ')
        return _limpa(v)
    return valor


def spec_ptbr(spec):
    return [[k, traduzir_valor(k, v)] for k, v in spec]


def japones_fora_de_parenteses(txt):
    """True se sobrou japonês fora de parênteses (nome próprio entre parênteses é permitido)."""
    return bool(JA.search(re.sub(r'\([^)]*\)', '', txt)))


# ---------------------------------------------------------------- preço

def normalizar_preco(p):
    """Tira nota de imposto repetida: '(com imposto) (c/ imposto)' vira '(com imposto)'."""
    if not p:
        return p
    p = re.sub(r'\(c/ imposto\)', '(com imposto)', p)
    p = re.sub(r'\(s/ imposto\)', '(sem imposto)', p)
    p = re.sub(r'(\((?:com|sem) imposto\))(\s*\1)+', r'\1', p)
    return re.sub(r'\s+', ' ', p).strip()


# ---------------------------------------------------------------- linha de resumo do card

def resumo_card(spec):
    """Uma linha para o card: comprimento/tamanho, senão peso, senão anzol, senão embalagem, senão variações."""
    d = dict((k, v) for k, v in spec)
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
    if d.get('Anzol'):
        a = d['Anzol']
        return 'Anzol ' + a if a.startswith('#') else a
    if d.get('Na embalagem'):
        return d['Na embalagem']
    if d.get('Variações'):
        return d['Variações'].replace(' (cores e tamanhos)', ' variações')
    return ''

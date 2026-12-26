"""Monta a lista única de iscas (todas as marcas) a partir de data/produtos/*.json + data/traducoes.json.

Cada função por marca lê o JSON da marca e devolve itens já normalizados (spec, preço, alvo, busca).
Quem consome: ferramentas/consolidar.py (dado único do site) e ferramentas/montar-prototipo.py (prévia antiga).
Não depende de /tmp nem de prototipo/index.html. COPIAR=True copia as fotos para prototipo/img (só a prévia usa).
"""
import json, os, re, shutil

COPIAR = False


def _copiar(origem, destino):
    if COPIAR:
        shutil.copy(origem, destino)


PT = {
 13: "Ligado ao aji muito escolado. Com o anel inclinado voltado para cima, afunda devagar; voltado para baixo, afunda mais rápido e sobe menos. De lado, deixa a correnteza virar o worm (deriva). Cauda plana que se mexe com movimentos mínimos da vara.",
 14: "Cauda dupla achatada. Em recolhimento as duas caudas ficam coladas e dão vibração sutil; na queda ou na pausa se abrem. Serve para água turva, aji ativo ou quando há muito aji mas poucas batidas.",
 15: "Reto para aji que engole inteiro. Corpo de seção quadrada que pega água, o que permite deriva. Dorso plano dá estabilidade e melhora o fisgamento; três anéis na ponta da cauda reagem com um pequeno atraso.",
 16: "Reto de boa sucção para aji grande. Corpo afina até a cauda e se dobra bem, o que ajuda a sucção e o fisgamento. Corpo achatado, pode ser espetado na vertical ou na horizontal.",
 21: "Anzol japonês com cabeça de formato exclusivo, amassado no corpo para dar brilho (flash) e segurar o worm sem deslizar. Olhal interno e boca aberta para fisgar com pouco movimento de vara.",
 22: "Cabeça em formato de ervilha, mais larga na frente. Mantém o rumo em linha reta, ao contrário da SnipHead (boa em deriva). Fácil de manter na profundidade, indicada para quem começa no ajing.",
}
ALVO = {'アジ・メバル': 'Aji e Mebaru', '根魚': 'Peixes de fundo rochoso (根魚)', 'クロダイ': 'Kurodai (garoupa-preta japonesa)'}
ALVO_JA = {'アジ・メバル': 'アジ・メバル', '根魚': '根魚', 'クロダイ': 'クロダイ'}
A='https://duo-assets.s3.ap-northeast-1.amazonaws.com/'
ORIGEM={13:'img/2022/08/TW_chop_main-2.jpg',14:'img/2022/08/TW_burny_main-1.jpg',15:'products/main_images/1722218503/TW_pipin.jpg',16:'products/main_images/1722217124/TW_Deliy_main.jpg',17:'img/2019/01/TW_MOVVY_main.jpg',18:'img/2019/01/grapper_S505.jpg',19:'img/2022/08/TW_UBER_main.jpg',20:'img/2022/10/TW_BOKEBOKE_main_2.jpg',161:'products/main_images/1723771824/TW_Jam_main.jpg',162:'products/main_images/1724824400/TW_FUSE_main.jpg',21:'img/2018/10/TW_sniphead-3.jpg',22:'img/2022/09/TW_Peashead_main-1.jpg',166:'products/main_images/1731132098/TW_snipheadTG_main.jpg'}

def daiwa():
    out=[]
    for p in json.load(open('data/produtos/daiwa-gekkabijin.json')):
        r=p['resumo']; spec=[]
        if r['tamanhoInch']: spec.append(('Tamanho', ' / '.join(r['tamanhoInch'])+' pol.'))
        if r['tamanhoMm']: spec.append(('Comprimento', ' / '.join(r['tamanhoMm'])+' mm'))
        if r['pesoG']: spec.append(('Pesos', ', '.join(x.split('（')[0] for x in r['pesoG'])+' g'))
        if r['anzol']: spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['material']: spec.append(('Material', ', '.join(r['material'])))
        if r['pecas']: spec.append(('Na embalagem', ', '.join(r['pecas'])+' unid.'))
        if p['tipo']=='worm' and r['variacoes']: spec.append(('Variações', f"{r['variacoes']} (cores e tamanhos)"))
        pr=f"¥{r['precoMin']:,}" + (f"–¥{r['precoMax']:,}" if r['precoMax']!=r['precoMin'] else '') if r['precoMin'] else ''
        cat=p['categoria']
        alvo='Mebaru e Aji' if p['tipo']=='worm' and 'メバル' in ' '.join(cat) else 'Light game de água salgada'
        alvoJa=next((c for c in cat if 'メバル' in c), 'ライトソルト専用')
        nome=' '.join(w if w.isdigit() else (w if len(w)<=3 and w.isalpha() and w in ('TG','SS','MID','FAT','SW','X') else w.capitalize()) for w in p['nomeEn'].split())
        if COPIAR: os.makedirs('prototipo/img',exist_ok=True)
        _copiar(f"fotos/daiwa-gekkabijin/{p['id']}.webp", f"prototipo/img/d_{p['id']}.webp")
        out.append(dict(chave='daiwa-gekkabijin/'+p['id'], id='d_'+p['id'], nome=nome, nomeJa=p['nome'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/d_{p['id']}.webp", marcaNome='DAIWA · 月下美人 GEKKABIJIN', busca='ダイワ '+p['nome']))
    return out
def jackall():
    out=[]
    for p in json.load(open('data/produtos/jackall.json')):
        r=p['resumo']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace('inch',' pol.').replace('"',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', ', '.join(x.replace('g','') for x in r['pesoG'])+' g'))
        if r['anzol']: spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ', '.join(x.replace('本入り','').replace('本入','') for x in r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,}" + (f"–¥{r['precoMax']:,}" if r['precoMax']!=r['precoMin'] else '') if r['precoMin'] else ''
        alvo='Aji e Mebaru' if 'メバル' in p['categoria'] else 'Aji'
        alvoJa='・'.join(c for c in p['categoria'] if c in ('アジ','メバル'))
        _copiar(f"fotos/jackall/{p['id']}.webp", f"prototipo/img/j_{p['id']}.webp")
        nome=' '.join(w if w in ('LG','TG','HEAD','DART') else w.capitalize() for w in p['nome'].split()) if p['nome'].isascii() else p['nome']
        out.append(dict(chave='jackall/'+p['id'], id='j_'+p['id'], nome=nome, nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/j_{p['id']}.webp", marcaNome='JACKALL', busca='ジャッカル '+p['nomeJa']))
    return out
def ecogear():
    out=[]
    for p in json.load(open('data/produtos/ecogear.json')):
        r=p['resumo']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace('″',' pol.').replace('”',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', ', '.join(x.replace('g','') for x in r['pesoG'])+' g'))
        if r['anzol']: spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ', '.join(x.replace('pcs.','') for x in r['pecas'])+' unid.'))
        i=p['id']
        if 'mebaru' in i: alvo,alvoJa='Mebaru','メバル'
        elif 'aji' in i: alvo,alvoJa='Aji','アジ'
        elif 'jukusei' in i: alvo,alvoJa='Aji, Mebaru e Kasago','アジ・メバル・カサゴ'
        elif i=='shirasu_head': alvo,alvoJa='Mebaru','メバル'
        else: alvo,alvoJa='Light game de água salgada','ライトゲーム'
        _copiar(f"fotos/ecogear/{i}.webp", f"prototipo/img/e_{i}.webp")
        out.append(dict(chave='ecogear/'+i, id='e_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco='', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/e_{i}.webp", marcaNome='ECOGEAR', busca='エコギア '+p['nomeJa']))
    return out
def majorcraft():
    out=[]
    for p in json.load(open('data/produtos/major-craft.json')):
        r=p['resumo']; spec=[]; i=p['id']
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', ', '.join(r['pesoG'])+' g'))
        if r['anzol']: spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ', '.join(r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,}" if r['precoMin'] else ''
        alvo,alvoJa=('Aji e Mebaru','アジ・メバル') if i=='baio-ai2' else (('Aji (bachikon)','アジ') if i=='ad-bachhead' else (('Aji','アジ') if 'ad' in i else ('Light game de água salgada','ライトゲーム')))
        _copiar(f"fotos/major-craft/{i}.webp", f"prototipo/img/m_{i}.webp")
        out.append(dict(chave='major-craft/'+i, id='m_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/m_{i}.webp", marcaNome='MAJOR CRAFT', busca='メジャークラフト '+p['nomeJa']))
    return out
def xesta():
    out=[]
    for p in json.load(open('data/produtos/xesta.json')):
        r=p['resumo']; spec=[]; i=p['id']
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace('inch',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,}" if r['precoMin'] else ''
        if i=='creepy-hog': alvo,alvoJa='Chinu e Rockfish','チヌ・ロックフィッシュ'
        elif i in ('abare-iwashi',): alvo,alvoJa='Mebaru, Kamasu e Aji','メバル・カマス・アジ'
        elif i=='star-head-touch-down': alvo,alvoJa='Mebaru e Aji','メバル・アジ'
        else: alvo,alvoJa='Aji','アジ'
        _copiar(f"fotos/xesta/{i}.webp", f"prototipo/img/x_{i}.webp")
        out.append(dict(chave='xesta/'+i, id='x_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/x_{i}.webp", marcaNome='XESTA', busca='ゼスタ '+p['nomeJa']))
    return out
def keitech():
    out=[]
    for p in json.load(open('data/produtos/keitech.json')):
        r=p['resumo']; i=p['id']; spec=[]
        spec.append(('Tamanhos', ' / '.join(x.replace('"',' pol.') for x in r['tamanho'])))
        spec.append(('Peso de cada worm', ', '.join(r['pesoG'])+' g'))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        _copiar(f"fotos/keitech/{i}.webp", f"prototipo/img/k_{i}.webp")
        alvo,alvoJa=(('Aji e Rockfish (segundo o site)','アジ・ロックフィッシュ') if i=='easy-shaker' else ('Modelo de bass, tamanhos pequenos em light game','バス用（小型サイズ）'))
        out.append(dict(chave='keitech/'+i, id='k_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='worm', alvo=alvo, alvoJa=alvoJa, preco=f"¥{r['precoMin']:,}", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/k_{i}.webp", marcaNome='KEITECH', busca='ケイテック '+p['nomeJa']))
    return out
def tict():
    out=[]
    for p in json.load(open('data/produtos/tict.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join((x+' pol.') if x[0].isdigit() and not x.startswith('#') else x for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(x.replace('pcs.','').strip() for x in r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,}" if r['precoMin'] else 'preço aberto'
        alvo,alvoJa=(('Mebaru','メバル') if i=='mebasuta' else ('Aji e Mebaru','アジ・メバル'))
        _copiar(f"fotos/tict/{i}.webp", f"prototipo/img/t_{i}.webp")
        out.append(dict(chave='tict/'+i, id='t_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/t_{i}.webp", marcaNome='TICT', busca='ティクト '+p['nomeJa']))
    return out
def trintaquatro():
    out=[]
    for p in json.load(open('data/produtos/34-thirty-four.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', r['tamanho'][0]+' pol.'))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        pr=f"¥{r['precoMin']:,}" if r['precoMin'] else 'preço aberto'
        alvo,alvoJa=(('Mebaru','メバル') if i=='driver-head' else ('Aji','アジ') if i in ('the-mame','komame') else ('Aji e Mebaru','アジ・メバル'))
        _copiar(f"fotos/34-thirty-four/{i}.webp", f"prototipo/img/q_{i}.webp")
        out.append(dict(chave='34-thirty-four/'+i, id='q_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/q_{i}.webp", marcaNome='34', busca='34 サーティフォー '+p['nomeJa']))
    return out
def dreemup():
    out=[]
    for p in json.load(open('data/produtos/dreemup.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        _copiar(f"fotos/dreemup/{i}.webp", f"prototipo/img/d_{i}.webp")
        out.append(dict(chave='dreemup/'+i, id='d_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/d_{i}.webp", marcaNome='Dreem-Up', busca='ドリームアップ '+p['nomeJa']))
    return out
def clearblue():
    out=[]
    for p in json.load(open('data/produtos/clearblue.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', r['tamanho'][0].replace(' in',' pol.')))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        pr=f"¥{r['precoMin']:,}" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/clearblue/{i}.webp", f"prototipo/img/c_{i}.webp")
        out.append(dict(chave='clearblue/'+i, id='c_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji', alvoJa='アジ', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/c_{i}.webp", marcaNome='Clear Blue', busca='クリアブルー '+p['nomeJa']))
    return out
def issei():
    out=[]
    for p in json.load(open('data/produtos/issei-umitaro.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin'] else 'preço não informado'
        alvo,alvoJa=(('Rockfish','根魚') if i in ('956','64977','66828','523','71009','66970','519','515') else ('Aji e Mebaru','アジ・メバル'))
        _copiar(f"fotos/issei-umitaro/{i}.webp", f"prototipo/img/i_{i}.webp")
        out.append(dict(chave='issei-umitaro/'+i, id='i_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo=alvo, alvoJa=alvoJa, preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/i_{i}.webp", marcaNome='Issei Umitaro', busca='海太郎 '+p['nomeJa']))
    return out
def yarie():
    out=[]
    for p in json.load(open('data/produtos/yarie.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', r['tamanho'][0].replace(' in',' pol.')))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        _copiar(f"fotos/yarie/{i}.webp", f"prototipo/img/y_{i}.webp")
        out.append(dict(chave='yarie/'+i, id='y_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/y_{i}.webp", marcaNome='Yarie', busca='ヤリエ '+p['nomeJa']))
    return out
def aquawave():
    out=[]
    for p in json.load(open('data/produtos/aqua-wave.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r.get('anzol'): spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/aqua-wave/{i}.webp", f"prototipo/img/a_{i}.webp")
        out.append(dict(chave='aqua-wave/'+i, id='a_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/a_{i}.webp", marcaNome='Aqua Wave', busca='アクアウェーブ '+p['nomeJa']))
    return out
def azzurro():
    out=[]
    for p in json.load(open('data/produtos/azzurro.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r.get('comprimentoCm'): spec.append(('Comprimento', 'cerca de '+r['comprimentoCm'].replace('.',',')+' cm'))
        if r['tamanho']: spec.append(('Tamanho', r['tamanho'][0].replace(' in',' pol.')))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        _copiar(f"fotos/azzurro/{i}.webp", f"prototipo/img/z_{i}.webp")
        out.append(dict(chave='azzurro/'+i, id='z_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/z_{i}.webp", marcaNome='Azzurro', busca='アズーロ 徹湾 '+p['nomeJa']))
    return out
def baitbreath():
    out=[]
    for p in json.load(open('data/produtos/bait-breath.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        _copiar(f"fotos/bait-breath/{i}.webp", f"prototipo/img/b_{i}.webp")
        out.append(dict(chave='bait-breath/'+i, id='b_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=f"¥{r['precoMin']:,} (preço de tabela)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/b_{i}.webp", marcaNome='Bait Breath', busca='ベイトブレス '+p['nomeJa']))
    return out
def magbite():
    out=[]
    for p in json.load(open('data/produtos/magbite.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['pecas']: spec.append(('Na embalagem', r['pecas'][0]+' unid.'))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/magbite/{i}.webp", f"prototipo/img/g_{i}.webp")
        out.append(dict(chave='magbite/'+i, id='g_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/g_{i}.webp", marcaNome='Magbite', busca='マグバイト '+p['nomeJa']))
    return out
def reins():
    out=[]
    for p in json.load(open('data/produtos/reins.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r.get('anzol'): spec.append(('Anzol', ', '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/reins/{i}.webp", f"prototipo/img/r_{i}.webp")
        out.append(dict(chave='reins/'+i, id='r_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji', alvoJa='アジ', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/r_{i}.webp", marcaNome='Reins', busca='レイン '+p['nomeJa']))
    return out
def progre():
    out=[]
    for p in json.load(open('data/produtos/progre.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        _copiar(f"fotos/progre/{i}.webp", f"prototipo/img/p_{i}.webp")
        out.append(dict(chave='progre/'+i, id='p_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/p_{i}.webp", marcaNome='Progre', busca='プログレ '+p['nomeJa']))
    return out
def blueblue():
    out=[]
    for p in json.load(open('data/produtos/blueblue.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        if r['pecas']: spec.append(('Na embalagem', ' / '.join(r['pecas'])+' unid.'))
        pr=f"¥{r['precoMin']:,} (preço de tabela, sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/blueblue/{i}.webp", f"prototipo/img/u_{i}.webp")
        out.append(dict(chave='blueblue/'+i, id='u_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/u_{i}.webp", marcaNome='BlueBlue', busca='ブルーブルー '+p['nomeJa']))
    return out
def monsoon():
    out=[]
    for p in json.load(open('data/produtos/monsoon.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        _copiar(f"fotos/monsoon/{i}.webp", f"prototipo/img/n_{i}.webp")
        out.append(dict(chave='monsoon/'+i, id='n_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/n_{i}.webp", marcaNome='Monsoon', busca='モンスーン BBイール'))
    return out
def gamakatsu():
    out=[]
    for p in json.load(open('data/produtos/gamakatsu.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(x.replace(' in',' pol.') for x in r['tamanho'])))
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/gamakatsu/{i}.webp", f"prototipo/img/k2_{i}.webp")
        out.append(dict(chave='gamakatsu/'+i, id='k2_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/k2_{i}.webp", marcaNome='Gamakatsu (Yoihime)', busca='がまかつ '+p['nomeJa']))
    return out
def owner():
    out=[]
    for p in json.load(open('data/produtos/owner.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        pr=f"¥{r['precoMin']:,} (preço de tabela, sem imposto)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/owner/{i}.webp", f"prototipo/img/o_{i}.webp")
        out.append(dict(chave='owner/'+i, id='o_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/o_{i}.webp", marcaNome='Owner', busca='オーナーばり '+p['nomeJa']))
    return out
def odz():
    out=[]
    for p in json.load(open('data/produtos/odz-dohitomi.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        _copiar(f"fotos/odz-dohitomi/{i}.webp", f"prototipo/img/z2_{i}.webp")
        out.append(dict(chave='odz-dohitomi/'+i, id='z2_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji', alvoJa='アジ', preco='preço “OPEN” (sem preço fixo)', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/z2_{i}.webp", marcaNome='odz (Dohitomi)', busca='土肥富 オッズ '+p['nomeJa']))
    return out
def arukazik():
    out=[]
    for p in json.load(open('data/produtos/arukazik.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['tamanho']: spec.append(('Tamanho', ' / '.join(r['tamanho'])))
        if r.get('pesoG'): spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r.get('anzol'): spec.append(('Anzol', ', '.join(r['anzol'])))
        _copiar(f"fotos/arukazik/{i}.webp", f"prototipo/img/ak_{i}.webp")
        out.append(dict(chave='arukazik/'+i, id='ak_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru' if p['tipo']=='worm' or 'Jack' in p['nome'] else 'Light rock', alvoJa='アジ・メバル', preco='preço não informado', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/ak_{i}.webp", marcaNome='Arukazik Japan', busca='アルカジック '+p['nomeJa'].replace('アルカジック ','')))
    return out
def junglegym():
    out=[]
    for p in json.load(open('data/produtos/jungle-gym.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        pr=f"¥{r['precoMin']:,} (preço de tabela)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/jungle-gym/{i}.webp", f"prototipo/img/jg_{i}.webp")
        out.append(dict(chave='jungle-gym/'+i, id='jg_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/jg_{i}.webp", marcaNome='Jungle Gym', busca='ジャングルジム '+p['nomeJa'].split(' ',1)[-1]))
    return out
def mizar():
    out=[]
    for p in json.load(open('data/produtos/mizar.json')):
        r=p['resumo']; i=p['id']; spec=[]
        if r['pesoG']: spec.append(('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"))
        if r['anzol']: spec.append(('Anzol', ' / '.join(r['anzol'])))
        pr=f"¥{r['precoMin']:,} (preço de tabela)" if r['precoMin'] else 'preço não informado'
        _copiar(f"fotos/mizar/{i}.webp", f"prototipo/img/mz_{i}.webp")
        out.append(dict(chave='mizar/'+i, id='mz_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji', alvoJa='アジ', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/mz_{i}.webp", marcaNome='Mizar', busca='ミザール '+p['nomeJa'].split(' ',1)[-1]))
    return out
def smith():
    out=[]
    for p in json.load(open('data/produtos/smith.json')):
        r=p['resumo']; i=p['id']
        spec=[('Comprimento', r['tamanho'][0]), ('Peso', r['pesoG'][0]+' g'), ('Tipo', r['pecas'][0])]
        if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
        _copiar(f"fotos/smith/{i}.webp", f"prototipo/img/sm_{i}.webp")
        out.append(dict(chave='smith/'+i, id='sm_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Mebaru e Aji', alvoJa='メバル・アジ', preco=f"¥{r['precoMin']:,} (sem imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/sm_{i}.webp", marcaNome='Smith', busca='スミス '+p['nomeJa'].replace('スミス ','')))
    return out
def daiwaplug():
    out=[]
    for p in json.load(open('data/produtos/daiwa-plug.json')):
        r=p['resumo']; i=p['id']
        spec=[('Comprimento', ' / '.join(r['tamanho'])+' mm'), ('Peso', ' / '.join(r['pesoG'])+' g')]
        if r['pecas']: spec.append(('Tipo', ' / '.join(r['pecas'])))
        if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
        pr=f"¥{r['precoMin']:,} (sem imposto)" if r['precoMin']==r['precoMax'] else f"¥{r['precoMin']:,} a ¥{r['precoMax']:,} (sem imposto)"
        _copiar(f"fotos/daiwa-plug/{i}.webp", f"prototipo/img/dp_{i}.webp")
        out.append(dict(chave='daiwa-plug/'+i, id='dp_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Mebaru e Aji', alvoJa='メバル・アジ', preco=pr, spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/dp_{i}.webp", marcaNome='Daiwa', busca='ダイワ '+p['nomeJa']))
    return out
def jackallplug():
    out=[]
    for p in json.load(open('data/produtos/jackall-plug.json')):
        r=p['resumo']; i=p['id']
        spec=[('Comprimento', r['tamanho'][0]+' mm'), ('Peso', r['pesoG'][0]+' g')]
        if r['pecas']: spec.append(('Tipo', r['pecas'][0]))
        if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
        _copiar(f"fotos/jackall-plug/{i}.webp", f"prototipo/img/jp_{i}.webp")
        out.append(dict(chave='jackall-plug/'+i, id='jp_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Mebaru', alvoJa='メバル', preco=f"¥{r['precoMin']:,} (com imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/jp_{i}.webp", marcaNome='Jackall', busca='ジャッカル '+p['nomeJa'].replace('ジャッカル ','')))
    return out
def bassday():
    out=[]
    for p in json.load(open('data/produtos/bassday.json')):
        r=p['resumo']; i=p['id']
        spec=[('Comprimento', r['tamanho'][0]+' mm'), ('Peso', r['pesoG'][0]+' g')]
        if r['pecas']: spec.append(('Tipo', r['pecas'][0]))
        if r['anzol'][0]: spec.append(('Anzol', r['anzol'][0]))
        _copiar(f"fotos/bassday/{i}.webp", f"prototipo/img/bd_{i}.webp")
        out.append(dict(chave='bassday/'+i, id='bd_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Aji' if 'vib' in i else 'Mebaru', alvoJa='アジ' if 'vib' in i else 'メバル', preco=f"¥{r['precoMin']:,} (com imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/bd_{i}.webp", marcaNome='Bassday', busca='バスデイ '+p['nomeJa'].replace('バスデイ ','')))
    return out
def metalgrandes():
    out=[]
    mk={'still':'Major Craft','nano-ajimetal':'Major Craft','nanorabba':'Major Craft','nanovib':'Jackall','nanodrop':'Jackall','range':'Bassday'}
    bj={'Major Craft':'メジャークラフト ','Jackall':'ジャッカル ','Bassday':'バスデイ '}
    for p in json.load(open('data/produtos/metal-grandes.json')):
        r=p['resumo']; i=p['id']
        marca=next(v for k,v in mk.items() if i.startswith(k))
        spec=[]
        if r['tamanho']: spec.append(('Comprimento', r['tamanho'][0]+' mm'))
        if r['pesoG']: spec.append(('Peso', r['pesoG'][0]+(' a '+r['pesoG'][1] if len(r['pesoG'])>1 else '')+' g'))
        spec.append(('Tipo', r['pecas'][0]))
        _copiar(f"fotos/metal-grandes/{i}.webp", f"prototipo/img/mg_{i}.webp")
        out.append(dict(chave='metal-grandes/'+i, id='mg_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=f"¥{r['precoMin']:,} (com imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/mg_{i}.webp", marcaNome=marca, busca=bj[marca]+p['nomeJa'].split(' ',1)[-1]))
    return out
def hayabusa():
    out=[]
    for p in json.load(open('data/produtos/hayabusa.json')):
        r=p['resumo']; i=p['id']
        spec=[('Pesos', f"{r['pesoG'][0]} a {r['pesoG'][-1]} g"),('Anzol', ' / '.join(r['anzol'])),('Na embalagem','4 unid.')]
        _copiar(f"fotos/hayabusa/{i}.webp", f"prototipo/img/hb_{i}.webp")
        out.append(dict(chave='hayabusa/'+i, id='hb_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji', alvoJa='アジ', preco='preço aberto (sem preço de tabela)', spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/hb_{i}.webp", marcaNome='Hayabusa', busca='ハヤブサ '+p['nomeJa'].replace('ハヤブサ ','')))
    return out
def duoplug():
    out=[]
    for p in json.load(open('data/produtos/duo-plug.json')):
        r=p['resumo']; i=p['id']
        spec=[('Comprimento', r['tamanho'][0]+' mm'), ('Peso', r['pesoG'][0]+' g'), ('Tipo', r['pecas'][0])]
        if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
        _copiar(f"fotos/duo-plug/{i}.webp", f"prototipo/img/dpl_{i}.webp")
        out.append(dict(chave='duo-plug/'+i, id='dpl_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=f"¥{r['precoMin']:,} (com imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/dpl_{i}.webp", marcaNome='DUO · TETRA WORKS', busca='デュオ '+p['nomeJa'].replace('DUO ','')))
    return out
def megabass():
    out=[]
    for p in json.load(open('data/produtos/megabass.json')):
        r=p['resumo']; i=p['id']
        w=r['pesoG']; spec=[('Comprimento', r['tamanho'][0]+' mm'), ('Peso', w[0]+(' a '+w[-1] if len(w)>1 else '')+' g'), ('Tipo', r['pecas'][0]), ('Anzol', r['anzol'][0])]
        _copiar(f"fotos/megabass/{i}.webp", f"prototipo/img/mb_{i}.webp")
        out.append(dict(chave='megabass/'+i, id='mb_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='plug', alvo='Mebaru', alvoJa='メバル', preco=f"¥{r['precoMin']:,} (sem imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/mb_{i}.webp", marcaNome='Megabass', busca=p['nomeJa']))
    return out
def rudies():
    out=[]
    for p in json.load(open('data/produtos/rudies.json')):
        r=p['resumo']; i=p['id']; w=r['pesoG']
        spec=[]
        if r['tamanho']: spec.append(('Comprimento', r['tamanho'][0]+' mm'))
        spec.append(('Peso' if len(w)<=2 else 'Pesos', w[0]+(' a '+w[-1] if len(w)>1 else '')+' g'))
        if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
        spec.append(('Tipo', r['pecas'][0]))
        _copiar(f"fotos/rudies/{i}.webp", f"prototipo/img/rd_{i}.webp")
        out.append(dict(chave='rudies/'+i, id='rd_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=f"¥{r['precoMin']:,} (sem imposto)", spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/rd_{i}.webp", marcaNome="Rudie's", busca='ルーディーズ '+p['busca']))
    return out
def plugs2():
    out=[]
    cfg=[('ima-plug','ima','ima','ima_','アイマ '),('palms-plug','palms','PALMS','pap_','パームス '),('zipbaits-plug','zipbaits','Zipbaits','zbp_','ジップベイツ '),('issei-plug','issei','Issei Umitaro','isp_','海太郎 '),('q34-plug','q34plug','34','q3p_',''),('magbite-plug','magbite-plug','Magbite','mgp_','')]
    for fa,dirm,mn,pf,bp in cfg:
        for p in json.load(open(f'data/produtos/{fa}.json')):
            r=p['resumo']; i=p['id']; w=r['pesoG']
            spec=[('Comprimento', ' / '.join(r['tamanho'])+' mm')] if r['tamanho'] else []
            spec.append(('Peso' if len(w)==1 else 'Pesos', ' / '.join(w)+' g'))
            if r['anzol']: spec.append(('Anzol', r['anzol'][0]))
            spec.append(('Tipo', r['pecas'][0]))
            _copiar(f"fotos/{dirm}/{i}.webp", f"prototipo/img/{pf}{i}.webp")
            pr=r['precoMin']
            out.append(dict(chave=dirm+'/'+i, id=pf+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=(f"¥{pr:,} (sem imposto)" if pr else None), spec=spec, pt=None,
                            ja=p['descricaoJa'], url=p['url'], foto=f"img/{pf}{i}.webp", marcaNome=mn, busca=p['busca']))
    return out
def metal2():
    out=[]
    for p in json.load(open('data/produtos/metal-light.json')):
        r=p['resumo']; i=p['id']; w=r['pesoG']; t=r['tamanho']
        spec=[]
        if t: spec.append(('Comprimento', t[0]+(' a '+t[-1] if len(t)>1 else '')+' mm'))
        spec.append(('Pesos' if len(w)>1 else 'Peso', w[0]+(' a '+w[-1] if len(w)>1 else '')+' g'))
        spec.append(('Tipo', r['pecas'][0]))
        _copiar(f"fotos/metal2/{i}.webp", f"prototipo/img/m2_{i}.webp")
        pr=r['precoMin']
        out.append(dict(chave='metal2/'+i, id='m2_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo='metal', alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=(p.get('precoTxt') or (f"¥{pr:,} (sem imposto)" if pr else None)), spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/m2_{i}.webp", marcaNome=p['marcaNome'], busca=p['busca']))
    return out
def plugs3():
    out=[]
    for p in json.load(open('data/produtos/plugs3.json')):
        r=p['resumo']; i=p['id']; w=r['pesoG']; t=r['tamanho']
        spec=[('Comprimento', ' / '.join(t)+' mm')] if t else []
        spec.append(('Pesos' if len(w)>1 else 'Peso', ' / '.join(w)+' g'))
        spec.append(('Tipo', r['pecas'][0]))
        _copiar(f"fotos/plugs3/{i}.webp", f"prototipo/img/p3_{i}.webp")
        out.append(dict(chave='plugs3/'+i, id='p3_'+i, nome=p['nome'], nomeJa=p['nomeJa'], tipo=p['tipo'], alvo='Aji e Mebaru', alvoJa='アジ・メバル', preco=p.get('precoTxt'), spec=spec, pt=None,
                        ja=p['descricaoJa'], url=p['url'], foto=f"img/p3_{i}.webp", marcaNome=p['marcaNome'], busca=p['busca']))
    return out

CANON = {'DAIWA · 月下美人 GEKKABIJIN': 'DAIWA', 'Daiwa': 'DAIWA', 'Jackall': 'JACKALL', 'Major Craft': 'MAJOR CRAFT'}


def duo_tetraworks():
    d = json.load(open('data/produtos/duo-tetraworks.json', encoding='utf8'))
    itens = []
    for o in d:
        b = o['nomeCompleto']
        ja = o['nomeJa']
        tipo = 'jighead' if 'フック' in o['categoria'][1] else 'worm'
        alvo = o['categoria'][2]
        spec = []
        if o['comprimento']: spec.append(('Comprimento', o['comprimento'].replace('㎜','mm').replace('ｍｍ','mm')))
        if o['pecas']: spec.append(('Na embalagem', o['pecas'].replace('本入り',' unid.').replace('本',' unid.')))
        if o['peso']: spec.append(('Peso', o['peso']))
        if o['tamanho']: spec.append(('Tamanhos', o['tamanho']))
        if o['anzol']: spec.append(('Anzol', o['anzol'].replace('推奨フック/','recomendado ')))
        if o['coresN']: spec.append(('Cores', f"{o['coresN']} no catálogo"))
        itens.append(dict(id=o['id'], nome=o['nome'], nomeJa=ja, tipo=tipo, alvo=ALVO.get(alvo, alvo), alvoJa=alvo,
            preco=o['preco'], spec=spec, pt=PT.get(o['id']), ja=o['descricaoJa'].replace('\n',' '), url=o['url'],
            foto=f"img/{o['id']}.jpg", fotoOrigem=A+ORIGEM[o['id']], marca='duo-tetraworks', chave='duo-tetraworks/'+str(o['id']), marcaNome='DUO · TETRA WORKS', busca='デュオ テトラワークス '+ja.replace('テトラワークス ','')))
    return itens


def carregar():
    """Lista completa de itens, com a tradução PT aplicada e os nomes de marca unificados."""
    itens = duo_tetraworks()
    itens += daiwa() + jackall() + ecogear() + majorcraft() + xesta() + keitech() + tict() + trintaquatro() + dreemup() + clearblue() + issei() + yarie() + aquawave() + azzurro() + baitbreath() + magbite() + reins() + progre() + blueblue() + monsoon() + gamakatsu() + owner() + odz() + arukazik() + junglegym() + mizar() + smith() + daiwaplug() + jackallplug() + bassday() + metalgrandes() + hayabusa() + duoplug() + megabass() + rudies() + plugs2() + metal2() + plugs3()
    TR = json.load(open('data/traducoes.json', encoding='utf8'))
    for it in itens:
        k = it.get('chave')
        if k and k in TR:
            it['pt'] = TR[k]
        it['marcaNome'] = CANON.get(it['marcaNome'], it['marcaNome'])
    return itens

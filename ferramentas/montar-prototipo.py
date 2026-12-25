# Monta prototipo/index.html (prévia do layout) a partir de /tmp/duo_extraido.json e do resumo em PT abaixo.
import json, re
d = json.load(open('/tmp/duo_extraido.json'))
# Resumos em PT: tradução livre e fiel do texto do fabricante (só dos que foram lidos). Os demais mostram o original em japonês.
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
        preco=o['preco'], spec=spec, pt=PT.get(o['id']), ja=o['descricaoJa'].replace('\n',' ')[:260], url=o['url'],
        foto=f"img/{o['id']}.jpg", fotoOrigem=A+ORIGEM[o['id']], marca='duo-tetraworks'))
json.dump(itens, open('data/produtos/duo-tetraworks.json','w'), ensure_ascii=False, indent=1)
dados = json.dumps(itens, ensure_ascii=False)
html = open('ferramentas/modelo-prototipo.html', encoding='utf8').read().replace('/*DADOS*/[]', dados)
open('prototipo/index.html','w', encoding='utf8').write(html)
print(len(itens), 'produtos')

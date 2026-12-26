# Monta prototipo/index.html (prévia do layout) a partir de ferramentas/itens.py (dados em data/produtos/*.json).
# O dado único do site é gerado por ferramentas/consolidar.py; esta prévia fica só para conferência visual.
import json, sys
sys.path.insert(0, 'ferramentas')
import itens as _itens
from lib_dados import ja_curto
_itens.COPIAR = True
itens = _itens.carregar()
for it in itens:
    it['ja'] = (it['ja'] or '').replace('\n', ' ')[:260]
dados = json.dumps(itens, ensure_ascii=False)
html = open('ferramentas/modelo-prototipo.html', encoding='utf8').read().replace('/*DADOS*/[]', dados)
open('prototipo/index.html', 'w', encoding='utf8').write(html)
print(len(itens), 'produtos')

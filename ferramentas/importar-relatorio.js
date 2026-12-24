// Lê docs/relatorio-inicial-painel-light-game.md e grava uma ficha por marca e tipo em data/marcas/<tipo>/<id>.json.
// Os endereços ficam com verificado:false até rodar ferramentas/verificar-links.js. Nada é inventado: o que o relatório não traz fica vazio.
// Uso: node ferramentas/importar-relatorio.js
import fs from 'node:fs';
import path from 'node:path';

const raiz = path.resolve(import.meta.dirname, '..');
const md = fs.readFileSync(path.join(raiz, 'docs/relatorio-inicial-painel-light-game.md'), 'utf8').split('\n');

const slug = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/&/g, ' e ').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const tipoDe = l => (/^## 3\./.test(l) ? 'worms' : /^## 4\./.test(l) ? 'jigheads' : null);

const marcas = [];
let tipo = null, m = null;
for (const linha of md) {
  const t = tipoDe(linha);
  if (t) { tipo = t; continue; }
  if (/^## /.test(linha)) { tipo = null; continue; }
  if (!tipo) continue;
  const cab = linha.match(/^(\d+)\.\s+\*\*(.+?)\*\*\s*$/);
  if (cab) {
    const bruto = cab[2];
    const jp = bruto.match(/\(`([^`]+)`(?:\s*[—-]\s*([^)]*))?\)/) || bruto.match(/\(([^)]*)\)/);
    const nome = bruto.replace(/\s*\(.*$/, '').trim();
    m = { id: slug(nome), tipo, ordem: Number(cab[1]), nome, nomeJa: jp ? jp[1].trim() : null, linhaProduto: jp && jp[2] ? jp[2].trim() : null, material: null, foco: null, links: [], modelos: null, observacoes: [], fonte: 'docs/relatorio-inicial-painel-light-game.md' };
    marcas.push(m);
    continue;
  }
  if (!m) continue;
  const campo = linha.match(/^\s*-\s+\*\*(.+?):\*\*\s*(.*)$/);
  if (!campo) continue;
  const [, nomeCampo, valor] = campo;
  if (/^Material \/ Foco$/.test(nomeCampo)) {
    const [mat, foco] = valor.split(/\s\|\s/);
    m.material = (mat || '').trim() || null; m.foco = (foco || '').trim() || null;
  } else if (/^Materiais$/.test(nomeCampo)) {
    m.material = valor.trim() || null;
  } else if (/^Links verificados$/.test(nomeCampo)) {
    for (const parte of valor.split(/\s\|\s/)) {
      const u = parte.match(/^(?:(.+?):\s+)?(https?:\/\/\S+)$/);
      if (u) m.links.push({ rotulo: (u[1] || 'Link').trim(), url: u[2], verificado: false });
      else if (parte.trim()) m.observacoes.push(parte.trim());
    }
  } else if (/^Modelos e descri/.test(nomeCampo)) {
    m.modelos = valor.replace(/\*\(URLs? individuais?[^)]*\)\*\.?/gi, '').replace(/\s+/g, ' ').trim();
    if (/URLs? individuais?/i.test(valor)) m.observacoes.push('URL individual por produto não verificada na auditoria do relatório.');
  }
}

for (const x of marcas) {
  const dir = path.join(raiz, 'data/marcas', x.tipo);
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(path.join(dir, `${x.id}.json`), JSON.stringify(x, null, 2) + '\n');
}
const cont = t => marcas.filter(x => x.tipo === t).length;
console.log(`worms: ${cont('worms')} marcas, jigheads: ${cont('jigheads')} marcas, links: ${marcas.reduce((a, x) => a + x.links.length, 0)}`);
console.log('sem link:', marcas.filter(x => !x.links.length).map(x => `${x.tipo}/${x.id}`).join(', ') || '-');
console.log('sem modelos:', marcas.filter(x => !x.modelos).map(x => `${x.tipo}/${x.id}`).join(', ') || '-');

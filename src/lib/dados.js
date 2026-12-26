// Dado único do site: data/consolidado/*.json (gerado por ferramentas/consolidar.py).
import iscasJson from '../../data/consolidado/iscas.json';
import marcasJson from '../../data/consolidado/marcas.json';
import { valorL, rotuloTipo, prefixo } from './i18n.js';

export const iscas = iscasJson;
export const marcas = marcasJson;

export const porChave = Object.fromEntries(iscas.map(i => [i.chave, i]));
export const marcaPorSlug = Object.fromEntries(marcas.map(m => [m.slug, m]));
export const iscasDaMarca = slug => iscas.filter(i => i.marcaSlug === slug);
export const iscasDoTipo = t => iscas.filter(i => i.tipo === t);

// Nome da marca em japonês: primeira palavra mais comum dos termos de busca (ex.: ダイワ, ジャッカル).
export const marcaJa = Object.fromEntries(marcas.map(m => {
  const cont = {};
  for (const i of iscasDaMarca(m.slug)) { const w = i.busca.split(' ')[0]; cont[w] = (cont[w] || 0) + 1; }
  let w = Object.entries(cont).sort((a, b) => b[1] - a[1])[0][0];
  if (w === '34') w = '34 サーティフォー';
  return [m.slug, w];
}));

export const urlIsca = (lang, i) => prefixo(lang) + i.rota;
export const miniIsca = i => `/mini/${i.chave}.webp`;

export function buscasJapao(termo) {
  const j = encodeURIComponent(termo);
  return [
    ['Rakuten', `https://search.rakuten.co.jp/search/mall/${j}/`],
    ['Amazon JP', `https://www.amazon.co.jp/s?k=${j}`],
    ['Yahoo! Shopping', `https://shopping.yahoo.co.jp/search?p=${j}`],
    ['YouTube', `https://www.youtube.com/results?search_query=${j}`],
  ];
}

// Índice leve (grade, busca, favoritos): só o que o card e a busca precisam.
export function indiceLeve(lang) {
  return iscas.map(i => {
    const o = { c: i.chave, m: i.marca, s: i.marcaSlug, n: i.nomeCurto, nj: i.nomeJa, t: i.tipo, r: valorL(lang, i.resumoCard), f: i.foto, mi: miniIsca(i), b: i.busca };
    if (i.fundoCor) o.fd = i.fundoCor;
    return o;
  });
}
export { rotuloTipo };

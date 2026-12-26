import { iscas, marcas } from '../lib/dados.js';
import { TIPOS } from '../lib/i18n.js';
const B = 'https://ajing.jigpedia.com';
// cada página existe em PT, EN e JA; o sitemap lista as três com hreflang
const alt = c => `<xhtml:link rel="alternate" hreflang="pt-BR" href="${B}${c}"/><xhtml:link rel="alternate" hreflang="en" href="${B}/en${c}"/><xhtml:link rel="alternate" hreflang="ja" href="${B}/ja${c}"/><xhtml:link rel="alternate" hreflang="x-default" href="${B}${c}"/>`;
const par = c => ['', '/en', '/ja'].map(p => `<url><loc>${B}${p}${c}</loc>${alt(c)}</url>`).join('\n');
export const GET = () => {
  const c = ['/', '/marcas/', ...TIPOS.map(t => `/tipo/${t.slug}/`), ...marcas.map(m => `/marcas/${m.slug}/`), ...iscas.map(i => i.rota)];
  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n${c.map(par).join('\n')}\n</urlset>\n`;
  return new Response(xml, { headers: { 'content-type': 'application/xml; charset=utf-8' } });
};

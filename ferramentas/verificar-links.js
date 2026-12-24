// Testa cada link de data/marcas/**/*.json (curl, segue redirecionamentos) e grava o resultado no próprio link:
// verificado (true só com HTTP 200 e sem cara de página de erro), status, titulo, verificadoEm e motivo.
// Páginas de erro que respondem 200 são detectadas pelo título/h1. Nunca contorna 403/429/503: marca "bloqueado".
// Uso: node ferramentas/verificar-links.js [--so-pendentes]
import fs from 'node:fs';
import path from 'node:path';
import { execFile } from 'node:child_process';
import { promisify } from 'node:util';

const ex = promisify(execFile);
const raiz = path.resolve(import.meta.dirname, '..');
const soPendentes = process.argv.includes('--so-pendentes');
const hoje = new Date().toISOString().slice(0, 10);
const ERRO = /404|not found|見つかりません|お探しのページ|存在しません|ページが存在|エラー|error|ご指定のページ|no longer|invalid|forbidden/i;

async function testar(url) {
  try {
    const { stdout } = await ex('curl', ['-s', '-m', '30', '-L', '-o', '-', '-w', '\n@@%{http_code} %{url_effective}', url], { maxBuffer: 20e6, encoding: 'utf8' });
    const i = stdout.lastIndexOf('\n@@');
    const corpo = stdout.slice(0, i), [codigo, final] = stdout.slice(i + 3).trim().split(' ');
    const titulo = (corpo.match(/<title[^>]*>([^<]*)/i)?.[1] || '').replace(/\s+/g, ' ').trim().slice(0, 90);
    const h1 = (corpo.match(/<h1[^>]*>([\s\S]*?)<\/h1>/i)?.[1] || '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim().slice(0, 60);
    const status = Number(codigo);
    if (!status) return { status: 0, verificado: false, motivo: 'sem resposta (host bloqueado nesta sessão ou fora do ar)' };
    if ([403, 429, 503].includes(status)) return { status, verificado: false, titulo, motivo: 'bloqueado pelo site (403/429/503); não contornado' };
    if (status !== 200) return { status, verificado: false, titulo, motivo: `HTTP ${status}` };
    if (ERRO.test(`${titulo} ${h1}`)) return { status, verificado: false, titulo, h1, motivo: 'HTTP 200, mas o título/h1 parece página de erro' };
    return { status, verificado: true, titulo, h1, redirecionou: final && final.replace(/\/$/, '') !== url.replace(/\/$/, '') ? final : undefined };
  } catch (e) { return { status: 0, verificado: false, motivo: `sem resposta (curl saiu com ${e.code}): host não liberado nesta sessão ou fora do ar` }; }
}

const arquivos = [];
for (const t of ['worms', 'jigheads']) for (const f of fs.readdirSync(path.join(raiz, 'data/marcas', t))) arquivos.push(path.join(raiz, 'data/marcas', t, f));
const fila = [];
for (const f of arquivos) { const d = JSON.parse(fs.readFileSync(f, 'utf8')); d.links.forEach((l, i) => { if (!soPendentes || !l.verificado) fila.push({ f, d, i }); }); }
const dados = new Map(arquivos.map(f => [f, null]));
let feitos = 0;
async function trabalhador() {
  while (fila.length) {
    const it = fila.shift(); const l = it.d.links[it.i];
    const r = await testar(l.url);
    Object.assign(l, { verificado: r.verificado, status: r.status, titulo: r.titulo || undefined, h1: r.h1 || undefined, motivo: r.motivo || undefined, redirecionou: r.redirecionou, verificadoEm: hoje });
    for (const k of Object.keys(l)) if (l[k] === undefined) delete l[k];
    dados.set(it.f, it.d); feitos++;
  }
}
await Promise.all(Array.from({ length: 8 }, trabalhador));
for (const [f, d] of dados) if (d) fs.writeFileSync(f, JSON.stringify(d, null, 2) + '\n');

// resumo
const todos = arquivos.map(f => JSON.parse(fs.readFileSync(f, 'utf8')));
const links = todos.flatMap(d => d.links.map(l => ({ marca: `${d.tipo}/${d.id}`, ...l })));
const ok = links.filter(l => l.verificado), ruins = links.filter(l => !l.verificado);
console.log(`testados agora: ${feitos}; ok: ${ok.length}; com problema: ${ruins.length}`);
const porHost = {};
for (const l of ruins) { const h = new URL(l.url).host; (porHost[h] ||= []).push(l); }
for (const [h, ls] of Object.entries(porHost).sort((a, b) => b[1].length - a[1].length)) console.log(`${h}: ${ls.length} (${[...new Set(ls.map(l => l.motivo))].join(' | ')})`);

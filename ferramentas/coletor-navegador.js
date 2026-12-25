// Para sites que recusam leitura automática (Shimano, Decoy). Rode NO SEU COMPUTADOR, com navegador de verdade:
//   npm i playwright && npx playwright install chromium   (uma vez)
//   node ferramentas/coletor-navegador.js ferramentas/urls-bloqueadas.txt
// Abre cada endereço como um visitante normal (uma página por vez, com pausa), salva o HTML e a lista de imagens
// em entrada/<site>/. Não interpreta nada e não tenta passar por captcha: se a página não abrir, registra e segue.
import fs from 'node:fs'; import path from 'node:path'; import { chromium } from 'playwright';
const urls = fs.readFileSync(process.argv[2], 'utf8').split('\n').map(s => s.trim()).filter(s => s && !s.startsWith('#'));
const nav = await chromium.launch({ headless: false });
const pag = await nav.newPage();
const log = [];
for (const u of urls) {
  const { hostname, pathname } = new URL(u);
  const dir = path.join('entrada', hostname); fs.mkdirSync(dir, { recursive: true });
  const nome = (pathname.replace(/[^\w]+/g, '_').replace(/^_|_$/g, '') || 'index') + '.html';
  try {
    const r = await pag.goto(u, { waitUntil: 'networkidle', timeout: 45000 });
    const html = await pag.content();
    fs.writeFileSync(path.join(dir, nome), html);
    const imgs = await pag.$$eval('img', is => [...new Set(is.map(i => i.currentSrc || i.src).filter(Boolean))]);
    fs.writeFileSync(path.join(dir, nome.replace('.html', '.imagens.json')), JSON.stringify(imgs, null, 1));
    log.push({ u, status: r?.status(), titulo: await pag.title(), arquivo: nome });
  } catch (e) { log.push({ u, erro: String(e.message).slice(0, 100) }); }
  await pag.waitForTimeout(4000 + Math.random() * 3000);
}
fs.writeFileSync('entrada/_log.json', JSON.stringify(log, null, 1));
console.table(log); await nav.close();

// Gera miniaturas (largura máx. 420 px, WebP) das fotos de fotos/<marca>/<id>.webp em public/mini/.
// Os cards usam a miniatura; a ficha usa a foto grande do R2. Rode: npm run minis
import sharp from 'sharp';
import { readFileSync, mkdirSync, existsSync, statSync } from 'node:fs';
import { dirname } from 'node:path';

const iscas = JSON.parse(readFileSync('data/consolidado/iscas.json', 'utf8'));
let feitas = 0, faltam = [], antes = 0, depois = 0;
for (const i of iscas) {
  const ent = `fotos/${i.chave}.webp`, sai = `public/mini/${i.chave}.webp`;
  if (!existsSync(ent)) { if (!existsSync(sai)) faltam.push(i.chave); continue; }
  if (existsSync(sai) && statSync(sai).mtimeMs >= statSync(ent).mtimeMs) continue;
  mkdirSync(dirname(sai), { recursive: true });
  await sharp(ent).resize({ width: 420, height: 420, fit: 'inside', withoutEnlargement: true }).webp({ quality: 78 }).toFile(sai);
  antes += statSync(ent).size; depois += statSync(sai).size; feitas++;
}
console.log(`miniaturas geradas: ${feitas} (${(antes / 1e6).toFixed(1)} MB -> ${(depois / 1e6).toFixed(1)} MB); sem foto local e sem miniatura: ${faltam.length}`);
if (faltam.length) { console.log(faltam.join('\n')); process.exit(1); }

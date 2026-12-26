import { defineConfig } from 'astro/config';

// Site estático. PT na raiz e JA em /ja/ (EN entra na Fase 2).
export default defineConfig({
  site: 'https://ajing.jigpedia.com',
  trailingSlash: 'always',
  build: { format: 'directory' },
});

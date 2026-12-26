import { indiceLeve } from '../lib/dados.js';
export const GET = () => new Response(JSON.stringify(indiceLeve('pt')), { headers: { 'content-type': 'application/json; charset=utf-8' } });

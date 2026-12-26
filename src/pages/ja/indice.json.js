import { indiceLeve } from '../../lib/dados.js';
export const GET = () => new Response(JSON.stringify(indiceLeve('ja')), { headers: { 'content-type': 'application/json; charset=utf-8' } });

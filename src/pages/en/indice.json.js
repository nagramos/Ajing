import { indiceLeve } from '../../lib/dados.js';
export const GET = () => new Response(JSON.stringify(indiceLeve('en')), { headers: { 'content-type': 'application/json; charset=utf-8' } });

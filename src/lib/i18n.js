// Textos da interface (PT na raiz, JA em /ja/) e conversão dos valores de ficha para japonês.
// Regra: só se traduz o que a ficha já diz. Em japonês, a descrição é o texto original do fabricante.

export const LANGS = ['pt', 'ja'];
export const rota = (lang, caminho) => (lang === 'ja' ? '/ja' : '') + caminho;

export const TIPOS = [
  { slug: 'worms', t: 'worm', pt: 'Worms', ja: 'ワーム', ptUm: 'Worm', jaUm: 'ワーム' },
  { slug: 'jigheads', t: 'jighead', pt: 'Jigheads', ja: 'ジグヘッド', ptUm: 'Jighead', jaUm: 'ジグヘッド' },
  { slug: 'plugs', t: 'plug', pt: 'Plugs', ja: 'プラグ', ptUm: 'Plug', jaUm: 'プラグ' },
  { slug: 'metal', t: 'metal', pt: 'Metal e vibração', ja: 'メタル・バイブレーション', ptUm: 'Metal e vibração', jaUm: 'メタル・バイブレーション' },
];
export const tipoPor = t => TIPOS.find(x => x.t === t);
export const rotuloTipo = (lang, t, um = false) => { const x = tipoPor(t); return lang === 'ja' ? (um ? x.jaUm : x.ja) : (um ? x.ptUm : x.pt); };

const PT = {
  nomeSite: 'Light Game', porJigpedia: 'por Jigpedia', iscas: 'Iscas', marcas: 'Marcas', favoritos: 'Favoritos', inicio: 'Início',
  htmlLang: 'pt-BR', idiomaOutro: '日本語', idiomaOutroLabel: 'Ver em japonês',
  menu: 'Principal', pular: 'Ir para os resultados', jigpedia: 'Jigpedia',
  homeTitulo: 'Iscas de light game do Japão', homeDesc: 'Escolha o tipo e a marca. Veja a ficha, o fabricante e as lojas do Japão.',
  homeSeo: 'Catálogo de iscas japonesas para light game (aji e mebaru): worms, jigheads, plugs e metais de marcas do Japão, com ficha, resumo em português e busca pronta em japonês.',
  buscar: 'Buscar isca ou marca', tipo: 'Tipo', marca: 'Marca', todos: 'Todos', todas: 'Todas', todasMarcas: 'Todas as marcas', principais: 'Principais (10 iscas ou mais)', todasAz: 'Todas as marcas (A–Z)',
  maisMarcas: n => `Mais ${n} ${n === 1 ? 'marca' : 'marcas'}`, verMenos: 'Ver menos', limpar: 'Limpar filtros', resultados: 'Resultados',
  isca: 'isca', iscasPl: 'iscas', de: 'de', carregarMais: (n, f) => `Carregar mais ${n} (faltam ${f})`,
  vazioT: 'Nenhuma isca com esses filtros', vazioD: 'Tire um filtro ou busque pelo nome em japonês.', apagarBusca: 'Apagar a busca', tirarMarca: m => `Tirar a marca ${m}`, tirarTipo: t => `Tirar o tipo ${t}`, verTodas: 'Ver todas',
  tirarFiltro: f => `Tirar filtro ${f}`,
  fotoOficial: 'foto oficial do fabricante', paraQueServe: 'Para que serve', precoTabela: 'Preço de tabela', naoInformado: 'não informado', precoAberto: 'preço aberto (o fabricante não publica)',
  resumoNota: 'Resumo do texto do fabricante, tradução livre (a revisar).', textoOriginal: 'Texto original em japonês', verFabricante: 'Ver no site do fabricante',
  procurarJapao: 'Procurar no Japão (busca em japonês)', termo: 'Termo de busca', copiar: 'Copiar', copiado: 'Copiado', copiarErro: 'Selecione e copie',
  salvarFav: 'Salvar nos favoritos', salvoFav: 'Salvo nos favoritos', favCoracao: 'Salvar nos favoritos', favTirar: 'Tirar dos favoritos',
  semJs: 'Os favoritos precisam do JavaScript ligado.',
  breadHome: 'Início', verIscasMarca: m => `Iscas ${m}`, iscasDa: m => `Iscas da ${m}`, nIscas: n => `${n} ${n === 1 ? 'isca' : 'iscas'}`,
  marcasTitulo: 'Marcas de light game do Japão', marcasDesc: 'Escolha a marca para ver todas as iscas dela.',
  tipoTitulo: t => `${t} para light game`, tipoDesc: t => `Todos os ${t.toLowerCase()} do catálogo, de marcas japonesas, para aji e mebaru.`,
  marcaDesc: (m, n) => `${n} iscas da ${m} para light game (aji e mebaru), com ficha, resumo em português e busca pronta em japonês.`,
  buscaMarca: 'Procurar a marca no Japão', verMarcas: 'Ver todas as marcas', verTipo: 'Ver por tipo',
  favTitulo: 'Meus favoritos', favDesc: 'Iscas que você salvou neste aparelho.', favSub: 'Salvos neste navegador. Não precisa de conta e nada é enviado a servidor.',
  favVazioT: 'Nada salvo ainda', favVazio: 'Toque no coração de uma isca para guardá-la aqui. Boa para montar a lista de compras do Japão.',
  favCopiarLink: 'Copiar link da minha lista', favLinkCopiado: 'Link copiado', favBanner: n => `Esta é uma lista compartilhada com você (${n} itens).`,
  favSalvarTudo: 'Salvar tudo nos meus favoritos', favSalvou: 'Salvo nos seus favoritos.', favVer: 'Ver meus favoritos', favErro: 'Não foi possível carregar a lista. Tente de novo.',
  favFiltroTodos: 'Todos', copiarTermo: 'Copiar termo', verIscas: 'Ver as iscas',
  notFoundT: 'Página não encontrada', notFoundD: 'Esse endereço não existe. Volte ao catálogo.',
  rodape1: 'Imagens e marcas © de cada fabricante.', rodape2: 'Sem links de afiliado. Preço: só o de tabela do fabricante.',
  alt: (m, n) => `${m} ${n}`,
};

const JA = {
  nomeSite: 'ライトゲーム', porJigpedia: 'by Jigpedia', iscas: 'ルアー', marcas: 'ブランド', favoritos: 'お気に入り', inicio: 'ホーム',
  htmlLang: 'ja', idiomaOutro: 'Português', idiomaOutroLabel: 'ポルトガル語で見る',
  menu: 'メインメニュー', pular: '結果へ移動', jigpedia: 'Jigpedia',
  homeTitulo: '日本のライトゲームルアー', homeDesc: 'タイプとブランドを選んで、スペックとメーカーサイトを確認できます。',
  homeSeo: 'アジング・メバリング向けの日本メーカー製ライトゲームルアー（ワーム、ジグヘッド、プラグ、メタル）のカタログ。スペックとメーカーサイトへのリンク付き。',
  buscar: 'ルアー名・ブランドで検索', tipo: 'タイプ', marca: 'ブランド', todos: 'すべて', todas: 'すべて', todasMarcas: 'すべてのブランド', principais: '主なブランド（10点以上）', todasAz: 'すべてのブランド（A–Z）',
  maisMarcas: n => `ほか${n}ブランド`, verMenos: '閉じる', limpar: '絞り込みを解除', resultados: '検索結果',
  isca: '点', iscasPl: '点', de: '/', carregarMais: (n, f) => `さらに${n}点を表示（残り${f}点）`,
  vazioT: '条件に合うルアーがありません', vazioD: '条件を外すか、名前で検索してください。', apagarBusca: '検索を消す', tirarMarca: m => `ブランド「${m}」を外す`, tirarTipo: t => `タイプ「${t}」を外す`, verTodas: 'すべて表示',
  tirarFiltro: f => `絞り込み「${f}」を外す`,
  fotoOficial: 'メーカー公式写真', paraQueServe: '対象魚', precoTabela: '希望価格', naoInformado: '未掲載', precoAberto: 'オープン価格',
  resumoNota: '', textoOriginal: 'メーカー公式の説明', verFabricante: 'メーカーサイトで見る',
  procurarJapao: '日本で探す', termo: '検索ワード', copiar: 'コピー', copiado: 'コピーしました', copiarErro: '選択してコピーしてください',
  salvarFav: 'お気に入りに追加', salvoFav: 'お気に入りに保存済み', favCoracao: 'お気に入りに追加', favTirar: 'お気に入りから外す',
  semJs: 'お気に入り機能にはJavaScriptが必要です。',
  breadHome: 'ホーム', verIscasMarca: m => `${m}のルアー`, iscasDa: m => `${m}のルアー`, nIscas: n => `${n}点`,
  marcasTitulo: '日本のライトゲームブランド', marcasDesc: 'ブランドを選ぶと、そのルアー一覧が見られます。',
  tipoTitulo: t => `ライトゲーム用${t}`, tipoDesc: t => `アジ・メバル向けの日本ブランドの${t}一覧。`,
  marcaDesc: (m, n) => `${m}のライトゲームルアー${n}点（アジ・メバル向け）。スペックとメーカーサイトへのリンク付き。`,
  buscaMarca: '日本でブランドを探す', verMarcas: 'ブランド一覧を見る', verTipo: 'タイプ別に見る',
  favTitulo: 'お気に入り', favDesc: 'この端末に保存したルアー。', favSub: 'ブラウザに保存されます。アカウント登録不要で、サーバーへの送信もありません。',
  favVazioT: 'まだ保存されていません', favVazio: 'ルアーのハートをタップすると、ここに保存されます。日本での買い物リストに便利です。',
  favCopiarLink: 'リストのリンクをコピー', favLinkCopiado: 'リンクをコピーしました', favBanner: n => `共有されたお気に入りリスト（${n}件）です。`,
  favSalvarTudo: 'すべてお気に入りに保存', favSalvou: 'お気に入りに保存しました。', favVer: 'お気に入りを見る', favErro: 'リストを読み込めませんでした。もう一度お試しください。',
  favFiltroTodos: 'すべて', copiarTermo: 'ワードをコピー', verIscas: 'ルアーを見る',
  notFoundT: 'ページが見つかりません', notFoundD: 'このアドレスは存在しません。カタログに戻ってください。',
  rodape1: '画像・ブランドの著作権は各メーカーに帰属します。', rodape2: 'アフィリエイトリンクなし。価格はメーカー希望価格のみ。',
  alt: (m, n) => `${m} ${n}`,
};

export const textos = lang => (lang === 'ja' ? JA : PT);

// ---------------------------------------------------------------- ficha em japonês
const CHAVES_JA = {
  Comprimento: '全長', Tamanho: 'サイズ', Tamanhos: 'サイズ', Peso: '重さ', Pesos: '重さ', Anzol: 'フック', 'Na embalagem': '入数', Cores: 'カラー数',
  'Variações': 'バリエーション', Material: '素材', Tipo: 'タイプ', 'Peso de cada worm': 'ワーム1本の重さ',
};
const VALORES_JA = [
  [/Slow sinking \(afunda devagar\)/g, 'スローシンキング'], [/Heavy sinking \(afunda rápido\)/g, 'ヘビーシンキング'], [/Sinking \(afunda\)/g, 'シンキング'],
  [/Suspending \(fica parado na água\)/g, 'サスペンド'], [/Flutuante/g, 'フローティング'], [/Elastômero/g, 'エラストマー'], [/PVC \(塩ビ\)/g, '塩ビ(PVC)'],
  [/Corpo de material de worm \(troca de worm\)/g, 'ワーム素材ボディ（ワーム交換式）'], [/Corpo de material de worm/g, 'ワーム素材ボディ'],
  [/2 corpos com anzol \+ 1 corpo reserva/g, 'フック付ボディ2・スペアボディ1'],
  [/Treble de haste grossa com tratamento Sakusasu \(サクサス\)/g, 'サクサス加工太軸トレブル'], [/Treble com tratamento Sakusasu \(サクサス\)/g, 'サクサス加工トレブル'],
  [/Treble Sakusasu \(サクサス\)/g, 'サクサストレブル'], [/Anzol Sakusasu \(サクサス\)/g, 'サクサスフック'], [/Sakusasu \(サクサス\)/g, 'サクサス'],
  [/Anzol Gekisasu \(ゲキサス\)/g, 'ゲキサスフック'], [/Anzol Shirasu Minnow/g, 'シラスミノーフック'], [/Anzol Mebaru/g, 'メバルフック'],
  [/Anzol dourado \(金針\)/g, '金針'], [/Revestimento de flúor/g, 'フッ素コート'], [/Frente\/traseiro/g, 'フロント/リア'], [/Frente:/g, 'フロント:'], [/traseiro:/g, 'リア:'],
  [/Original \(open gape\)/g, 'オリジナル (open gape)'], [/\(triplo\)/g, 'トリプルフック'], [/\(treble\)/g, 'トレブル'], [/\(dourado\)/g, '(金)'],
  [/\(cores e tamanhos\)/g, '（カラー・サイズ）'], [/(\d+) no catálogo/g, '$1色（カタログ）'],
  [/cerca de (\d+(?:[.,]\d+)?) cm/g, '約$1cm'], [/ou menos \(cerca de (\d+) mm\)/g, '以下（約$1mm）'],
  [/ unid\./g, '本'], [/ pol\./g, 'インチ'], [/(\d)pol\./g, '$1インチ'], [/ a /g, '～'], [/Treble/g, 'トレブル'],
  [/\(sem imposto\)/g, '（税別）'], [/\(com imposto\)/g, '（税込）'], [/\(preço do fabricante\)/g, '（メーカー価格）'], [/\(c\/ imposto\)/g, '（税込）'],
];
export const chaveJa = k => CHAVES_JA[k] || k;
export const valorJa = v => VALORES_JA.reduce((s, [re, to]) => s.replace(re, to), String(v ?? ''));

// Textos da interface (PT na raiz, JA em /ja/, EN em /en/) e conversão dos valores de ficha para japonês.
// Regra: só se traduz o que a ficha já diz. Em japonês, a descrição é o texto original do fabricante.

export const LANGS = ['pt', 'ja', 'en'];
export const prefixo = lang => (lang === 'ja' ? '/ja' : lang === 'en' ? '/en' : '');
export const rota = (lang, caminho) => prefixo(lang) + caminho;

export const TIPOS = [
  { slug: 'worms', en: 'Worms', enUm: 'Worm', t: 'worm', pt: 'Worms', ja: 'ワーム', ptUm: 'Worm', jaUm: 'ワーム' },
  { slug: 'jigheads', en: 'Jigheads', enUm: 'Jighead', t: 'jighead', pt: 'Jigheads', ja: 'ジグヘッド', ptUm: 'Jighead', jaUm: 'ジグヘッド' },
  { slug: 'plugs', en: 'Plugs', enUm: 'Plug', t: 'plug', pt: 'Plugs', ja: 'プラグ', ptUm: 'Plug', jaUm: 'プラグ' },
  { slug: 'metal', en: 'Metal & vibration', enUm: 'Metal & vibration', t: 'metal', pt: 'Metal e vibração', ja: 'メタル・バイブレーション', ptUm: 'Metal e vibração', jaUm: 'メタル・バイブレーション' },
];
export const tipoPor = t => TIPOS.find(x => x.t === t);
export const nomeTipo = (lang, x) => (lang === 'ja' ? x.ja : lang === 'en' ? x.en : x.pt);
export const rotuloTipo = (lang, t, um = false) => { const x = tipoPor(t); return lang === 'ja' ? (um ? x.jaUm : x.ja) : lang === 'en' ? (um ? x.enUm : x.en) : (um ? x.ptUm : x.pt); };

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

const EN = {
  nomeSite: 'Light Game', porJigpedia: 'by Jigpedia', iscas: 'Lures', marcas: 'Brands', favoritos: 'Favorites', inicio: 'Home',
  htmlLang: 'en', idiomaOutro: 'English', idiomaOutroLabel: 'View in English',
  menu: 'Main', pular: 'Skip to results', jigpedia: 'Jigpedia',
  homeTitulo: 'Japanese light game lures', homeDesc: 'Pick a type and a brand. See the spec page, the maker and where to search in Japan.',
  homeSeo: 'Catalog of Japanese light game lures for aji and mebaru: worms, jigheads, plugs and metal jigs from Japanese brands, with specs, the maker link and a ready-made Japanese search term.',
  buscar: 'Search lure or brand', tipo: 'Type', marca: 'Brand', todos: 'All', todas: 'All', todasMarcas: 'All brands', principais: 'Main brands', todasAz: 'All brands (A–Z)',
  maisMarcas: n => `${n} more ${n === 1 ? 'brand' : 'brands'}`, verMenos: 'Show less', limpar: 'Clear filters', resultados: 'Results',
  isca: 'lure', iscasPl: 'lures', de: 'of', carregarMais: (n, f) => `Load ${n} more (${f} left)`,
  vazioT: 'No lure matches these filters', vazioD: 'Remove a filter or search by the Japanese name.', apagarBusca: 'Clear search', tirarMarca: m => `Remove brand ${m}`, tirarTipo: t => `Remove type ${t}`, verTodas: 'See all',
  tirarFiltro: f => `Remove filter ${f}`,
  fotoOficial: 'official maker photo', paraQueServe: 'Target fish', precoTabela: 'List price', naoInformado: 'not listed', precoAberto: 'open price (the maker does not publish one)',
  resumoNota: '', semTrad: 'No English translation of the maker text yet. The original Japanese is below.', textoOriginal: 'Original maker text (Japanese)', verFabricante: 'See it on the maker site',
  procurarJapao: 'Search in Japan (ready-made Japanese term)', termo: 'Search term', copiar: 'Copy', copiado: 'Copied', copiarErro: 'Select and copy',
  salvarFav: 'Save to favorites', salvoFav: 'Saved to favorites', favCoracao: 'Save to favorites', favTirar: 'Remove from favorites',
  semJs: 'Favorites need JavaScript enabled.',
  breadHome: 'Home', verIscasMarca: m => `${m} lures`, iscasDa: m => `${m} lures`, nIscas: n => `${n} ${n === 1 ? 'lure' : 'lures'}`,
  marcasTitulo: 'Japanese light game brands', marcasDesc: 'Pick a brand to see all of its lures.',
  tipoTitulo: t => `${t} for light game`, tipoDesc: t => `All ${t.toLowerCase()} in the catalog, from Japanese brands, for aji and mebaru.`,
  marcaDesc: (m, n) => `${n} ${m} lures for light game (aji and mebaru), with specs, the maker link and a ready-made Japanese search term.`,
  buscaMarca: 'Search the brand in Japan', verMarcas: 'See all brands', verTipo: 'Browse by type',
  favTitulo: 'My favorites', favDesc: 'Lures you saved on this device.', favSub: 'Saved in this browser. No account needed and nothing is sent to a server.',
  favVazioT: 'Nothing saved yet', favVazio: 'Tap the heart on a lure to keep it here. Handy for a Japan shopping list.',
  favCopiarLink: 'Copy link to my list', favLinkCopiado: 'Link copied', favBanner: n => `This is a list shared with you (${n} items).`,
  favSalvarTudo: 'Save all to my favorites', favSalvou: 'Saved to your favorites.', favVer: 'See my favorites', favErro: 'Could not load the list. Try again.',
  favFiltroTodos: 'All', copiarTermo: 'Copy term', verIscas: 'See the lures',
  notFoundT: 'Page not found', notFoundD: 'This address does not exist. Go back to the catalog.',
  rodape1: 'Images and brands © their respective makers.', rodape2: 'No affiliate links. Price: the maker list price only.',
  alt: (m, n) => `${m} ${n}`,
};
export const textos = lang => (lang === 'ja' ? JA : lang === 'en' ? EN : PT);

// ---------------------------------------------------------------- ficha em japonês
const CHAVES_JA = {
  Comprimento: '全長', Tamanho: 'サイズ', Tamanhos: 'サイズ', Peso: '重さ', Pesos: '重さ', Anzol: 'フック', 'Na embalagem': '入数', Cores: 'カラー数',
  'Variações': 'バリエーション', Material: '素材', Tipo: 'タイプ', 'Peso de cada worm': 'ワーム1本の重さ',
};
const VALORES_JA = [
  [/preço “OPEN” \(sem preço fixo\)/g, 'オープン価格'], [/\(preço de tabela, sem imposto\)/g, '（希望価格・税別）'], [/\(preço de tabela\)/g, '（希望価格）'], [/por tamanho/g, 'サイズ別'], [/por peso/g, '重さ別'],
  [/metal jig de tungstênio/g, 'タングステンメタルジグ'], [/metal jig de chumbo/g, '鉛メタルジグ'], [/jig de nado \(rear balance\)/g, 'スイミングジグ（リアバランス）'], [/blade jig de arremesso/g, 'キャスティング・ブレードジグ'],
  [/inseto de superfície\/subsuperfície/g, '表層・サブサーフェスのインセクト'], [/popper de superfície/g, 'サーフェスポッパー'], [/colher grossa/g, '厚みのあるスプーン'], [/slow jig \(liga de estanho\)/g, 'スロージグ（錫合金）'],
  [/semiafundante/g, 'セミシンキング'], [/flutuante/g, 'フローティング'], [/afundante/g, 'シンキング'], [/articulado/g, 'ジョインテッド'], [/sem lábio/g, 'リップレス'], [/peso fixo/g, '固定重心'], [/descontinuado/g, '廃盤'],
  [/anzol para cima/g, 'フック上向き'], [/lâmina/g, 'ブレード'], [/ cauda/g, ' テール'], [/ fino\b/g, ' スリム'], [/\(2 ações\)/g, '（2アクション）'],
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
  [/ com /g, ' + '], [/ sem /g, ' 無し '], [/ e /g, ' / '], [/^Anzol\b/, 'フック'], [/\bPesos?\b/g, '重さ'],
];
export const chaveJa = k => CHAVES_JA[k] || k;
export const valorJa = v => VALORES_JA.reduce((s, [re, to]) => s.replace(re, to), String(v ?? ''));

// ---------------------------------------------------------------- ficha em inglês
const CHAVES_EN = {
  Comprimento: 'Length', Tamanho: 'Size', Tamanhos: 'Sizes', Peso: 'Weight', Pesos: 'Weights', Anzol: 'Hook', 'Na embalagem': 'Per pack', Cores: 'Colors',
  'Variações': 'Variations', Material: 'Material', Tipo: 'Type', 'Peso de cada worm': 'Weight of each worm',
};
const VALORES_EN = [
  [/Slow sinking \(afunda devagar\)/g, 'Slow sinking'], [/Heavy sinking \(afunda rápido\)/g, 'Heavy sinking'], [/Sinking \(afunda\)/g, 'Sinking'],
  [/Suspending \(fica parado na água\)/g, 'Suspending'], [/Flutuante/g, 'Floating'], [/Elastômero/g, 'Elastomer'], [/PVC \(塩ビ\)/g, 'PVC'],
  [/Corpo de material de worm \(troca de worm\)/g, 'Worm-material body (swappable)'], [/Corpo de material de worm/g, 'Worm-material body'],
  [/2 corpos com anzol \+ 1 corpo reserva/g, '2 bodies with hook + 1 spare body'],
  [/Treble de haste grossa com tratamento Sakusasu \(サクサス\)/g, 'Heavy-wire treble with Sakusasu (サクサス) treatment'], [/Treble com tratamento Sakusasu \(サクサス\)/g, 'Treble with Sakusasu (サクサス) treatment'],
  [/Treble Sakusasu \(サクサス\)/g, 'Sakusasu (サクサス) treble'], [/Anzol Sakusasu \(サクサス\)/g, 'Sakusasu (サクサス) hook'],
  [/Anzol Gekisasu \(ゲキサス\)/g, 'Gekisasu (ゲキサス) hook'], [/Anzol Shirasu Minnow/g, 'Shirasu Minnow hook'], [/Anzol Mebaru/g, 'Mebaru hook'],
  [/Anzol dourado \(金針\)/g, 'Gold hook (金針)'], [/Revestimento de flúor/g, 'Fluorine coating'], [/Frente\/traseiro/g, 'Front/rear'], [/Frente:/g, 'Front:'], [/traseiro:/g, 'rear:'],
  [/\(triplo\)/g, '(treble)'], [/\(dourado\)/g, '(gold)'], [/\(cores e tamanhos\)/g, '(colors and sizes)'], [/(\d+) no catálogo/g, '$1 in catalog'],
  [/cerca de (\d+(?:[.,]\d+)?) cm/g, 'about $1 cm'], [/ou menos \(cerca de (\d+) mm\)/g, 'or less (about $1 mm)'],
  [/ unid\./g, ' pcs'], [/ pol\./g, ' in'], [/ a /g, ' to '],
  [/(treble) \(treble\)/gi, '$1'],
  [/preço “OPEN” \(sem preço fixo\)/g, '“OPEN” price (no fixed price)'], [/\(preço de tabela\)/g, '(list price)'], [/preço de tabela, /g, 'list price, '],
  [/sem imposto/g, 'excl. tax'], [/com imposto/g, 'incl. tax'], [/\(preço do fabricante\)/g, '(maker price)'], [/c\/ imposto/g, 'incl. tax'],
  [/por tamanho/g, 'by size'], [/por peso/g, 'by weight'],
  [/metal jig de tungstênio/g, 'tungsten metal jig'], [/metal jig de chumbo/g, 'lead metal jig'], [/jig de nado \(rear balance\)/g, 'swimming jig (rear balance)'], [/blade jig de arremesso/g, 'casting blade jig'],
  [/inseto de superfície\/subsuperfície/g, 'surface/subsurface insect'], [/popper de superfície/g, 'surface popper'], [/colher grossa/g, 'thick spoon'], [/slow jig \(liga de estanho\)/g, 'slow jig (tin alloy)'],
  [/semiafundante/g, 'semi-sinking'], [/flutuante/g, 'floating'], [/afundante/g, 'sinking'], [/articulado/g, 'jointed'], [/sem lábio/g, 'lipless'], [/peso fixo/g, 'fixed weight'], [/descontinuado/g, 'discontinued'],
  [/lâmina/g, 'blade'], [/anzol para cima/g, 'hook facing up'], [/ cauda/g, ' tail'], [/ fino\b/g, ' slim'], [/\(2 ações\)/g, '(2 actions)'],
  [/ com /g, ' with '], [/ sem /g, ' without '], [/ e /g, ' and '],
  [/^Anzol\b/, 'Hook'], [/\bPesos\b/g, 'Weights'], [/\bPeso\b/g, 'Weight'],
];
const ALVOS_EN = {
  'Aji e Mebaru': 'Aji and mebaru', Aji: 'Aji', Mebaru: 'Mebaru', 'Light game de água salgada': 'Saltwater light game', Rockfish: 'Rockfish',
  'Modelo de bass, tamanhos pequenos em light game': 'Bass model, small sizes for light game', 'Aji, Mebaru e Kasago': 'Aji, mebaru and kasago', 'Light rock': 'Light rock',
  'Peixes de fundo rochoso (根魚)': 'Rock-dwelling fish (根魚)', 'Kurodai (garoupa-preta japonesa)': 'Kurodai (black sea bream)', 'Aji (bachikon)': 'Aji (bachikon)',
  'Mebaru, Kamasu e Aji': 'Mebaru, kamasu and aji', 'Chinu e Rockfish': 'Chinu and rockfish', 'Aji e Rockfish (segundo o site)': 'Aji and rockfish (per the maker site)',
};
export const chaveEn = k => CHAVES_EN[k] || k;
export const valorEn = v => VALORES_EN.reduce((s, [re, to]) => s.replace(re, to), String(v ?? ''));
export const alvoEn = a => ALVOS_EN[a] || a;
// Atalhos por idioma: PT devolve o dado como está.
export const chaveL = (lang, k) => (lang === 'ja' ? chaveJa(k) : lang === 'en' ? chaveEn(k) : k);
export const valorL = (lang, v) => (lang === 'ja' ? valorJa(v) : lang === 'en' ? valorEn(v) : v);

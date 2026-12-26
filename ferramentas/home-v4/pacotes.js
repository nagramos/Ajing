/* Só na prévia publicada: troca o marcador pela foto, vinda do pacote da marca, quando o card aparece. */
(()=>{
  const pacotes={};
  const pacote=m=>pacotes[m]||(pacotes[m]=fetch('pacotes/'+m+'.json').then(r=>r.json()));
  const carregar=async img=>{
    const k=img.getAttribute('src').split('#k=')[1];if(!k)return;
    const [m,n]=k.split('/');const p=await pacote(m);
    img.src='data:image/webp;base64,'+p[n];
  };
  const visto=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){visto.unobserve(e.target);carregar(e.target)}}),{rootMargin:'400px'});
  const olhar=()=>document.querySelectorAll('img[src*="#k="]').forEach(i=>{i.loading='eager';visto.observe(i)});
  new MutationObserver(olhar).observe(document.body,{childList:true,subtree:true});
  olhar();
  window.carregarTodas=()=>Promise.all([...document.querySelectorAll('img[src*="#k="]')].map(carregar));
})();

(function(){
  var el=document.getElementById('prazo'); if(!el) return;
  var fim=Date.parse(el.getAttribute('data-fim')), v=document.getElementById('pz-v');
  function d2(n){return (n<10?'0':'')+n}
  function tic(){
    var ms=fim-Date.now();
    if(ms<=0){el.classList.add('fim');el.querySelector('.pz-r').textContent='PERÍODO DE ACESSO';v.textContent='encerrado';return}
    var s=Math.floor(ms/1000),d=Math.floor(s/86400);s-=d*86400;var h=Math.floor(s/3600);s-=h*3600;var m=Math.floor(s/60);s-=m*60;
    v.innerHTML='<b>'+d+'</b><i>'+(d===1?'dia':'dias')+'</i><b>'+d2(h)+'</b><i>h</i><b>'+d2(m)+'</b><i>min</i><b>'+d2(s)+'</b><i>s</i>';
    if(d<3) el.classList.add('urg');
    setTimeout(tic,1000-(Date.now()%1000));
  }
  tic();
})();

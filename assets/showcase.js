/* 메인 출시작·신작 쇼케이스: /press/showcase.json 을 읽어 트레일러와 가로형 배너를 보여준다. */
(function(){
  var root=document.getElementById('showcase');if(!root)return;
  var stage=root.querySelector('.sc-stage'),list=root.querySelector('.sc-list'),strip=root.querySelector('.sc-strip'),info=root.querySelector('.sc-info');
  var games=[],cur=0;
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function poster(g){return g.banners[0]||g.portfolio}
  function showTrailer(g){
    var vid=g.youtube.ko;
    stage.className='sc-stage'+(g.vertical?' is-vertical':'');
    if(!vid){showImage(g,poster(g));return}
    var bg=g.vertical?'<img class="sc-bg" src="'+poster(g)+'" alt="">':'';
    stage.innerHTML=bg+'<button type="button" class="sc-play" aria-label="'+esc(g.name)+' 트레일러 재생"><img src="'+(g.vertical?'https://i.ytimg.com/vi/'+vid+'/hqdefault.jpg':poster(g))+'" alt=""><span class="sc-play-btn" aria-hidden="true"></span><span class="sc-play-label">TRAILER ▶</span></button>';
    stage.querySelector('.sc-play').addEventListener('click',function(){
      this.outerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+vid+'?autoplay=1&rel=0&playsinline=1" title="'+esc(g.name)+' 트레일러" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe>';
    });
  }
  function showImage(g,src){stage.className='sc-stage';stage.innerHTML='<img class="sc-still" src="'+src+'" alt="'+esc(g.name)+' 홍보 이미지">'}
  function select(i){
    cur=i;var g=games[i];
    list.querySelectorAll('button').forEach(function(b,j){b.setAttribute('aria-selected',j===i)});
    showTrailer(g);
    var items=(g.youtube.ko?['__trailer']:[]).concat(g.banners.length?g.banners:[g.portfolio]);
    strip.innerHTML=items.map(function(src,k){
      return src==='__trailer'?'<button type="button" class="sc-thumb is-trailer" data-k="t" aria-label="트레일러"><img src="'+poster(g)+'" alt=""><span>▶ TRAILER</span></button>'
        :'<button type="button" class="sc-thumb" data-src="'+src+'" aria-label="홍보 이미지 '+(k+1)+'"><img src="'+src+'" alt="" loading="lazy"></button>';
    }).join('');
    info.innerHTML='<p class="sc-genre">'+esc(g.genre)+'</p><h3>'+esc(g.name)+(g.en?' <small>'+esc(g.en)+'</small>':'')+'</h3><p>'+esc(g.desc)+'</p>'+(g.stage==='live'?'<a class="sc-kit" href="/install/'+g.slug+'/">Google Play에서 받기 ↗</a> ':'')+'<a class="sc-kit sc-kit-ghost" href="/press/#'+g.slug+'">자료 받기 ↗</a>';
  }
  strip.addEventListener('click',function(ev){var t=ev.target.closest('.sc-thumb');if(!t)return;var g=games[cur];if(t.dataset.k==='t')showTrailer(g);else showImage(g,t.dataset.src)});
  fetch('/press/showcase.json').then(function(r){return r.json()}).then(function(d){
    games=d;
    var last='';
    list.innerHTML=d.map(function(g,i){
      var ic=g.icon?'<img src="'+g.icon+'" alt="" loading="lazy">':'<i style="background-image:url('+g.portfolio+')"></i>';
      var head=g.stage!==last?'<p class="sc-group">'+(g.stage==='live'?'GOOGLE PLAY 출시 중':'출시 예정 신작')+'</p>':'';last=g.stage;
      return head+'<button type="button" role="tab" aria-selected="false">'+ic+'<span><b>'+esc(g.name.split(/[:(]/)[0])+'</b><em>'+esc(g.genre)+'</em></span>'+(g.youtube.ko?'<small>▶</small>':'')+'</button>';
    }).join('');
    list.querySelectorAll('button').forEach(function(b,i){b.addEventListener('click',function(){select(i)})});
    select(0);
  }).catch(function(){root.hidden=true});
})();

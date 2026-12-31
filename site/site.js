/* Header turns solid on scroll, back arrow, swipe rows + full-screen phone menu (one copy for every page). */
(function(){
  var h=document.querySelector('header.site');
  if(h){var f=function(){h.classList.toggle('solid',window.scrollY>40)};f();window.addEventListener('scroll',f,{passive:true});}
  var k=document.querySelector('.back-btn');
  if(k)k.addEventListener('click',function(e){
    if(e.metaKey||e.ctrlKey||e.shiftKey)return;
    var r=document.referrer;
    if(r&&r.indexOf(location.origin+'/')===0&&r!==location.href&&history.length>1){e.preventDefault();history.back();}
  });
  var rows=document.querySelectorAll('.swipe');
  var fit=function(){rows.forEach(function(w){if(w.scrollWidth>w.clientWidth+4)w.tabIndex=0;else w.removeAttribute('tabindex');});};
  fit();window.addEventListener('resize',fit);
  var bar=document.querySelector('header .nav');
  if(!bar||typeof HTMLDialogElement==='undefined')return;
  var links=[['Home','/'],['Sessions','/sessions/'],['About Darlene','/about/'],['FAQ','/faq/'],['Visiting T or C','/visiting/'],['Book','/book/']];
  var x='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">';
  var b=document.createElement('button');
  b.type='button';b.className='menu-btn';b.setAttribute('aria-label','Open menu');b.setAttribute('aria-haspopup','dialog');
  b.innerHTML=x+'<path d="M4 8h16M4 16h16"/></svg>';
  bar.appendChild(b);
  var d=document.createElement('dialog');
  d.className='menu';d.setAttribute('aria-label','Menu');
  d.innerHTML='<div class="menu-top"><span class="brand">Golden Sunset Reiki</span><button type="button" class="menu-btn" aria-label="Close menu">'+x+'<path d="M6 6l12 12M18 6L6 18"/></svg></button></div><nav aria-label="Site">'+links.map(function(l){return '<a href="'+l[1]+'">'+l[0]+'</a>';}).join('')+'</nav><div class="menu-cta"><a class="btn btn-gold" href="tel:+15757403470">Call to book (575) 740-3470</a><a class="btn btn-ghost" href="https://www.instagram.com/healing_reiki_/" rel="noopener">Instagram @healing_reiki_</a></div>';
  document.body.appendChild(d);
  b.addEventListener('click',function(){d.showModal();});
  d.querySelector('.menu-btn').addEventListener('click',function(){d.close();});
  d.addEventListener('click',function(e){if(e.target.closest('a'))d.close();});
  window.matchMedia('(min-width:901px)').addEventListener('change',function(m){if(m.matches&&d.open)d.close();});
})();

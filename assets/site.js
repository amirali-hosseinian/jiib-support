(function(){
  var d=document,r=d.documentElement;r.classList.remove('nojs');
  var top=d.querySelector('.top');
  function s(){top&&top.classList.toggle('scrolled',scrollY>8)}addEventListener('scroll',s,{passive:true});s();
  // language preference
  try{
    d.querySelectorAll('.lang a').forEach(function(a){a.addEventListener('click',function(){localStorage.setItem('jiib-lang',a.getAttribute('hreflang'))})});
    var p=location.pathname.replace(/\/+$/,'')||'/';
    if(p==='/'&&!localStorage.getItem('jiib-lang')&&/^fa/i.test(navigator.language||'')){location.replace('/fa/')}
  }catch(e){}
  var els=d.querySelectorAll('.rv');
  if(!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in')});return}
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
  els.forEach(function(e){io.observe(e)});
})();

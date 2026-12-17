(function(){
  var root=document.querySelector('.gwrap'); if(!root) return;
  var steps=[].slice.call(root.querySelectorAll('.gstep')), total=+root.dataset.total, last=total+1;
  var fa=root.dataset.fa==='1', rtl=document.documentElement.dir==='rtl';
  var lbl=root.querySelector('.gl'), bar=root.querySelector('.gbar'), fill=bar.querySelector('i');
  var back=root.querySelector('.gback,.back'), next=root.querySelector('.next'), ctl=root.querySelector('.gctl');
  var toast=root.querySelector('.gtoast'), cur=0, tt;
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function num(n){return fa?String(n).replace(/\d/g,function(d){return '۰۱۲۳۴۵۶۷۸۹'[d]}):String(n)}
  function fromHash(){var m=/^#step-(\d+)$/.exec(location.hash);var n=m?+m[1]:1;return Math.min(Math.max(n,1),last)}
  function show(n,dir,fromUser){
    var prev=cur; cur=n;
    root.classList.add('gjs');
    steps.forEach(function(s,i){
      var on=i+1===n; s.hidden=!on;
      s.classList.remove('in-next','in-prev');
      if(on&&dir&&!reduce) s.classList.add(dir>0?'in-next':'in-prev');
    });
    lbl.textContent=n<=total?root.dataset.step.replace('{n}',num(n)).replace('{total}',num(total)):root.dataset.all;
    fill.style.width=(n/last*100)+'%';
    bar.setAttribute('aria-valuenow',n);
    root.classList.toggle('isdone',n===last);
    back.hidden=n===1; ctl.hidden=n===last;
    next.firstElementChild.textContent=n===total?root.dataset.finish:root.dataset.next;
    if(fromUser){
      history.replaceState(null,'','#step-'+n);
      var top=root.getBoundingClientRect().top+window.scrollY-84;
      if(Math.abs(window.scrollY-top)>40) window.scrollTo({top:top,behavior:reduce?'auto':'smooth'});
      steps[n-1].focus({preventScroll:true});
    }
  }
  function go(d){var n=cur+d; if(n<1||n>last) return; show(n,d,true)}
  next.addEventListener('click',function(){go(1)});
  back.addEventListener('click',function(){go(-1)});
  document.addEventListener('keydown',function(e){
    if(e.altKey||e.ctrlKey||e.metaKey||/INPUT|TEXTAREA|SELECT/.test(e.target.tagName)) return;
    var k=e.key; if(k!=='ArrowLeft'&&k!=='ArrowRight') return;
    var d=(k==='ArrowRight')?1:-1; if(rtl) d=-d; go(d);
  });
  var sx=0,sy=0,st=0;
  root.addEventListener('touchstart',function(e){var t=e.changedTouches[0];sx=t.clientX;sy=t.clientY;st=Date.now()},{passive:true});
  root.addEventListener('touchend',function(e){
    var t=e.changedTouches[0],dx=t.clientX-sx,dy=t.clientY-sy;
    if(Math.abs(dx)<56||Math.abs(dx)<Math.abs(dy)*1.6||Date.now()-st>700) return;
    var d=dx<0?1:-1; if(rtl) d=-d; go(d);
  },{passive:true});
  function say(){
    toast.textContent=root.dataset.copied; toast.classList.add('on'); clearTimeout(tt);
    tt=setTimeout(function(){toast.classList.remove('on')},1400);
  }
  function copy(text){
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(say,fallback)}else fallback();
    function fallback(){var a=document.createElement('textarea');a.value=text;a.setAttribute('readonly','');a.style.cssText='position:fixed;opacity:0';document.body.appendChild(a);a.select();try{document.execCommand('copy');say()}catch(x){}a.remove()}
  }
  root.addEventListener('click',function(e){var b=e.target.closest('.cp');if(b)copy(b.dataset.copy)});
  window.addEventListener('hashchange',function(){var n=fromHash();if(n!==cur)show(n,n>cur?1:-1,false)});
  show(fromHash(),0,false);
})();

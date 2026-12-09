/* DICANIMAL · O Universo Pet — interações do site */
(function(){
  'use strict';
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Número oficial de WhatsApp — A CONFIRMAR com a Paula */
  window.DICANIMAL={whatsapp:'5500000000000'};
  window.waLink=function(m){return 'https://wa.me/'+DICANIMAL.whatsapp+'?text='+encodeURIComponent(m||'Olá! Vim pelo site da Dicanimal.')};
  $$('[data-wa]').forEach(function(a){a.href=waLink(a.getAttribute('data-wa'));a.target='_blank';a.rel='noopener'});

  /* Header: sombra + barra de progresso de leitura */
  var hd=$('.hd');
  function onScroll(){
    if(!hd)return;
    var y=window.scrollY,h=document.documentElement.scrollHeight-innerHeight;
    hd.classList.toggle('scrolled',y>8);
    hd.style.setProperty('--prog',(h>0?Math.min(100,y/h*100):0)+'%');
  }
  addEventListener('scroll',onScroll,{passive:true});onScroll();

  /* Menu mobile (camada fora do header) */
  var burger=$('.burger');
  function setMenu(open){
    document.body.classList.toggle('menu-open',open);
    if(burger){burger.setAttribute('aria-expanded',open);burger.setAttribute('aria-label',open?'Fechar menu':'Abrir menu')}
  }
  if(burger){burger.addEventListener('click',function(){setMenu(!document.body.classList.contains('menu-open'))})}
  $$('.mnav a').forEach(function(a){a.addEventListener('click',function(){setMenu(false)})});
  addEventListener('keydown',function(e){if(e.key==='Escape')setMenu(false)});
  addEventListener('resize',function(){if(innerWidth>960)setMenu(false)});

  /* Títulos palavra a palavra */
  $$('[data-split]').forEach(function(el){
    var i=0;
    (function walk(node){
      $$('*',node).length; // noop
      Array.prototype.slice.call(node.childNodes).forEach(function(n){
        if(n.nodeType===3){
          var frag=document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function(part){
            if(!part)return;
            if(/^\s+$/.test(part)){frag.appendChild(document.createTextNode(part));return}
            var w=document.createElement('span');w.className='w';
            var s=document.createElement('span');s.textContent=part;s.style.setProperty('--i',i++);
            w.appendChild(s);frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag,n);
        }else if(n.nodeType===1&&!n.classList.contains('type')){walk(n)}
        else if(n.nodeType===1){var w=document.createElement('span');w.className='w';var s=document.createElement('span');s.style.setProperty('--i',i++);n.parentNode.insertBefore(w,n);s.appendChild(n);w.appendChild(s)}
      });
    })(el);
    el.classList.add('split');
  });

  /* Revelar ao rolar */
  var targets=$$('.rv,.split');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    targets.forEach(function(t){io.observe(t)});
  }else{targets.forEach(function(t){t.classList.add('in')})}

  /* Escrita em movimento */
  $$('[data-type]').forEach(function(el){
    var words=el.getAttribute('data-type').split('|'),wi=0,ci=words[0].length,del=true;
    if(reduce){el.textContent=words[0];return}
    el.textContent=words[0];
    function tick(){
      var w=words[wi];
      if(del){ci--;el.textContent=w.slice(0,ci);if(ci<=0){del=false;wi=(wi+1)%words.length}setTimeout(tick,45)}
      else{var t=words[wi];ci++;el.textContent=t.slice(0,ci);if(ci>=t.length){del=true;setTimeout(tick,2100)}else setTimeout(tick,85)}
    }
    setTimeout(tick,2600);
  });

  /* Luz que acompanha o cursor nos cartões + leve 3D */
  if(matchMedia('(hover:hover)').matches&&!reduce){
    $$('.card,.plan,.partner').forEach(function(c){
      c.addEventListener('pointermove',function(e){
        var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
        c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');
        if(c.hasAttribute('data-tilt'))c.style.transform='perspective(900px) rotateX('+((.5-y)*6)+'deg) rotateY('+((x-.5)*8)+'deg) translateY(-6px)';
      });
      c.addEventListener('pointerleave',function(){c.style.transform=''});
    });
  }

  /* Trilha de patas */
  $$('.trail').forEach(function(t){
    var n=+(t.getAttribute('data-n')||7),x0=+(t.getAttribute('data-x')||6),y0=+(t.getAttribute('data-y')||70),dx=+(t.getAttribute('data-dx')||11),dy=+(t.getAttribute('data-dy')||-5);
    var html='';
    for(var i=0;i<n;i++){
      html+='<svg viewBox="0 0 48 48" style="left:'+(x0+i*dx)+'%;top:'+(y0+i*dy+(i%2?5:-5))+'%;--r:'+(78+(i%2?14:-14))+'deg;animation-delay:'+(i*.4)+'s"><use href="#paw"/></svg>';
    }
    t.innerHTML=html;
  });

  /* Busca -> Guia */
  $$('[data-search]').forEach(function(f){
    f.addEventListener('submit',function(e){
      var q=(f.querySelector('[name=q]')||{}).value||'',o=(f.querySelector('[name=onde]')||{}).value||'';
      if(f.hasAttribute('data-local')){e.preventDefault();filterGuide(q);return}
      e.preventDefault();
      var p=new URLSearchParams();if(q)p.set('q',q);if(o)p.set('onde',o);
      location.href='guia.html'+(p.toString()?'?'+p:'');
    });
  });

  /* Guia: abas de categoria + busca local nos exemplos */
  var grid=$('[data-guide]');
  function filterGuide(q,cat){
    if(window.DICA_FILTER)return window.DICA_FILTER(q,cat);
    if(!grid)return;
    q=(q||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
    var n=0;
    $$('[data-cat]',grid).forEach(function(c){
      var txt=c.textContent.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
      var ok=(!cat||cat==='todas'||c.getAttribute('data-cat')===cat)&&(!q||txt.indexOf(q)>-1);
      c.style.display=ok?'':'none';if(ok)n++;
    });
    var out=$('[data-count]');if(out)out.textContent=n;
    var em=$('[data-empty]');if(em)em.style.display=n?'none':'';
  }
  window.filterGuide=filterGuide;
  $$('[data-tabs] [data-f]').forEach(function(b){
    b.addEventListener('click',function(){
      $$('[data-f]',b.parentNode).forEach(function(x){x.setAttribute('aria-selected',x===b)});
      filterGuide(($('[data-local] [name=q]')||{}).value,b.getAttribute('data-f'));
    });
  });
  if(grid){
    var qs=new URLSearchParams(location.search),q0=qs.get('q');
    if(q0){var inp=$('[data-local] [name=q]');if(inp)inp.value=q0;filterGuide(q0)}
    var o0=qs.get('onde');if(o0){var io2=$('[data-local] [name=onde]');if(io2)io2.value=o0}
  }

  /* Mapa: lista <-> pinos; alternância no celular */
  var items=$$('.mi-item'),pins=$$('.pin[data-k]');
  items.forEach(function(it){
    it.addEventListener('keydown',function(e){if(e.key==='Enter')it.click()});
    it.addEventListener('click',function(){
      var k=it.getAttribute('data-k');
      items.forEach(function(x){x.classList.toggle('on',x===it)});
      pins.forEach(function(p){p.classList.toggle('on',p.getAttribute('data-k')===k)});
    });
  });
  $$('[data-view-btn]').forEach(function(b){
    b.addEventListener('click',function(){
      var w=$('.map-wrap');if(w)w.setAttribute('data-view',b.getAttribute('data-view-btn'));
      $$('[data-view-btn]').forEach(function(x){x.setAttribute('aria-selected',x===b)});
    });
  });

  /* Formulários que continuam no WhatsApp */
  $$('form[data-wa-form]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var lines=[f.getAttribute('data-wa-form')];
      $$('[name]',f).forEach(function(el){if(el.type==='checkbox')return;if(el.value)lines.push((el.getAttribute('data-label')||el.name)+': '+el.value)});
      window.open(waLink(lines.join('\n')),'_blank','noopener');
      var ok=$('[data-ok]',f);if(ok){ok.hidden=false}
      if(window.DICA_SAVE){var d={};$$('[name]',f).forEach(function(el){d[el.name]=el.type==='checkbox'?el.checked:el.value.trim()});window.DICA_SAVE(f,d)}
    });
  });

  /* Planos -> formulário com o plano escolhido */
  $$('[data-plan]').forEach(function(a){a.addEventListener('click',function(){var s=$('#fp');if(s)s.value=a.getAttribute('data-plan')})});

  /* Página genérica "em breve" (?area=Nome) */
  var area=new URLSearchParams(location.search).get('area');
  if(area){$$('[data-area]').forEach(function(el){el.textContent=area});document.title=area+' · em breve · Dicanimal'}

  $$('[data-year]').forEach(function(el){el.textContent=new Date().getFullYear()});
})();

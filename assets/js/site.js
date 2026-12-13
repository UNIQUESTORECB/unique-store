/* DICANIMAL · O Universo Pet — interações do site público (v3)
   Estados sempre com prefixo is-. Nada aqui depende do banco: o funil funciona
   mesmo sem dados, e dados.js só enriquece quando há perfis publicados. */
(function(){
  'use strict';
  var d=document,root=d.documentElement,body=d.body;
  var $=function(s,c){return (c||d).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||d).querySelectorAll(s))};
  var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hover=matchMedia('(hover:hover) and (pointer:fine)').matches;

  /* WhatsApp oficial: A CONFIRMAR com a Paula. Vazio = botões de WhatsApp ficam escondidos. */
  window.DICANIMAL=window.DICANIMAL||{whatsapp:''};
  var WA_NUM=String(DICANIMAL.whatsapp||'').replace(/\D/g,'');
  var WA_OK=WA_NUM.length>=12&&!/^0+$/.test(WA_NUM.slice(2));
  window.waLink=function(m){return WA_OK?'https://wa.me/'+WA_NUM+'?text='+encodeURIComponent(m||'Olá! Vim pelo site da Dicanimal.'):''};
  $$('[data-wa]').forEach(function(a){
    if(!WA_OK||a.classList.contains('wa-after'))return;
    a.href=waLink(a.getAttribute('data-wa'));a.target='_blank';a.rel='noopener';a.hidden=false;
  });

  /* Toast */
  var toastEl=$('.toast'),toastT;
  function toast(msg){if(!toastEl)return;toastEl.textContent=msg;toastEl.hidden=false;toastEl.style.animation='none';void toastEl.offsetWidth;toastEl.style.animation='';clearTimeout(toastT);toastT=setTimeout(function(){toastEl.hidden=true},3200)}
  window.DICA_TOAST=toast;

  /* Abertura: some sozinha ou com um toque */
  if(root.classList.contains('intro-on')){
    var endIntro=function(){root.classList.remove('intro-on')};
    setTimeout(endIntro,2700);
    var ib=$('.intro');if(ib)ib.addEventListener('click',endIntro);
  }

  /* Cabeçalho: estado ao rolar + progresso de leitura */
  var hd=$('.hd'),ticking=false;
  function onScroll(){
    ticking=false;
    var y=scrollY,h=root.scrollHeight-innerHeight;
    if(hd){hd.classList.toggle('is-scrolled',y>8);hd.style.setProperty('--prog',(h>0?Math.min(100,y/h*100):0)+'%')}
    words();parallax();sticky();
  }
  addEventListener('scroll',function(){if(!ticking){ticking=true;requestAnimationFrame(onScroll)}},{passive:true});

  /* Menu do celular: o X fica sempre visível no cabeçalho; voltar do celular fecha */
  var burger=$('.burger'),menu=$('#menu');
  if(menu)menu.hidden=false;
  function isOpen(){return root.classList.contains('is-menu')}
  function setMenu(open,fromPop){
    if(!burger||open===isOpen())return;
    root.classList.toggle('is-menu',open);
    burger.setAttribute('aria-expanded',open);
    burger.setAttribute('aria-label',open?'Fechar menu':'Abrir menu');
    if(menu)menu.setAttribute('aria-hidden',!open);
    if(open){try{history.pushState({menu:1},'',location.href)}catch(e){}var f=$('.m-link',menu);if(f)setTimeout(function(){f.focus({preventScroll:true})},350)}
    else if(!fromPop&&history.state&&history.state.menu){try{history.back()}catch(e){}}
  }
  if(menu)menu.setAttribute('aria-hidden','true');
  if(burger)burger.addEventListener('click',function(){setMenu(!isOpen())});
  addEventListener('popstate',function(){if(isOpen())setMenu(false,true)});
  addEventListener('keydown',function(e){if(e.key==='Escape'&&isOpen()){setMenu(false);burger.focus()}});
  $$('#menu a').forEach(function(a){a.addEventListener('click',function(){root.classList.remove('is-menu');burger.setAttribute('aria-expanded','false')})});
  addEventListener('resize',function(){if(innerWidth>=980&&isOpen())setMenu(false)});

  /* Revelar ao rolar */
  var rv=$$('[data-r],.feat');
  if('IntersectionObserver' in window&&!reduce){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('is-in');io.unobserve(e.target)}})},{threshold:.12,rootMargin:'0px 0px -6% 0px'});
    rv.forEach(function(t){io.observe(t)});
    window.DICA_REVEAL=function(el){$$('[data-r]',el).forEach(function(t){io.observe(t)})};
  }else{rv.forEach(function(t){t.classList.add('is-in')});window.DICA_REVEAL=function(el){$$('[data-r]',el).forEach(function(t){t.classList.add('is-in')})}}

  /* Palavras que trocam no hero (sem efeito de digitação) */
  $$('[data-rot]').forEach(function(w){
    var it=$$('span',w);if(it.length<2||reduce)return;
    var i=0;w.classList.add('is-started');it[0].classList.add('is-on');
    setInterval(function(){
      if(d.hidden)return;
      var cur=it[i];i=(i+1)%it.length;var nx=it[i];
      cur.classList.remove('is-on');cur.classList.add('is-out');
      nx.classList.remove('is-out');nx.classList.add('is-on');
      setTimeout(function(){cur.classList.remove('is-out')},800);
    },2600);
  });

  /* Faixa de palavras ligada à rolagem */
  var wt=$('[data-words]');
  function words(){if(!wt||reduce)return;var r=wt.parentNode.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var p=(innerHeight-r.top)/(innerHeight+r.height);wt.style.setProperty('--wx',(-p*Math.max(0,wt.scrollWidth-innerWidth*.6))+'px')}

  /* Profundidade: leve parallax das fotos + inclinação 3D no mouse */
  var frames=$$('.dfr');
  function parallax(){if(reduce)return;frames.forEach(function(f){var r=f.getBoundingClientRect();if(r.bottom<0||r.top>innerHeight)return;var c=(r.top+r.height/2-innerHeight/2)/innerHeight;f.style.setProperty('--py',(c*-18).toFixed(1)+'px')})}
  if(hover&&!reduce){
    $$('[data-tilt]').forEach(function(el){
      el.addEventListener('pointermove',function(e){var r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.setProperty('--tx',(x*8).toFixed(2)+'deg');el.style.setProperty('--ty',(-y*8).toFixed(2)+'deg')});
      el.addEventListener('pointerleave',function(){el.style.setProperty('--tx','0deg');el.style.setProperty('--ty','0deg')});
    });
    $$('.partner,.plan,.front,.cat').forEach(function(c){c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',((e.clientX-r.left)/r.width*100).toFixed(1)+'%');c.style.setProperty('--my',((e.clientY-r.top)/r.height*100).toFixed(1)+'%')})});
  }

  /* Carrosséis nativos (scroll-snap) com botões */
  $$('[data-car]').forEach(function(b){
    b.addEventListener('click',function(){
      var sec=b.closest('.wrap'),car=sec&&$('[data-carousel]',sec);if(!car)return;
      var item=car.firstElementChild,w=item?item.getBoundingClientRect().width+16:300;
      car.scrollBy({left:w*Number(b.getAttribute('data-car')),behavior:reduce?'auto':'smooth'});
    });
  });

  /* Busca: na Home leva ao Guia; no Guia filtra na hora */
  $$('[data-search]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var q=(f.q&&f.q.value||'').trim(),o=(f.onde&&f.onde.value||'').trim();
      if(f.hasAttribute('data-local')&&typeof window.DICA_FILTER==='function'){window.DICA_FILTER(q);return}
      if(f.hasAttribute('data-local')){var first=$('[data-guide-first]');if(first){var cs=$('[name=cidade]',first);if(cs&&o)cs.value=o;first.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})}return}
      var p=new URLSearchParams();if(q)p.set('q',q);if(o)p.set('onde',o);
      location.href='guia.html'+(p.toString()?'?'+p:'');
    });
  });
  (function(){var qs=new URLSearchParams(location.search),f=$('[data-search][data-local]');if(!f)return;if(qs.get('q')&&f.q)f.q.value=qs.get('q');if(qs.get('onde')&&f.onde)f.onde.value=qs.get('onde')})();

  /* Abas do Guia (antes de haver perfis, levam o tutor ao pedido de aviso já com a categoria) */
  var tabs=$('[data-tabs]');
  function pickTab(k){
    if(!tabs)return;
    $$('button',tabs).forEach(function(b){b.setAttribute('aria-selected',b.getAttribute('data-f')===k||b.getAttribute('data-k')===k)});
    var sel=$('[data-guide-first] select[name=categoria]');if(sel)sel.value=k==='todas'?'':k;
  }
  if(tabs){
    tabs.addEventListener('click',function(e){var b=e.target.closest('button[data-f]');if(b)pickTab(b.getAttribute('data-f'))});
    var c0=new URLSearchParams(location.search).get('cat');if(c0){pickTab(c0);var tb=$('[data-f="'+c0+'"]',tabs);if(tb)tb.scrollIntoView({block:'nearest',inline:'center'})}
  }

  /* Mapa: alterna lista e mapa no celular */
  $$('[data-view-btn]').forEach(function(b){
    b.addEventListener('click',function(){
      var w=$('.map-wrap');if(!w)return;w.setAttribute('data-view',b.getAttribute('data-view-btn'));
      $$('[data-view-btn]').forEach(function(x){x.setAttribute('aria-selected',x===b)});
    });
  });
  $$('.map-head .tabs:not(.map-tabs) button').forEach(function(b,_,all){b.addEventListener('click',function(){if(window.DICA_MAP_LIVE)return;all.forEach(function(x){x.classList.toggle('on',x===b)});var s=$('#aviso select[name=categoria]');if(s)s.value=b.getAttribute('data-k')==='todas'?'':b.getAttribute('data-k')})});
  $$('.map-ui button').forEach(function(b){b.addEventListener('click',function(){if(!window.DICA_MAP_LIVE)toast('O mapa interativo abre junto com os primeiros parceiros.')})});

  /* Planos preenchem o cadastro */
  $$('[data-plan]').forEach(function(a){a.addEventListener('click',function(){var s=$('#fp');if(s)s.value=a.getAttribute('data-plan')})});

  /* Perfil de demonstração */
  d.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-demo]');if(a){e.preventDefault();toast('Na versão real, este botão abre o contato do parceiro.')}});

  /* Barra fixa do perfil no celular */
  var main=$('[data-pf-main]'),stk=$('[data-sticky]');
  if(stk)stk.hidden=false;
  function sticky(){if(!main||!stk)return;var r=main.getBoundingClientRect();stk.classList.toggle('is-on',r.bottom<0)}

  /* Formulários: salvam no banco e confirmam na própria página */
  function val(f,n){var el=f.elements[n];return el?String(el.value||'').trim():''}
  $$('[data-form]').forEach(function(f){
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var bad=null;
      $$('input,select,textarea',f).forEach(function(el){
        el.classList.remove('is-bad');
        var ok=el.type==='checkbox'?(!el.required||el.checked):(!el.required||(el.value.trim().length>=(el.minLength>0?el.minLength:1)));
        if(!ok){(el.type==='checkbox'?el.closest('.check'):el).classList.add('is-bad');bad=bad||el}
      });
      if(bad){bad.focus();toast(bad.type==='checkbox'?'Marque a autorização para continuarmos.':'Preencha os campos destacados.');return}
      var type=f.getAttribute('data-form'),data={consentimento:true};
      var files=[];
      if(type==='lead'){['empresa','nome','categoria','cidade','whatsapp','plano','msg'].forEach(function(n){data[n]=val(f,n)})}
      else if(type==='envio'){
        var COLS=['titulo','texto','especie','porte','sexo','idade','cidade','uf','bairro','data_ref','nome','contato','ref_id'];
        data.tipo=f.getAttribute('data-tipo');data.dados={};data.contato_publico=false;
        $$('input,select,textarea',f).forEach(function(el){
          var n=el.name;if(!n||n==='consentimento'||n==='fotos')return;
          if(n==='tipo'){if(el.checked)data.tipo=el.value;return}
          if(n==='contato_publico'){data.contato_publico=el.checked;return}
          var v=el.type==='checkbox'?el.checked:String(el.value||'').trim();
          if(COLS.indexOf(n)>-1){if(v!=='')data[n]=v}else if(v!==''&&v!==false)data.dados[n]=v;
        });
        var fi=$('input[name=fotos]',f);if(fi&&fi.files)files=Array.prototype.slice.call(fi.files,0,+(fi.getAttribute('data-max')||4));
      }
      else{
        var area=f.getAttribute('data-area')||'geral',extra=[];
        if(val(f,'categoria'))extra.push(val(f,'categoria'));
        if(val(f,'cidade'))extra.push(val(f,'cidade'));
        var ints=$$('input[name=int]:checked',f).map(function(i){return i.value});if(ints.length)extra.push(ints.join('+'));
        data.area=(area+(extra.length?':'+extra.join('/'):'')).slice(0,60);
        data.nome=val(f,'nome');data.contato=val(f,'contato').slice(0,160);
      }
      var btn=$('button[type=submit]',f);if(btn){btn.disabled=true;btn.classList.add('is-busy')}
      var err=$('[data-err]',f);if(err)err.hidden=true;
      var p=typeof window.DICA_SAVE==='function'?window.DICA_SAVE(type,data,files):Promise.reject(new Error('sem banco'));
      Promise.resolve(p).then(function(){
        f.classList.add('is-sent');var ok=$('[data-ok]',f);if(ok){ok.hidden=false;ok.setAttribute('tabindex','-1');ok.focus({preventScroll:true});ok.scrollIntoView({behavior:reduce?'auto':'smooth',block:'center'})}
        var wa=$('.wa-after',f);if(wa&&WA_OK){wa.href=waLink(wa.getAttribute('data-wa'));wa.target='_blank';wa.rel='noopener';wa.hidden=false}
      }).catch(function(x){
        console.warn('[Dicanimal] não salvou:',x&&x.message);if(err)err.hidden=false;
      }).then(function(){if(btn){btn.disabled=false;btn.classList.remove('is-busy')}});
    });
    $$('input,select,textarea',f).forEach(function(el){el.addEventListener('input',function(){el.classList.remove('is-bad');var c=el.closest('.check');if(c)c.classList.remove('is-bad')})});
  });

  /* Prévia das fotos escolhidas */
  $$('input[type=file][name=fotos]').forEach(function(inp){
    inp.addEventListener('change',function(){
      var max=+(inp.getAttribute('data-max')||4),box=inp.closest('.fl').querySelector('[data-prev]');
      var fs=Array.prototype.slice.call(inp.files||[]);if(fs.length>max)toast('Vamos usar só as primeiras '+max+' fotos.');
      var big=fs.filter(function(x){return x.size>15*1024*1024});if(big.length)toast('Alguma foto está muito grande. Prefira até 15 MB.');
      if(box){box.innerHTML='';fs.slice(0,max).forEach(function(x){var u=URL.createObjectURL(x),im=new Image();im.src=u;im.alt='';im.onload=function(){URL.revokeObjectURL(u)};box.appendChild(im)})}
    });
  });

  /* Ano no rodapé */
  $$('[data-year]').forEach(function(y){y.textContent=new Date().getFullYear()});

  onScroll();
})();

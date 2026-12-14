/* DICANIMAL · camada de dados do site público (Supabase)
   Regra: o público só vê perfis publicados (garantido pelas regras RLS do banco).
   Sem banco configurado, o site continua mostrando os exemplos rotulados. */
(function(){
  'use strict';
  var C=window.DICANIMAL_CONFIG||{};
  var live=!!(C.supabaseUrl&&C.supabaseKey&&window.supabase);
  var db=live?window.supabase.createClient(C.supabaseUrl,C.supabaseKey,{auth:{persistSession:false,autoRefreshToken:false}}):null;
  window.DICA_LIVE=live;window.DICA_DB=db;
  var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var I=window.DICA_ICONS||{};
  var ROOT=(document.currentScript&&document.currentScript.src||'').replace(/assets\/js\/dados\.js.*$/,'');

  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function ic(k,cls,style){return '<svg class="ic '+(cls||'')+'" viewBox="0 0 48 48" width="24" height="24" aria-hidden="true"'+(style?' style="'+style+'"':'')+'>'+(I[k]||I.pata||'')+'</svg>'}
  function paw(cls){return '<svg class="'+(cls||'paw')+'" viewBox="0 0 48 48" width="20" height="20" fill="currentColor" aria-hidden="true"><use href="#paw"/></svg>'}
  function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'')}
  function digits(s){return String(s||'').replace(/\D/g,'')}
  function waNum(n){n=digits(n);if(n&&n.length<=11)n='55'+n;return n}
  function waHref(num,msg){return 'https://wa.me/'+waNum(num)+'?text='+encodeURIComponent(msg||'Olá! Encontrei vocês no Guia da Dicanimal.')}
  function midia(path){return path?C.supabaseUrl+'/storage/v1/object/public/midia/'+path.split('/').map(encodeURIComponent).join('/'):''}
  function perfilHref(slug){return ROOT+'parceiro.html?p='+encodeURIComponent(slug)}
  function local(p){return [p.bairro,p.cidade&&(p.cidade+(p.uf?'/'+p.uf:''))].filter(Boolean).join(' · ')}
  function evento(pid,tipo,termo){if(!db)return;db.from('eventos_metricas').insert({parceiro_id:pid||null,tipo:tipo,termo:termo||null}).then(function(){})}
  var SEAL=function(){var t=$('#tpl-seal');return t?t.innerHTML:''};
  var WA='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 5 5 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>';
  var PIN='M23 0C10.3 0 0 10.1 0 22.6 0 39.5 23 58 23 58s23-18.5 23-35.4C46 10.1 35.7 0 23 0z';
  function pinSvg(color,icon){return '<svg viewBox="0 0 46 58" aria-hidden="true"><path d="'+PIN+'" fill="'+color+'"/><circle cx="23" cy="22" r="15" fill="#fff"/><svg x="11" y="10" width="24" height="24" viewBox="0 0 48 48" class="ic" style="color:'+color+';--acc:'+(color==='#E84393'?'#15568C':'#E84393')+'">'+(I[icon]||I.pata)+'</svg></svg>'}
  window.DICA_UTIL={esc:esc,ic:ic,paw:paw,norm:norm,midia:midia,pinSvg:pinSvg,waHref:waHref};

  /* Cartão de parceiro (mesmo desenho dos exemplos) */
  function card(p,i){
    var c=p.categoria_cor||'#15568C';
    var flag=p.patrocinado?'<span class="flag ad">'+paw()+' Patrocinado</span>':'<span class="flag">'+paw()+' Parceiro</span>';
    var seal=p.selo_verificado?SEAL():'';
    var ph=p.capa?'<img src="'+esc(midia(p.capa))+'" alt="'+esc(p.nome)+'" loading="lazy">'
      :'<div class="ph-brand" style="--c:'+c+'"><span class="tile" style="--c:'+c+'">'+ic(p.categoria_icone||'pata')+'</span></div>';
    var wa=p.whatsapp?'<a class="btn btn-ver btn-s" href="'+esc(waHref(p.whatsapp))+'" target="_blank" rel="noopener" data-ev="clique_whatsapp" data-pid="'+p.id+'">'+WA+'<span>WhatsApp</span></a>':'<a class="btn btn-ver btn-s" href="'+esc(perfilHref(p.slug))+'">'+WA+'<span>Contato</span></a>';
    return '<article class="partner" style="--c:'+c+';--d:'+(i%3)+'" data-cat="'+esc(p.categoria_slug||'')+'">'+
      '<a class="ph" href="'+esc(perfilHref(p.slug))+'" aria-label="Ver perfil de '+esc(p.nome)+'">'+ph+flag+seal+'</a>'+
      '<div class="bd"><span class="cat-l">'+ic(p.categoria_icone||'pata')+' '+esc(p.categoria||'Guia Animal')+'</span>'+
      '<h3><a href="'+esc(perfilHref(p.slug))+'">'+esc(p.nome)+'</a></h3>'+
      (local(p)?'<p class="meta">'+ic('pin')+' '+esc(local(p))+'</p>':'')+
      (p.resumo?'<p class="resumo">'+esc(p.resumo)+'</p>':'')+
      '<div class="pft">'+wa+'<a class="btn btn-ghost btn-s" href="'+esc(perfilHref(p.slug))+'"><span>Perfil</span></a></div></div><span class="bar"></span></article>';
  }
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-ev]');if(a)evento(a.getAttribute('data-pid'),a.getAttribute('data-ev'))});

  var cache={};
  function publicos(){
    if(!cache.p)cache.p=db.from('guia_publico').select('*').order('destaque_ordem',{ascending:false}).order('nome').limit(1000).then(function(r){if(r.error)throw r.error;return r.data||[]});
    return cache.p;
  }
  function categorias(){
    if(!cache.c)cache.c=db.from('categorias').select('id,slug,nome,icone,cor,ordem').eq('ativa',true).order('ordem').then(function(r){if(r.error)throw r.error;return r.data||[]});
    return cache.c;
  }
  function especialidades(){
    if(!cache.e)cache.e=db.from('especialidades').select('id,nome,categoria_id').eq('ativa',true).order('nome').then(function(r){if(r.error)throw r.error;return r.data||[]});
    return cache.e;
  }

  /* ================= GUIA ================= */
  function guia(){
    var grid=$('[data-guide]');if(!grid)return;
    Promise.all([publicos(),categorias(),especialidades()]).then(function(res){
      var rows=res[0],cats=res[1],esps=res[2];
      if(!rows.length)return;
      var first=$('[data-guide-first]');if(first)first.hidden=true;
      var info=$('[data-results]');if(info)info.hidden=false;
      var st={q:'',cat:'todas',esp:'',cidade:'',ordem:'relevancia'};
      var qs=new URLSearchParams(location.search);
      st.q=qs.get('q')||'';var onde=qs.get('onde')||'';
      if(qs.get('cat')&&cats.some(function(c){return c.slug===qs.get('cat')}))st.cat=qs.get('cat');
      // abas reais
      var tabs=$('[data-tabs]');
      if(tabs){
        var nt=tabs.cloneNode(false);tabs.parentNode.replaceChild(nt,tabs);tabs=nt;
        tabs.innerHTML='<button type="button" data-k="todas" aria-selected="'+(st.cat==='todas')+'">'+ic('pata')+'Todas</button>'+cats.map(function(c){return '<button type="button" data-k="'+esc(c.slug)+'" aria-selected="'+(st.cat===c.slug)+'">'+ic(c.icone)+esc(c.nome)+'</button>'}).join('');
        $$('button',tabs).forEach(function(b){b.addEventListener('click',function(){$$('button',tabs).forEach(function(x){x.setAttribute('aria-selected',x===b)});st.cat=b.getAttribute('data-k');st.esp='';fillEsp();render()})});
        var rs=$('[data-reset]');if(rs)rs.addEventListener('click',function(){st.cat='todas';st.esp='';st.cidade='';st.q='';$$('button',tabs).forEach(function(x){x.setAttribute('aria-selected',x.getAttribute('data-k')==='todas')});$$('select',sel).forEach(function(s){s.selectedIndex=0});var qi=$('[data-local] [name=q]');if(qi)qi.value='';fillEsp();render()});
      }
      var cidades=Array.from(new Set(rows.map(function(r){return r.cidade}).filter(Boolean))).sort();
      var sel=$('.selects');
      if(sel){
        sel.innerHTML='<label class="pill-sel"><span class="sr">Especialidade</span><select data-s="esp"><option value="">Especialidade</option></select></label>'+
          '<label class="pill-sel"><span class="sr">Cidade</span><select data-s="cidade"><option value="">Todas as cidades</option>'+cidades.map(function(c){return '<option>'+esc(c)+'</option>'}).join('')+'</select></label>'+
          '<label class="pill-sel"><span class="sr">Ordenar</span><select data-s="ordem"><option value="relevancia">Mais relevantes</option><option value="recentes">Mais recentes</option><option value="nome">Nome (A–Z)</option></select></label>';
        $$('select',sel).forEach(function(s){s.addEventListener('change',function(){st[s.getAttribute('data-s')]=s.value;render()})});
      }
      function fillEsp(){
        var s=$('[data-s=esp]');if(!s)return;
        var cat=cats.filter(function(c){return c.slug===st.cat})[0];
        var list=esps.filter(function(e){return !cat||e.categoria_id===cat.id});
        s.innerHTML='<option value="">Especialidade</option>'+list.map(function(e){return '<option>'+esc(e.nome)+'</option>'}).join('');
      }
      fillEsp();
      if(onde){var c=cidades.filter(function(c){return norm(c)===norm(onde)})[0];if(c){st.cidade=c;var cs=$('[data-s=cidade]');if(cs)cs.value=c}}
      window.DICA_FILTER=function(q){st.q=q||'';var o=$('[data-local] [name=onde]');if(o&&o.value){var c=cidades.filter(function(c){return norm(c)===norm(o.value)})[0];st.cidade=c||'';var cs=$('[data-s=cidade]');if(cs)cs.value=st.cidade}render();if(st.q)evento(null,'busca',st.q.slice(0,80))};
      function render(){
        var terms=norm(st.q).split(/\s+/).filter(Boolean);
        var out=rows.filter(function(r){
          if(st.cat!=='todas'&&r.categoria_slug!==st.cat)return false;
          if(st.esp&&(r.especialidades||[]).indexOf(st.esp)<0)return false;
          if(st.cidade&&r.cidade!==st.cidade)return false;
          return terms.every(function(t){return (r.busca||'').indexOf(t)>-1});
        }).map(function(r){var sc=0;terms.forEach(function(t){if(norm(r.nome).indexOf(t)>-1)sc+=3;if(norm(r.categoria).indexOf(t)>-1)sc+=2});return {r:r,sc:sc}});
        out.sort(function(a,b){
          if(st.ordem==='nome')return a.r.nome.localeCompare(b.r.nome,'pt');
          if(st.ordem==='recentes')return String(b.r.publicado_em).localeCompare(String(a.r.publicado_em));
          return b.sc-a.sc||(b.r.destaque_ordem-a.r.destaque_ordem)||a.r.nome.localeCompare(b.r.nome,'pt');
        });
        var html=out.map(function(o,i){return card(o.r,i)});
        grid.innerHTML=html.join('');
        var n=$('[data-count]');if(n)n.textContent=out.length;
        var em=$('[data-empty]');if(em)em.hidden=!!out.length;
      }
      var qi=$('[data-local] [name=q]');if(qi&&st.q)qi.value=st.q;
      render();
    }).catch(function(e){console.warn('[Dicanimal] Guia em modo exemplo:',e&&e.message)});
  }

  /* ================= VITRINE (Home) ================= */
  function vitrine(){
    var v=$('[data-vitrine]');if(!v)return;
    publicos().then(function(rows){
      if(!rows.length)return;
      var top=rows.slice().sort(function(a,b){return (b.destaque_ordem-a.destaque_ordem)||String(b.publicado_em).localeCompare(String(a.publicado_em))}).slice(0,3);
      v.innerHTML=top.map(card).join('');v.hidden=false;
      var em=$('[data-vitrine-empty]');if(em)em.hidden=true;
      var n=$('[data-vitrine-note]');if(n)n.textContent='Alguns dos parceiros já publicados no Guia, com selo, categoria, localização e contato direto.';
    }).catch(function(){});
  }

  /* ================= MAPA ================= */
  function mapa(){
    var wrap=$('.map-wrap');if(!wrap||!window.L)return;
    Promise.all([publicos(),categorias()]).then(function(res){
      var rows=res[0].filter(function(r){return r.lat!=null&&r.lng!=null}),cats=res[1];
      var head=$('.ml-head');
      if(!rows.length)return;
      window.DICA_MAP_LIVE=true;
      var canvas=$('.map-canvas',wrap);
      $$('.city,.pin,.map-badge',canvas).forEach(function(n){n.remove()});
      var note=$('.map-note',canvas);if(note)note.remove();
      var el=document.createElement('div');el.className='lmap';canvas.insertBefore(el,canvas.firstChild);
      var map=L.map(el,{zoomControl:false,scrollWheelZoom:false,attributionControl:true});
      L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(map);
      var list=$('.map-list',wrap),st={cat:'todas'},markers={},me=null;
      function icon(r){return L.divIcon({className:'lpin',html:'<div class="pin" style="position:relative;left:0;top:0;transform:none"><span class="pulse"></span>'+pinSvg(r.categoria_cor||'#15568C',r.categoria_icone||'pata')+'</div>',iconSize:[46,58],iconAnchor:[23,58],popupAnchor:[0,-54]})}
      function popup(r){return '<div class="lpop"><b>'+esc(r.nome)+'</b><span>'+esc(r.categoria||'')+(local(r)?' · '+esc(local(r)):'')+'</span><div>'+
        (r.whatsapp?'<a class="btn btn-ver btn-s" target="_blank" rel="noopener" data-ev="clique_whatsapp" data-pid="'+r.id+'" href="'+esc(waHref(r.whatsapp))+'">'+WA+' WhatsApp</a>':'')+
        '<a class="btn btn-ghost btn-s" href="'+esc(perfilHref(r.slug))+'">Perfil</a></div></div>'}
      function dist(r){if(!me)return null;var R=6371,dLa=(r.lat-me[0])*Math.PI/180,dLo=(r.lng-me[1])*Math.PI/180,a=Math.sin(dLa/2)*Math.sin(dLa/2)+Math.cos(me[0]*Math.PI/180)*Math.cos(r.lat*Math.PI/180)*Math.sin(dLo/2)*Math.sin(dLo/2);return R*2*Math.atan2(Math.sqrt(a),Math.sqrt(1-a))}
      function render(fit){
        Object.keys(markers).forEach(function(k){map.removeLayer(markers[k])});markers={};
        var vis=rows.filter(function(r){return st.cat==='todas'||r.categoria_slug===st.cat});
        if(me)vis.sort(function(a,b){return dist(a)-dist(b)});
        var b=[];
        vis.forEach(function(r){var m=L.marker([r.lat,r.lng],{icon:icon(r),title:r.nome}).addTo(map).bindPopup(popup(r));markers[r.id]=m;b.push([r.lat,r.lng])});
        list.innerHTML='<li class="ml-head"><b>'+vis.length+' '+(vis.length===1?'ponto':'pontos')+'</b><span>'+(me?'mais perto primeiro':'publicados pela equipe')+'</span></li>'+
          vis.map(function(r){var d=dist(r);return '<li class="mi-item" data-id="'+r.id+'" tabindex="0"><span class="tile" style="--c:'+(r.categoria_cor||'#15568C')+'">'+ic(r.categoria_icone||'pata')+'</span><div><b>'+esc(r.nome)+'</b><span>'+esc(r.categoria||'')+(r.cidade?' · '+esc(r.cidade):'')+'</span></div><span class="dist">'+(d!=null?(d<1?Math.round(d*1000)+' m':d.toFixed(1).replace('.',',')+' km'):'ver')+'</span></li>'}).join('');
        $$('.mi-item',list).forEach(function(it){
          function go(){var m=markers[it.getAttribute('data-id')];$$('.mi-item',list).forEach(function(x){x.classList.toggle('on',x===it)});if(m){if(innerWidth<=960){var mb=$('[data-view-btn=mapa]');if(mb)mb.click();setTimeout(function(){map.invalidateSize();map.setView(m.getLatLng(),16);m.openPopup()},60)}else{map.flyTo(m.getLatLng(),16,{duration:.6});m.openPopup()}}}
          it.addEventListener('click',go);it.addEventListener('keydown',function(e){if(e.key==='Enter')go()});
        });
        if(fit&&b.length){if(b.length===1)map.setView(b[0],15);else map.fitBounds(b,{padding:[40,40]})}
      }
      var tabs=$('.map-head .tabs:not(.map-tabs)');
      if(tabs){
        var nt=tabs.cloneNode(false);tabs.parentNode.replaceChild(nt,tabs);tabs=nt;
        tabs.innerHTML='<button type="button" class="on" data-k="todas">'+ic('pata')+' Todas</button>'+cats.map(function(c){return '<button type="button" data-k="'+esc(c.slug)+'">'+ic(c.icone)+' '+esc(c.nome)+'</button>'}).join('');
        $$('button',tabs).forEach(function(b){b.addEventListener('click',function(){$$('button',tabs).forEach(function(x){x.classList.toggle('on',x===b)});st.cat=b.getAttribute('data-k');render(true)})});
      }
      var ui=$$('.map-ui button',canvas).map(function(b){var n=b.cloneNode(true);b.parentNode.replaceChild(n,b);return n});
      if(ui[0])ui[0].addEventListener('click',function(){map.zoomIn()});
      if(ui[1])ui[1].addEventListener('click',function(){map.zoomOut()});
      if(ui[2])ui[2].addEventListener('click',function(){
        if(!navigator.geolocation)return;
        navigator.geolocation.getCurrentPosition(function(pos){me=[pos.coords.latitude,pos.coords.longitude];
          L.circleMarker(me,{radius:9,color:'#fff',weight:3,fillColor:'#E84393',fillOpacity:1}).addTo(map);map.setView(me,14);render(false)},function(){},{timeout:8000});
      });
      $$('[data-view-btn]').forEach(function(b){b.addEventListener('click',function(){setTimeout(function(){map.invalidateSize()},50)})});
      render(true);
    }).catch(function(e){console.warn('[Dicanimal] Mapa em modo exemplo:',e&&e.message)});
  }

  /* ================= PERFIL ================= */
  function perfil(){
    var root=$('[data-perfil]');if(!root)return;
    var slug=new URLSearchParams(location.search).get('p');if(!slug)return;
    db.from('guia_publico').select('*').eq('slug',slug).maybeSingle().then(function(r){
      var p=r.data;
      if(r.error||!p){
        root.innerHTML='<section class="sec band-carl nf"><div class="wrap sh-c"><h1>Perfil <em>não encontrado.</em></h1><p class="lead">Ele pode ter saído do ar ou o endereço mudou.</p><div class="acts acts-c"><a class="btn btn-pet" href="'+ROOT+'guia.html"><span>Voltar ao Guia</span></a></div></div></section>';
        return;
      }
      document.title=p.nome+' · Guia Animal Dicanimal';
      var md=$('meta[name=description]');if(md)md.setAttribute('content',(p.resumo||p.nome+' no Guia Animal da Dicanimal.'));
      var c=p.categoria_cor||'#15568C';
      var set=function(k,h){var e=$('[data-pf='+k+']',root);if(e)e.innerHTML=h;return e};
      var hide=function(k){var e=$('[data-pf='+k+']',root);if(e)e.style.display='none'};
      var cov=$('[data-pf=cover]',root);
      var dfr=$('.pf-cov .dfr',root);
      if(cov){if(p.capa){cov.src=midia(p.capa);cov.alt=p.nome;cov.hidden=false;if(dfr)dfr.remove()}else{var dv=document.createElement('div');dv.className='cover-brand';dv.style.setProperty('--c',c);dv.innerHTML=ic(p.categoria_icone||'pata');cov.replaceWith(dv);if(dfr)dfr.remove()}}
      $$('[data-demo]').forEach(function(a){a.removeAttribute('data-demo')});
      set('crumb-cat','<a href="'+ROOT+'guia.html?q='+encodeURIComponent(p.categoria||'')+'">'+esc(p.categoria||'Guia')+'</a>');
      set('crumb-name','<span>'+esc(p.nome)+'</span>');
      set('tags',(p.patrocinado?'<span class="chip chip-dam"><span class="dot"></span>Patrocinado</span>':'')+(p.selo_verificado?'<span class="chip chip-ver">'+ic('coracao')+' Revisado pela equipe</span>':'')+'<span class="chip">'+ic(p.categoria_icone||'pata')+' '+esc(p.categoria||'')+'</span>');
      var mono=$('[data-pf=mono]',root);
      if(mono){mono.style.setProperty('--c',c);mono.innerHTML=(p.logo?'<img src="'+esc(midia(p.logo))+'" alt="">':ic(p.categoria_icone||'pata'))+(p.selo_verificado?SEAL():'')}
      set('name',esc(p.nome));
      set('meta',esc(p.categoria||'')+(p.especialidades&&p.especialidades.length?' · '+esc(p.especialidades.join(', ')):'')+(local(p)?' <span>·</span> '+ic('pin')+' '+esc(local(p)):''));
      set('about-title',p.resumo?esc(p.resumo):'Sobre '+esc(p.nome));
      set('about',p.descricao?esc(p.descricao).replace(/\n+/g,'</p><p>'):'');
      if(p.servicos&&p.servicos.length)set('svcs',p.servicos.map(function(s){return '<span class="svc">'+ic('pata')+' '+esc(s)+'</span>'}).join(''));else hide('svcs');
      if(!p.selo_verificado)hide('trust');
      var waBtns=$$('[data-pf-wa]');
      waBtns.forEach(function(a){if(p.whatsapp){a.href=waHref(p.whatsapp);a.target='_blank';a.rel='noopener';a.setAttribute('data-ev','clique_whatsapp');a.setAttribute('data-pid',p.id)}else a.style.display='none'});
      var end=[p.logradouro&&(p.logradouro+(p.numero?', '+p.numero:'')),p.bairro,p.cidade&&(p.cidade+'/'+(p.uf||''))].filter(Boolean).join(' · ');
      var rota=(p.lat!=null)?'https://www.google.com/maps/dir/?api=1&destination='+p.lat+','+p.lng:(end?'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent(end):'');
      $$('[data-pf-rota]').forEach(function(a){if(rota){a.href=rota;a.target='_blank';a.rel='noopener';a.setAttribute('data-ev','clique_rota');a.setAttribute('data-pid',p.id)}else a.style.display='none'});
      var info='';
      if(p.whatsapp)info+='<div class="it"><span class="tile" style="--c:#2E9E6B">'+ic('celular')+'</span><div><b>WhatsApp</b><span><a href="'+esc(waHref(p.whatsapp))+'" target="_blank" rel="noopener" data-ev="clique_whatsapp" data-pid="'+p.id+'">'+esc(p.whatsapp)+'</a></span></div></div>';
      if(p.telefone)info+='<div class="it"><span class="tile" style="--c:#1E6AAB">'+ic('celular')+'</span><div><b>Telefone</b><span><a href="tel:'+esc(digits(p.telefone))+'" data-ev="clique_telefone" data-pid="'+p.id+'">'+esc(p.telefone)+'</a></span></div></div>';
      if(end)info+='<div class="it"><span class="tile" style="--c:#15568C">'+ic('pin')+'</span><div><b>Endereço</b><span>'+esc(end)+(p.atende_domicilio?' · atende a domicílio':'')+'</span></div></div>';
      if(p.instagram){var ig=p.instagram.replace(/^@/,'');info+='<div class="it"><span class="tile" style="--c:#E84393">'+ic('social')+'</span><div><b>Instagram</b><span><a href="https://instagram.com/'+encodeURIComponent(ig)+'" target="_blank" rel="noopener">@'+esc(ig)+'</a></span></div></div>'}
      set('info',info);
      var mm=$('[data-pf=minimap]',root);
      if(mm){if(p.lat!=null&&window.L){mm.innerHTML='';var m=L.map(mm,{zoomControl:false,scrollWheelZoom:false,dragging:!L.Browser.mobile,attributionControl:true}).setView([p.lat,p.lng],15);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(m);
        L.marker([p.lat,p.lng],{icon:L.divIcon({className:'lpin',html:'<div class="pin" style="position:relative;left:0;top:0;transform:none">'+pinSvg(c,p.categoria_icone||'pata')+'</div>',iconSize:[46,58],iconAnchor:[23,58]})}).addTo(m)}else mm.style.display='none'}
      var h=Array.isArray(p.horarios)?p.horarios.filter(function(x){return x&&x.dia}):[];
      if(h.length){set('hours',h.map(function(x){return '<div><span>'+esc(x.dia)+'</span><b>'+esc(x.horas||'')+'</b></div>'}).join(''));hide('hours-note')}else hide('hours-card');
      // galeria
      db.from('parceiro_midia').select('papel,ordem,midia(caminho,alt,autorizacao_uso)').eq('parceiro_id',p.id).eq('papel','galeria').order('ordem').then(function(g){
        var imgs=(g.data||[]).filter(function(x){return x.midia&&x.midia.autorizacao_uso});
        if(!imgs.length){hide('gal-card');return}
        set('gal',imgs.slice(0,6).map(function(x){return '<img src="'+esc(midia(x.midia.caminho))+'" alt="'+esc(x.midia.alt||'')+'" loading="lazy">'}).join(''));
        hide('gal-note');var gc=$('[data-pf=gal-chip]',root);if(gc)gc.remove();
      });
      // outros da mesma categoria
      publicos().then(function(rows){
        var o=rows.filter(function(r){return r.id!==p.id&&r.categoria_slug===p.categoria_slug}).slice(0,3);
        if(o.length<3)o=o.concat(rows.filter(function(r){return r.id!==p.id&&o.indexOf(r)<0}).slice(0,3-o.length));
        if(!o.length)return;
        set('others',o.map(card).join(''));var os=$('[data-pf=others-sec]',root);if(os)os.hidden=false;
      });
      $$('.ex-only',root).forEach(function(e){e.remove()});
      root.classList.add('is-live');
      evento(p.id,'visita_perfil');
    });
  }

  /* ================= FORMULÁRIOS ================= */
  window.DICA_SAVE=function(type,d,files){
    if(!db)return Promise.reject(new Error('banco indisponível'));
    var q;
    if(type==='lead')q=db.from('leads').insert({empresa:d.empresa,nome:d.nome,categoria:d.categoria||null,cidade:d.cidade||null,whatsapp:d.whatsapp,plano_interesse:d.plano||null,mensagem:d.msg||null,consentimento:true,origem:'anuncie'});
    else if(type==='envio')return enviar(d,files||[]);
    else q=db.from('avisos').insert({area:d.area||'geral',nome:d.nome||null,contato:d.contato,consentimento:true});
    return q.then(function(r){if(r.error)throw new Error(r.error.message);return true});
  };
  /* Fotos do público: reduzidas no aparelho (máx. 1600 px, JPEG) antes de subir para a pasta "pendente" */
  function uid(){return (window.crypto&&crypto.randomUUID)?crypto.randomUUID():Date.now().toString(36)+Math.random().toString(36).slice(2)}
  function reduz(file){
    return new Promise(function(res){
      if(!/^image\//.test(file.type)){res(null);return}
      var u=URL.createObjectURL(file),im=new Image();
      im.onload=function(){var m=1600,w=im.naturalWidth,h=im.naturalHeight,k=Math.min(1,m/Math.max(w,h)),c=document.createElement('canvas');c.width=Math.round(w*k);c.height=Math.round(h*k);
        c.getContext('2d').drawImage(im,0,0,c.width,c.height);URL.revokeObjectURL(u);c.toBlob(function(b){res(b&&b.size<=5242880?b:null)},'image/jpeg',.84)};
      im.onerror=function(){URL.revokeObjectURL(u);res(file.size<=5242880?file:null)};im.src=u;
    });
  }
  function enviar(d,files){
    var ups=files.map(function(f){return reduz(f).then(function(b){if(!b)return null;var path='pendente/'+uid()+'.jpg';
      return db.storage.from('envios').upload(path,b,{contentType:'image/jpeg',upsert:false}).then(function(r){if(r.error){console.warn('[Dicanimal] foto não subiu:',r.error.message);return null}return path})})});
    return Promise.all(ups).then(function(paths){
      var row={tipo:d.tipo,titulo:String(d.titulo||'').slice(0,140)||'Sem título',texto:d.texto||null,especie:d.especie||null,porte:d.porte||null,sexo:d.sexo||null,idade:d.idade||null,
        cidade:d.cidade||null,uf:d.uf||null,bairro:d.bairro||null,data_ref:d.data_ref||null,fotos:paths.filter(Boolean),dados:d.dados||{},ref_id:d.ref_id||null,
        nome:d.nome,contato:d.contato,contato_publico:!!d.contato_publico,consentimento:true};
      return db.from('envios').insert(row).then(function(r){if(r.error)throw new Error(r.error.message);return true});
    });
  }
  function foto(p){return C.supabaseUrl+'/storage/v1/object/public/envios/'+String(p).split('/').map(encodeURIComponent).join('/')}
  var VAL={cao:'Cão',gato:'Gato',outro:'Outro',pequeno:'Porte pequeno',medio:'Porte médio',grande:'Porte grande',macho:'Macho',femea:'Fêmea',nao_sei:''};
  function dia(s){return s?new Date(s+'T12:00').toLocaleDateString('pt-BR'):''}
  function lugar(e){return [e.bairro,e.cidade&&(e.cidade+(e.uf?'/'+e.uf:''))].filter(Boolean).join(' · ')}
  function ph(e,alt){return e.fotos&&e.fotos.length?'<img src="'+esc(foto(e.fotos[0]))+'" alt="'+esc(alt||e.titulo)+'" loading="lazy">':'<div class="ph-brand" style="--c:#50AEEB"><span class="tile">'+ic('pata')+'</span></div>'}
  function ecard(e){
    var href=ROOT+'animal.html?id='+e.id;
    if(e.tipo==='adocao'||e.tipo==='perdido'||e.tipo==='achado'){
      var fl=e.tipo==='perdido'?'<span class="flag lost">Perdido</span>':e.tipo==='achado'?'<span class="flag found">Encontrado</span>':'<span class="flag">'+paw()+' Para adoção</span>';
      var tags=[VAL[e.especie],VAL[e.porte],VAL[e.sexo],e.idade].filter(Boolean).map(function(t){return '<span class="tg">'+esc(t)+'</span>'}).join('');
      return '<a class="acard" href="'+href+'" style="--c:'+(e.tipo==='achado'?'#2E9E6B':e.tipo==='perdido'?'#E84393':'#C9307A')+'"><span class="ph">'+ph(e)+fl+'</span><span class="bd"><h3>'+esc(e.titulo)+'</h3>'+(tags?'<span class="tagrow">'+tags+'</span>':'')+
        (lugar(e)?'<span class="meta">'+ic('pin')+' '+esc(lugar(e))+(e.data_ref?' · '+dia(e.data_ref):'')+'</span>':'')+'</span><span class="bar"></span></a>';
    }
    if(e.tipo==='protetor'){var D=e.dados||{},per={ong:'ONG ou associação',abrigo:'Abrigo ou lar temporário',protetor:'Protetor independente'}[D.perfil]||'Protetor';
      var ig=D.instagram?String(D.instagram).replace(/^@/,''):'';
      return '<article class="pcard"><span class="tile" style="--c:#2E9E6B">'+ic('casa')+'</span><span class="tg">'+esc(per)+'</span><h3>'+esc(e.titulo)+'</h3>'+(lugar(e)?'<span class="meta">'+ic('pin')+' '+esc(lugar(e))+'</span>':'')+
        (e.texto?'<p>'+esc(e.texto.slice(0,220))+(e.texto.length>220?'…':'')+'</p>':'')+'<span class="tagrow">'+(D.aceita_voluntarios?'<span class="tg">Voluntários</span>':'')+(D.aceita_doacoes?'<span class="tg">Doações</span>':'')+(D.lar_temporario?'<span class="tg">Lar temporário</span>':'')+'</span>'+
        (ig&&/^[A-Za-z0-9._]+$/.test(ig)?'<a class="btn btn-ghost btn-s" target="_blank" rel="noopener" href="https://instagram.com/'+encodeURIComponent(ig)+'"><span>@'+esc(ig)+'</span></a>':'')+(e.contato?'<span class="note">Contato: '+esc(e.contato)+'</span>':'')+'</article>'}
    if(e.tipo==='historia'){return '<article class="hcard"><blockquote>'+esc((e.texto||'').slice(0,420))+((e.texto||'').length>420?'…':'')+'</blockquote><footer>'+(e.fotos&&e.fotos[0]?'<img src="'+esc(foto(e.fotos[0]))+'" alt="" loading="lazy">':'')+'<span><b>'+esc(e.titulo)+'</b>'+(e.nome?' · por '+esc(e.nome):'')+(e.cidade?' · '+esc(e.cidade):'')+'</span></footer></article>'}
    if(e.tipo==='evento'){var d=e.data_ref?new Date(e.data_ref+'T12:00'):null,D2=e.dados||{};
      return '<article class="ecard"><span class="dt"><b>'+(d?d.getDate():'—')+'</b><span>'+(d?d.toLocaleDateString('pt-BR',{month:'short'}).replace('.',''):'')+'</span></span><div><h3>'+esc(e.titulo)+'</h3><p>'+esc([D2.horario,D2.local,e.cidade].filter(Boolean).join(' · '))+'</p>'+(e.texto?'<p>'+esc(e.texto.slice(0,200))+'</p>':'')+'</div></article>'}
    return '';
  }

  /* ================= VITRINES DA COMUNIDADE ================= */
  function feeds(){
    $$('[data-feed]').forEach(function(box){
      var tipos=box.getAttribute('data-feed').split(','),lim=+box.getAttribute('data-limit')||12,key=box.getAttribute('data-feed');
      var empty=$('[data-feed-empty="'+key+'"]'),filters=$('[data-filters="'+key+'"]'),tabs=$('[data-feed-tabs="'+key+'"]');
      var q=db.from('envios_publicos').select('*').in('tipo',tipos).order(tipos[0]==='evento'?'data_ref':'publicado_em',{ascending:tipos[0]==='evento'}).limit(200);
      q.then(function(r){if(r.error)throw r.error;var rows=r.data||[];
        if(tipos[0]==='evento'){var hoje=new Date().toISOString().slice(0,10);rows=rows.filter(function(e){return !e.data_ref||e.data_ref>=hoje})}
        if(!rows.length)return;
        var st={t:tipos,especie:'',porte:'',cidade:''};
        function draw(){var out=rows.filter(function(e){return st.t.indexOf(e.tipo)>-1&&(!st.especie||e.especie===st.especie)&&(!st.porte||e.porte===st.porte)&&(!st.cidade||norm(e.cidade).indexOf(norm(st.cidade))>-1)}).slice(0,lim);
          box.innerHTML=out.map(ecard).join('')||'<p class="note">Nenhum resultado com esse filtro.</p>';box.hidden=false;if(empty)empty.hidden=true}
        if(filters)$$('select,input',filters).forEach(function(el){el.addEventListener(el.tagName==='INPUT'?'input':'change',function(){st[el.name]=el.value;draw()})});
        if(tabs)$$('button',tabs).forEach(function(b){b.addEventListener('click',function(){$$('button',tabs).forEach(function(x){x.setAttribute('aria-selected',x===b)});st.t=b.getAttribute('data-t').split(',');draw()})});
        draw();
      }).catch(function(e){console.warn('[Dicanimal] vitrine:',e&&e.message)});
    });
  }

  /* ================= ANÚNCIO (animal, perdido, achado) ================= */
  function anuncio(){
    var root=$('[data-envio]');if(!root)return;
    var id=new URLSearchParams(location.search).get('id');
    var nao=function(){$$('section',root).forEach(function(s){s.hidden=!s.matches('[data-e=nao]')})};
    if(!id){nao();return}
    db.from('envios_publicos').select('*').eq('id',id).maybeSingle().then(function(r){var e=r.data;if(r.error||!e||['adocao','perdido','achado'].indexOf(e.tipo)<0){nao();return}
      var set=function(k,h){var el=$('[data-e='+k+']',root);if(el)el.innerHTML=h;return el};
      document.title=e.titulo+' · Dicanimal';
      var lbl={adocao:'Para adoção',perdido:'Perdido',achado:'Encontrado'}[e.tipo];
      set('crumb',e.tipo==='adocao'?'Adote':'Perdidos e achados');var cr=$('[data-e=crumb]',root);if(cr)cr.href=ROOT+(e.tipo==='adocao'?'adote.html':'perdidos.html');
      set('titulo',esc(e.titulo));
      set('tags','<span class="chip'+(e.tipo==='perdido'?' chip-dam':e.tipo==='achado'?' chip-ver':'')+'">'+lbl+'</span>');
      set('meta',esc([VAL[e.especie],VAL[e.porte],VAL[e.sexo],e.idade].filter(Boolean).join(' · '))+(lugar(e)?' · '+ic('pin')+' '+esc(lugar(e)):'')+(e.data_ref?' · '+dia(e.data_ref):''));
      set('texto','<p>'+esc(e.texto||'').replace(/\n+/g,'</p><p>')+'</p>');
      var D=e.dados||{},kv=[];
      if(e.tipo==='adocao'){['castrado','vacinado','vermifugado'].forEach(function(k){if(D[k])kv.push([k.charAt(0).toUpperCase()+k.slice(1),'sim'])});if(D.quem_cadastra)kv.push(['Cadastrado por',{protetor:'Protetor independente',ong:'ONG ou abrigo',tutor:'Tutor'}[D.quem_cadastra]||D.quem_cadastra])}
      set('kv',kv.map(function(x){return '<div><span>'+esc(x[0])+'</span><b>'+esc(x[1])+'</b></div>'}).join(''));
      if(e.fotos&&e.fotos.length){set('fotos','<div class="pf-photo"><img src="'+esc(foto(e.fotos[0]))+'" alt="'+esc(e.titulo)+'"></div>');
        if(e.fotos.length>1){set('gal',e.fotos.slice(1).map(function(f){return '<img src="'+esc(foto(f))+'" alt="" loading="lazy">'}).join(''));$('[data-e=gal-box]',root).hidden=false}}
      if(e.contato)set('contato','<div class="ct-box"><b>Contato de quem publicou</b><span>'+esc(e.nome||'')+' · '+esc(e.contato)+'</span></div>');
      var f=$('.form-interesse',root);
      if(f){$('[data-ref]',f).value=e.id;$('[data-ref-title]',f).value=(e.tipo==='adocao'?'Interesse em adotar: ':'Informação sobre: ')+e.titulo;
        if(e.tipo!=='adocao'){$('.form-h h3',f).textContent=e.tipo==='perdido'?'Tenho uma informação':'Acho que é o meu pet';$('.form-h p',f).textContent='Conte o que você sabe. A equipe repassa a quem publicou o aviso.';
          var ta=$('[name=texto]',f);if(ta)ta.placeholder='Onde e quando viu, detalhes que ajudem a confirmar…';$('button[type=submit] span',f).textContent='Enviar informação';$('[data-e=seguranca]',root).hidden=false}}
      set('acts','<a class="btn btn-dam" href="#contato"><span>'+(e.tipo==='adocao'?'Quero adotar':e.tipo==='perdido'?'Tenho uma informação':'É o meu pet')+'</span></a>');
    }).catch(function(){nao()});
  }

  /* ================= REVISTA ================= */
  function corpo(t){return String(t||'').split(/\n\s*\n/).map(function(b){b=b.trim();if(!b)return '';if(/^## /.test(b))return '<h2>'+esc(b.slice(3))+'</h2>';return '<p>'+esc(b).replace(/\n/g,'<br>')+'</p>'}).join('')}
  function revista(){
    var grid=$('[data-materias]');if(!grid)return;
    Promise.all([db.from('materias').select('id,slug,titulo,linha_fina,capa,destaque,publicado_em,categoria_id,autor_nome').in('status',['publicado','agendado']).order('publicado_em',{ascending:false}).limit(200),db.from('revista_categorias').select('*').eq('ativa',true).order('ordem')]).then(function(r){
      if(r[0].error)throw r[0].error;var rows=r[0].data||[],cats=r[1].data||[];if(!rows.length)return;
      var cat=function(id){return cats.filter(function(c){return c.id===id})[0]||{nome:'Revista',cor:'#15568C',slug:''}};
      function card(m,big){var c=cat(m.categoria_id);return '<a class="mcard'+(big?' big':'')+'" style="--c:'+c.cor+'" href="'+ROOT+'materia.html?m='+encodeURIComponent(m.slug)+'"><span class="ph">'+(m.capa?'<img src="'+esc(midia(m.capa))+'" alt="" loading="lazy">':'<svg class="sym" viewBox="0 0 1790 1790" aria-hidden="true"><use href="#ds"/></svg>')+'</span><span class="bd"><span class="ed-l">'+esc(c.nome)+'</span><h3>'+esc(m.titulo)+'</h3>'+(m.linha_fina?'<p>'+esc(m.linha_fina)+'</p>':'')+'</span></a>'}
      var dest=$('[data-rev-destaque]'),st='';
      function draw(){var c=cats.filter(function(x){return x.slug===st})[0];var out=rows.filter(function(m){return !st||(c&&m.categoria_id===c.id)});
        var d=!st&&out.filter(function(m){return m.destaque})[0];
        if(dest){dest.innerHTML=d?card(d,true):'';dest.hidden=!d}
        grid.innerHTML=out.filter(function(m){return m!==d}).map(function(m){return card(m)}).join('')||'<p class="note">Nenhuma matéria nesta editoria ainda.</p>';grid.hidden=false;var em=$('[data-materias-empty]');if(em)em.hidden=true}
      var tabs=$('[data-rev-tabs]');
      function pick(k){st=k;if(tabs)$$('button',tabs).forEach(function(x){x.setAttribute('aria-selected',x.getAttribute('data-rc')===k)});draw()}
      if(tabs)$$('button',tabs).forEach(function(b){b.addEventListener('click',function(){pick(b.getAttribute('data-rc'))})});
      $$('[data-rc-go]').forEach(function(a){a.addEventListener('click',function(){pick(a.getAttribute('data-rc-go'))})});
      draw();
    }).catch(function(e){console.warn('[Dicanimal] revista:',e&&e.message)});
  }
  function materia(){
    var root=$('[data-materia]');if(!root)return;
    var slug=new URLSearchParams(location.search).get('m'),set=function(k,h){var el=$('[data-m='+k+']',root);if(el)el.innerHTML=h;return el};
    var miss=function(){set('titulo','Matéria <em>não encontrada.</em>');set('linha','Ela pode ter saído do ar. Veja as outras matérias da Revista.');set('corpo','<p><a class="btn btn-pet" href="'+ROOT+'revista.html"><span>Ir para a Revista</span></a></p>')};
    if(!slug){miss();return}
    db.from('materias').select('*,revista_categorias(nome,cor)').eq('slug',slug).maybeSingle().then(function(r){var m=r.data;if(r.error||!m){miss();return}
      document.title=m.titulo+' · Revista Dicanimal';var md=$('meta[name=description]');if(md&&m.linha_fina)md.setAttribute('content',m.linha_fina);
      set('cat',esc(m.revista_categorias&&m.revista_categorias.nome||'Matéria'));set('titulo',esc(m.titulo));set('linha',esc(m.linha_fina||''));
      set('by',[m.autor_nome&&('Por '+esc(m.autor_nome)),m.publicado_em&&new Date(m.publicado_em).toLocaleDateString('pt-BR',{day:'numeric',month:'long',year:'numeric'})].filter(Boolean).join(' · '));
      if(m.capa){var cv=set('capa','<img src="'+esc(midia(m.capa))+'" alt="">');cv.hidden=false}
      set('corpo',corpo(m.corpo));
      if(m.revisao_tecnica){var rv=set('revisao',ic('saude')+' '+esc(m.revisao_tecnica));rv.hidden=false}
    }).catch(miss);
  }

  /* ================= STORE e KIDS ================= */
  function produtos(){
    $$('[data-produtos]').forEach(function(grid){
      var linha=grid.getAttribute('data-produtos'),empty=$('[data-produtos-empty="'+linha+'"]'),tabs=$('[data-prod-tabs]');
      db.from('produtos').select('*').eq('linha',linha).eq('status','publicado').order('ordem').then(function(r){if(r.error)throw r.error;var rows=r.data||[];if(!rows.length)return;
        var cat=tabs?'fisico':'';
        function draw(){var out=rows.filter(function(p){return !cat||p.catalogo===cat});
          grid.innerHTML=out.map(function(p){var msg='Olá! Tenho interesse no produto '+p.nome+' da Store Dicanimal.',wa=window.waLink&&window.waLink(msg);
            return '<article class="prod-card"><span class="ph">'+(p.fotos&&p.fotos[0]?'<img src="'+esc(midia(p.fotos[0]))+'" alt="'+esc(p.nome)+'" loading="lazy">':'<svg class="sym" viewBox="0 0 1790 1790" width="64" aria-hidden="true"><use href="#ds"/></svg>')+'</span><span class="bd"><span class="tg">'+(p.catalogo==='digital'?'Digital':'Físico')+'</span><h3>'+esc(p.nome)+'</h3>'+(p.descricao?'<p>'+esc(p.descricao.slice(0,180))+'</p>':'')+'<span class="price">'+esc(p.preco||'Sob consulta')+'</span>'+
              (wa?'<a class="btn btn-ver btn-s" target="_blank" rel="noopener" href="'+esc(wa)+'">'+WA+'<span>Pedir pelo WhatsApp</span></a>':'<a class="btn btn-pet btn-s" href="#aviso"><span>Tenho interesse</span></a>')+'</span></article>'}).join('')||'<p class="note">Nenhum produto neste catálogo ainda.</p>';
          grid.hidden=false;if(empty)empty.hidden=true}
        if(tabs)$$('button',tabs).forEach(function(b){b.addEventListener('click',function(){$$('button',tabs).forEach(function(x){x.setAttribute('aria-selected',x===b)});cat=b.getAttribute('data-c');draw()})});
        draw();
      }).catch(function(e){console.warn('[Dicanimal] store:',e&&e.message)});
    });
  }


  if(!live)return;
  document.documentElement.classList.add('dica-live');
  guia();vitrine();mapa();perfil();feeds();anuncio();revista();materia();produtos();
})();

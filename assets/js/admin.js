/* DICANIMAL · Painel da equipe
   Cadastro, revisão e publicação de parceiros, CRM de leads, taxonomia, planos, equipe e auditoria.
   Toda permissão real é garantida no banco (RLS + regras de publicação); aqui só organizamos a tela. */
(function(){
  'use strict';
  var C=window.DICANIMAL_CONFIG||{};
  var $=function(s,c){return (c||document).querySelector(s)},$$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};
  var I=window.DICA_ICONS||{};
  function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
  function ic(k,cls){return '<svg class="ic '+(cls||'')+'" viewBox="0 0 48 48" width="24" height="24" aria-hidden="true">'+(I[k]||I.pata||'')+'</svg>'}
  function slugify(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'').slice(0,80)}
  function dt(s){if(!s)return '—';var d=new Date(s);return d.toLocaleDateString('pt-BR')+' '+d.toLocaleTimeString('pt-BR',{hour:'2-digit',minute:'2-digit'})}
  function dia(s){return s?new Date(s+(s.length===10?'T12:00':'')).toLocaleDateString('pt-BR'):'—'}
  function digits(s){return String(s||'').replace(/\D/g,'')}
  function midia(path){return C.supabaseUrl+'/storage/v1/object/public/midia/'+String(path).split('/').map(encodeURIComponent).join('/')}

  var view=$('[data-view]'),side=$('.adm-side'),login=$('[data-login]');
  if(!(C.supabaseUrl&&C.supabaseKey&&window.supabase)){
    var b=$('[data-offline]');if(b)b.hidden=false;return;
  }
  var db=window.supabase.createClient(C.supabaseUrl,C.supabaseKey);
  var S={user:null,me:null,cats:[],esps:[],planos:[]};

  var STATUS={rascunho:['Rascunho','#4B6276'],pendente:['Pendente','#C98A00'],aprovado:['Aprovado','#1E6AAB'],agendado:['Agendado','#50AEEB'],publicado:['Publicado','#2E9E6B'],em_revisao:['Em revisão','#E84393'],arquivado:['Arquivado','#8a96a3'],recusado:['Recusado','#C9307A']};
  var LEAD={novo:'Novo lead',em_conversa:'Em conversa',proposta:'Proposta',fechado:'Fechado',perdido:'Perdido'};
  var PAPEL={admin:'Admin · tudo, inclusive equipe e planos',editor:'Editor · cadastra, revisa e publica',comercial:'Comercial · leads, planos dos parceiros e rascunhos',leitura:'Leitura · só consulta'};
  function badge(st){var s=STATUS[st]||[st,'#4B6276'];return '<span class="st-badge" style="--c:'+s[1]+'">'+s[0]+'</span>'}
  function can(what){var p=S.me&&S.me.papel;return {editar:['admin','editor','comercial'],publicar:['admin','editor'],comercial:['admin','comercial'],admin:['admin']}[what].indexOf(p)>-1}

  function toast(msg,tipo){var t=document.createElement('div');t.className='toast '+(tipo||'');t.textContent=msg;document.body.appendChild(t);setTimeout(function(){t.classList.add('out')},3600);setTimeout(function(){t.remove()},4200)}
  function ok(r){if(r.error)throw r.error;return r.data}
  function fail(e){console.error(e);var m=(e&&e.message)||String(e);if(/row-level security/i.test(m))m='Seu papel não permite esta ação.';toast(m,'err')}

  /* ---------------- autenticação ---------------- */
  function showLogin(mode){
    side.hidden=true;$('.adm').classList.add('no-side');view.innerHTML='';login.hidden=false;
    var f=$('form',login),msg=$('[data-login-msg]',login);
    $$('[data-mode]',login).forEach(function(e){e.hidden=e.getAttribute('data-mode')!==mode});
    msg.textContent='';
    f.onsubmit=function(e){
      e.preventDefault();var em=f.email.value.trim(),pw=f.senha?f.senha.value:'';
      var act=e.submitter&&e.submitter.getAttribute('data-act')||'entrar';
      msg.textContent='Um instante…';
      var p;
      if(mode==='nova'){p=db.auth.updateUser({password:f.nova.value}).then(function(r){if(r.error)throw r.error;msg.textContent='Senha atualizada.';location.hash='#inicio';boot()})}
      else if(act==='criar')p=db.auth.signUp({email:em,password:pw,options:{emailRedirectTo:location.href.split('#')[0]}}).then(function(r){if(r.error)throw r.error;msg.textContent=r.data.session?'Conta criada.':'Conta criada. Confirme pelo link enviado ao seu e-mail e volte aqui para entrar.';if(r.data.session)boot()});
      else if(act==='esqueci')p=db.auth.resetPasswordForEmail(em,{redirectTo:location.href.split('#')[0]}).then(function(r){if(r.error)throw r.error;msg.textContent='Se o e-mail tiver conta, enviamos um link para criar uma nova senha.'});
      else p=db.auth.signInWithPassword({email:em,password:pw}).then(function(r){if(r.error)throw r.error;boot()});
      p.catch(function(e){msg.textContent=/Invalid login/i.test(e.message)?'E-mail ou senha incorretos.':e.message});
    };
  }
  db.auth.onAuthStateChange(function(ev){if(ev==='PASSWORD_RECOVERY')showLogin('nova')});

  function boot(){
    db.auth.getSession().then(function(r){
      var s=r.data&&r.data.session;
      if(!s){showLogin('entrar');return}
      S.user=s.user;
      return db.from('equipe').select('*').eq('user_id',s.user.id).maybeSingle().then(function(e){
        S.me=e.data;
        if(!S.me||!S.me.ativo){
          showLogin('espera');$('[data-espera-email]',login).textContent=s.user.email;return;
        }
        login.hidden=true;side.hidden=false;$('.adm').classList.remove('no-side');
        $('[data-me]').innerHTML='<b>'+esc(S.me.nome)+'</b><span>'+esc(S.me.papel)+'</span>';
        $$('[data-only]').forEach(function(a){a.hidden=!can(a.getAttribute('data-only'))});
        return loadBase().then(route);
      });
    }).catch(fail);
  }
  $$('[data-sair]').forEach(function(b){b.addEventListener('click',function(){db.auth.signOut().then(function(){S.me=null;showLogin('entrar')})})});

  function loadBase(){
    return Promise.all([db.from('categorias').select('*').order('ordem'),db.from('especialidades').select('*').order('nome'),db.from('planos').select('*').order('nivel')])
      .then(function(r){S.cats=ok(r[0]);S.esps=ok(r[1]);S.planos=ok(r[2])});
  }

  /* ---------------- rotas ---------------- */
  var ROUTES={inicio:inicio,parceiros:parceiros,parceiro:editor,leads:leads,categorias:categorias,planos:planos,equipe:equipe,avisos:avisos,auditoria:auditoria};
  function route(){
    if(!S.me)return;
    var h=location.hash.replace(/^#/,'')||'inicio',parts=h.split('/'),fn=ROUTES[parts[0]]||inicio;
    $$('.adm-nav a').forEach(function(a){a.classList.toggle('on',a.getAttribute('href')==='#'+parts[0]||(parts[0]==='parceiro'&&a.getAttribute('href')==='#parceiros')||(parts[0]==='envio'&&a.getAttribute('href')==='#moderacao')||(parts[0]==='materia'&&a.getAttribute('href')==='#materias')||(parts[0]==='produto'&&a.getAttribute('href')==='#produtos'))});
    view.innerHTML='<div class="adm-loading">'+ic('pata')+' Carregando…</div>';
    window.scrollTo(0,0);
    Promise.resolve(fn(parts[1])).catch(fail);
  }
  addEventListener('hashchange',route);

  function top(t,extra){return '<div class="adm-top"><h1>'+t+'</h1>'+(extra||'')+'</div>'}

  /* ---------------- início ---------------- */
  function inicio(){
    return Promise.all([db.rpc('resumo_painel'),db.from('parceiros').select('id,nome,status,atualizado_em').in('status',['pendente','em_revisao']).order('atualizado_em').limit(6),db.from('leads').select('id,empresa,cidade,criado_em').eq('status','novo').order('criado_em',{ascending:false}).limit(6)])
    .then(function(r){
      var R=ok(r[0])||{},pend=ok(r[1]),novos=ok(r[2]);
      var k=[['Envios a moderar','coracao','#C9307A',R.envios_pendentes,'#moderacao'],['Leads novos','celular','#E84393',R.leads_novos,'#leads'],['Perfis a revisar','revista','#50AEEB',R.a_revisar,'#parceiros/pendente'],['Perfis no ar','pin','#2E9E6B',R.publicados,'#parceiros/publicado'],['Renovações em 30 dias','coleira','#15568C',R.renovacoes,'#parceiros']];
      var ps=R.por_status||{},fn=R.funil||{};
      var todo=pend.map(function(p){return '<a class="todo-it" href="#parceiro/'+p.id+'"><span class="tile" style="--c:#50AEEB">'+ic('revista')+'</span><div><b>'+esc(p.nome)+'</b><span>'+STATUS[p.status][0]+' · '+dt(p.atualizado_em)+'</span></div></a>'}).join('')+
        novos.map(function(l){return '<a class="todo-it" href="#leads"><span class="tile" style="--c:#E84393">'+ic('celular')+'</span><div><b>'+esc(l.empresa)+'</b><span>Lead novo'+(l.cidade?' · '+esc(l.cidade):'')+' · '+dt(l.criado_em)+'</span></div></a>'}).join('');
      view.innerHTML=top('Olá, '+esc(S.me.nome.split(' ')[0]),'<span class="chip">'+esc(S.me.papel)+'</span><a class="btn btn-ghost btn-sm" href="../index.html" target="_blank" style="margin-left:auto">Ver o site</a>')+
        '<section class="adm-hero bg-pet on-dark"><div><p class="eyebrow">Painel Dicanimal</p><h2 style="font-size:clamp(1.6rem,3vw,2.3rem);margin:0 0 .5rem">Vamos operar <em>por exceção.</em></h2><p style="margin:0;max-width:52ch">Aqui aparece só o que precisa de ação hoje. Todo perfil passa por revisão humana antes de ir ao ar.</p></div>'+
        (can('editar')?'<a class="btn btn-dam" href="#parceiro/novo">+ Novo parceiro</a>':'')+'</section>'+
        '<div class="kpis">'+k.map(function(x){return '<a class="kpi" href="'+x[4]+'" style="--c:'+x[2]+'"><span class="tile" style="--c:'+x[2]+'">'+ic(x[1])+'</span><b>'+(x[3]||0)+'</b><span>'+x[0]+'</span></a>'}).join('')+'</div>'+
        '<div class="boxes"><div class="box"><div class="box-h"><h2>Precisa de você hoje</h2><span class="chip">'+(pend.length+novos.length)+' itens</span></div>'+(todo?'<div class="todo-list">'+todo+'</div>':'<div class="empty"><b style="color:var(--pet)">Nenhuma pendência.</b><span>Perfis a revisar e leads novos aparecem aqui.</span></div>')+'</div>'+
        '<div class="box"><div class="box-h"><h2>Publicação</h2><span class="chip chip-ver">perfis</span></div><div class="flow">'+['rascunho','pendente','aprovado','publicado'].map(function(s){return '<a href="#parceiros/'+s+'"><b>'+(ps[s]||0)+'</b>'+STATUS[s][0]+'</a>'}).join('')+'</div></div>'+
        '<div class="box"><div class="box-h"><h2>Funil comercial</h2><span class="chip chip-dam">CRM</span></div><div class="flow">'+['novo','em_conversa','proposta','fechado'].map(function(s){return '<a href="#leads"><b>'+(fn[s]||0)+'</b>'+LEAD[s]+'</a>'}).join('')+'</div></div>'+
        '<div class="box"><div class="box-h"><h2>Lista de espera</h2><a class="btn btn-ghost btn-sm" href="#avisos">Ver</a></div><p style="margin:0"><b style="font:500 2rem/1 var(--serif);color:var(--pet)">'+(R.avisos||0)+'</b> pessoas pediram aviso de abertura (Revista, Adote, Store, Kids, login).</p></div></div>';
    });
  }

  /* ---------------- lista de parceiros ---------------- */
  function parceiros(stInicial){
    var st={status:stInicial||'',cat:'',q:''};
    view.innerHTML=top('Parceiros',can('editar')?'<a class="btn btn-dam btn-sm" href="#parceiro/novo" style="margin-left:auto">+ Novo parceiro</a>':'')+
      '<div class="box"><div class="filters"><input class="in" type="search" placeholder="Buscar por nome…" data-f="q"><select class="in" data-f="status"><option value="">Todos os status</option>'+Object.keys(STATUS).map(function(s){return '<option value="'+s+'"'+(s===st.status?' selected':'')+'>'+STATUS[s][0]+'</option>'}).join('')+'</select>'+
      '<select class="in" data-f="cat"><option value="">Todas as categorias</option>'+S.cats.map(function(c){return '<option value="'+c.id+'">'+esc(c.nome)+'</option>'}).join('')+'</select></div><div data-list></div></div>';
    var list=$('[data-list]',view);
    function load(){
      var q=db.from('parceiros').select('id,nome,slug,status,patrocinado,selo_verificado,atualizado_em,categoria_id,parceiro_localizacao(cidade)').order('atualizado_em',{ascending:false}).limit(300);
      if(st.status)q=q.eq('status',st.status);if(st.cat)q=q.eq('categoria_id',st.cat);if(st.q)q=q.ilike('nome','%'+st.q+'%');
      return q.then(function(r){var rows=ok(r);
        if(!rows.length){list.innerHTML='<div class="empty"><b style="color:var(--pet)">Nenhum parceiro aqui ainda.</b><span>'+(can('editar')?'Comece pelo botão “Novo parceiro”. Os dados reais vêm da equipe; nada é inventado.':'Quando a equipe cadastrar, eles aparecem aqui.')+'</span></div>';return}
        var cat=function(id){var c=S.cats.filter(function(x){return x.id===id})[0];return c?c.nome:'—'};
        list.innerHTML='<div class="tbl"><table><thead><tr><th>Parceiro</th><th>Categoria</th><th>Cidade</th><th>Status</th><th>Atualizado</th></tr></thead><tbody>'+rows.map(function(p){
          var loc=p.parceiro_localizacao&&(Array.isArray(p.parceiro_localizacao)?p.parceiro_localizacao[0]:p.parceiro_localizacao);
          return '<tr data-href="#parceiro/'+p.id+'"><td><b>'+esc(p.nome)+'</b>'+(p.patrocinado?' <span class="mini dam">patrocinado</span>':'')+(p.selo_verificado?' <span class="mini ver">selo</span>':'')+'</td><td>'+esc(cat(p.categoria_id))+'</td><td>'+esc(loc&&loc.cidade||'—')+'</td><td>'+badge(p.status)+'</td><td>'+dt(p.atualizado_em)+'</td></tr>'}).join('')+'</tbody></table></div>';
        $$('tr[data-href]',list).forEach(function(tr){tr.addEventListener('click',function(){location.hash=tr.getAttribute('data-href')})});
      });
    }
    var t;$$('[data-f]',view).forEach(function(el){el.addEventListener(el.tagName==='INPUT'?'input':'change',function(){st[el.getAttribute('data-f')]=el.value;clearTimeout(t);t=setTimeout(function(){load().catch(fail)},250)})});
    return load();
  }

  /* ---------------- editor de parceiro ---------------- */
  function editor(id){
    var novo=!id||id==='novo';
    if(novo&&!can('editar')){location.hash='#parceiros';return}
    var P={nome:'',slug:'',status:'rascunho',servicos:[],horarios:[],patrocinado:false,selo_verificado:false,destaque_ordem:0},LOC={uf:'SP'},K=[],E=[],M=[],A=[];
    var loads=novo?Promise.resolve():Promise.all([
      db.from('parceiros').select('*').eq('id',id).single(),
      db.from('parceiro_localizacao').select('*').eq('parceiro_id',id).maybeSingle(),
      db.from('parceiro_contatos').select('*').eq('parceiro_id',id).order('id'),
      db.from('parceiro_especialidades').select('especialidade_id').eq('parceiro_id',id),
      db.from('parceiro_midia').select('papel,ordem,midia(*)').eq('parceiro_id',id).order('ordem'),
      db.from('assinaturas').select('*,planos(nome)').eq('parceiro_id',id).order('inicio',{ascending:false})
    ]).then(function(r){P=ok(r[0]);LOC=ok(r[1])||{uf:'SP'};K=ok(r[2]);E=ok(r[3]).map(function(x){return x.especialidade_id});M=ok(r[4]);A=ok(r[5])||[]});
    return loads.then(function(){
      var ro=!can('editar');
      var kv=function(t){var c=K.filter(function(x){return x.tipo===t})[0];return c?c.valor:''};
      var f=function(label,name,val,attrs){return '<div class="fl"><label>'+label+'</label><input class="in" name="'+name+'" value="'+esc(val==null?'':val)+'" '+(attrs||'')+(ro?' disabled':'')+'></div>'};
      var visivel=P.status==='publicado'||(P.status==='agendado'&&P.agendado_para&&new Date(P.agendado_para)<=new Date());
      view.innerHTML=top(novo?'Novo parceiro':esc(P.nome),(novo?'':badge(P.status))+'<a class="btn btn-ghost btn-sm" href="#parceiros" style="margin-left:auto">← Parceiros</a>')+
      '<form class="ed" novalidate><div class="ed-main">'+
      '<section class="box"><h2>Identificação</h2><div class="form">'+
        '<div class="row">'+f('Nome do parceiro *','nome',P.nome,'required maxlength="120"')+f('Endereço da página (slug) *','slug',P.slug,'required pattern="[a-z0-9]+(-[a-z0-9]+)*"')+'</div>'+
        '<div class="row"><div class="fl"><label>Categoria principal *</label><select class="in" name="categoria_id"'+(ro?' disabled':'')+'><option value="">Escolha…</option>'+S.cats.map(function(c){return '<option value="'+c.id+'"'+(c.id===P.categoria_id?' selected':'')+'>'+esc(c.nome)+(c.ativa?'':' (inativa)')+'</option>'}).join('')+'</select></div>'+
        f('Resumo (aparece no cartão)','resumo',P.resumo,'maxlength="160" placeholder="Uma frase sobre o parceiro"')+'</div>'+
        '<div class="fl"><label>Especialidades</label><div class="checks" data-esps></div></div>'+
        '<div class="fl"><label>Descrição (aparece no perfil)</label><textarea class="in" name="descricao" rows="5"'+(ro?' disabled':'')+'>'+esc(P.descricao||'')+'</textarea></div>'+
        f('Serviços (separe por vírgula)','servicos',(P.servicos||[]).join(', '),'placeholder="Ex.: Consultas, Vacinação"')+
      '</div></section>'+
      '<section class="box"><h2>Contato</h2><div class="form"><div class="row">'+f('WhatsApp (com DDD)','c_whatsapp',kv('whatsapp'),'inputmode="tel" placeholder="16 99999-9999"')+f('Telefone','c_telefone',kv('telefone'),'inputmode="tel"')+'</div>'+
        '<div class="row">'+f('Instagram','c_instagram',kv('instagram'),'placeholder="@perfil"')+f('E-mail','c_email',kv('email'),'type="email"')+'</div>'+f('Site','c_site',kv('site'),'type="url" placeholder="https://"')+'</div></section>'+
      '<section class="box"><h2>Localização</h2><div class="form"><div class="row">'+f('CEP','cep',LOC.cep,'inputmode="numeric" placeholder="00000-000"')+f('Rua / avenida','logradouro',LOC.logradouro)+'</div>'+
        '<div class="row">'+f('Número','numero',LOC.numero)+f('Complemento','complemento',LOC.complemento)+'</div>'+
        '<div class="row">'+f('Bairro','bairro',LOC.bairro)+'<div class="row" style="gap:.6rem">'+f('Cidade *','cidade',LOC.cidade)+f('UF','uf',LOC.uf||'SP','maxlength="2" style="text-transform:uppercase"')+'</div></div>'+
        '<label class="check"><input type="checkbox" name="atende_domicilio"'+(LOC.atende_domicilio?' checked':'')+(ro?' disabled':'')+'> Atende a domicílio</label>'+
        '<div class="geo"><div class="row">'+f('Latitude','lat',LOC.lat,'inputmode="decimal"')+f('Longitude','lng',LOC.lng,'inputmode="decimal"')+'</div>'+(ro?'':'<button type="button" class="btn btn-car btn-sm" data-geo>'+ic('pin')+' Achar no mapa pelo endereço</button>')+
        '<div class="ed-map" data-map></div><p class="note">'+ic('pin')+' Clique no mapa para ajustar o ponto exato. Sem ponto, o parceiro aparece no Guia mas não no Mapa.</p></div></div></section>'+
      '<section class="box"><h2>Horários</h2><div data-horas class="horas"></div>'+(ro?'':'<button type="button" class="btn btn-ghost btn-sm" data-add-hora>+ Adicionar linha</button>')+'</section>'+
      '<section class="box"><h2>Fotos</h2>'+(novo?'<p class="note">Salve o parceiro primeiro para enviar fotos.</p>':'<div data-midia></div>')+'</section>'+
      '<section class="box"><h2>Notas internas</h2><textarea class="in" name="notas_internas" rows="3" placeholder="Só a equipe vê."'+(ro?' disabled':'')+'>'+esc(P.notas_internas||'')+'</textarea></section>'+
      '</div><aside class="ed-side">'+
      '<section class="box st-box"><h2>Publicação</h2><div class="st-now">'+badge(P.status)+'</div>'+
        (P.revisado_em?'<p class="note">Revisado em '+dt(P.revisado_em)+'</p>':'')+(P.publicado_em?'<p class="note">No ar desde '+dt(P.publicado_em)+'</p>':'')+
        (P.status==='recusado'&&P.motivo_recusa?'<p class="note warn">Motivo: '+esc(P.motivo_recusa)+'</p>':'')+
        '<ul class="ready" data-ready></ul><div class="acts" data-acts></div>'+
        (visivel&&P.slug?'<a class="btn btn-ghost btn-sm btn-block" target="_blank" href="../parceiro.html?p='+encodeURIComponent(P.slug)+'">Ver no site ↗</a>':'')+'</section>'+
      '<section class="box"><h2>Selo e destaque</h2>'+
        '<label class="check"><input type="checkbox" name="selo_verificado"'+(P.selo_verificado?' checked':'')+(can('publicar')?'':' disabled')+'> Selo de parceiro (dados conferidos)</label>'+
        '<label class="check"><input type="checkbox" name="patrocinado"'+(P.patrocinado?' checked':'')+(can('publicar')?'':' disabled')+'> Patrocinado (aparece identificado)</label>'+
        '<div class="fl"><label>Prioridade na categoria</label><input class="in" type="number" name="destaque_ordem" min="0" max="100" value="'+(P.destaque_ordem||0)+'"'+(can('publicar')?'':' disabled')+'></div>'+
        (can('publicar')?'':'<p class="note">Só admin ou editor alteram selo e destaque.</p>')+'</section>'+
      (novo?'':'<section class="box"><h2>Plano</h2><div data-ass></div></section>')+
      (novo||!can('admin')?'':'<section class="box"><h2>Zona de risco</h2><button type="button" class="btn btn-ghost btn-sm btn-block danger" data-del>Excluir parceiro</button></section>')+
      '</aside></form>';
      var form=$('form.ed',view);

      // slug automático
      var sl=form.slug,touched=!!P.slug;
      form.slug.addEventListener('input',function(){touched=true});
      form.nome.addEventListener('input',function(){if(!touched)sl.value=slugify(form.nome.value)});

      // especialidades conforme categoria
      function drawEsps(){var cid=+form.categoria_id.value,box=$('[data-esps]',form),list=S.esps.filter(function(e){return e.categoria_id===cid&&(e.ativa||E.indexOf(e.id)>-1)});
        box.innerHTML=list.length?list.map(function(e){return '<label class="pick"><input type="checkbox" value="'+e.id+'"'+(E.indexOf(e.id)>-1?' checked':'')+(ro?' disabled':'')+'><span>'+esc(e.nome)+'</span></label>'}).join(''):'<span class="note">'+(cid?'Nenhuma especialidade cadastrada para esta categoria (cadastre em Categorias).':'Escolha a categoria.')+'</span>';
        $$('input',box).forEach(function(i){i.addEventListener('change',function(){var v=+i.value;E=i.checked?E.concat([v]):E.filter(function(x){return x!==v})})});
      }
      form.categoria_id.addEventListener('change',function(){E=[];drawEsps();ready()});drawEsps();

      // horários
      var H=(P.horarios||[]).slice();
      function drawH(){$('[data-horas]',form).innerHTML=H.length?H.map(function(h,i){return '<div class="hora"><input class="in" data-h="'+i+'" data-k="dia" value="'+esc(h.dia)+'" placeholder="Ex.: Segunda a sexta"'+(ro?' disabled':'')+'><input class="in" data-h="'+i+'" data-k="horas" value="'+esc(h.horas)+'" placeholder="08h às 18h"'+(ro?' disabled':'')+'>'+(ro?'':'<button type="button" class="x" data-rm="'+i+'" aria-label="Remover">×</button>')+'</div>'}).join(''):'<p class="note">Sem horários informados.</p>';
        $$('[data-h]',form).forEach(function(i){i.addEventListener('input',function(){H[+i.getAttribute('data-h')][i.getAttribute('data-k')]=i.value})});
        $$('[data-rm]',form).forEach(function(b){b.addEventListener('click',function(){H.splice(+b.getAttribute('data-rm'),1);drawH()})});}
      var ah=$('[data-add-hora]',form);if(ah)ah.addEventListener('click',function(){H.push({dia:'',horas:''});drawH()});drawH();

      // mapa de ajuste
      var map,mk;
      if(window.L){map=window.L.map($('[data-map]',form),{scrollWheelZoom:false}).setView([LOC.lat||-21.7946,LOC.lng||-48.1756],LOC.lat?16:13);
        window.L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:19,attribution:'© OpenStreetMap'}).addTo(map);
        var setPt=function(lat,lng,fly){form.lat.value=(+lat).toFixed(6);form.lng.value=(+lng).toFixed(6);if(mk)mk.setLatLng([lat,lng]);else mk=window.L.marker([lat,lng]).addTo(map);if(fly)map.setView([lat,lng],17);ready()};
        if(LOC.lat!=null)setPt(LOC.lat,LOC.lng);
        if(!ro)map.on('click',function(e){setPt(e.latlng.lat,e.latlng.lng)});
        var gb=$('[data-geo]',form);if(gb)gb.addEventListener('click',function(){
          var q=[form.logradouro.value&&(form.logradouro.value+(form.numero.value?', '+form.numero.value:'')),form.bairro.value,form.cidade.value,form.uf.value,'Brasil'].filter(Boolean).join(', ');
          if(!form.cidade.value){toast('Preencha ao menos a cidade.','err');return}
          gb.disabled=true;fetch('https://nominatim.openstreetmap.org/search?format=json&limit=1&countrycodes=br&q='+encodeURIComponent(q),{headers:{'Accept-Language':'pt-BR'}}).then(function(r){return r.json()}).then(function(d){gb.disabled=false;if(d&&d[0])setPt(d[0].lat,d[0].lon,true);else toast('Endereço não encontrado. Clique no mapa para marcar.','err')}).catch(function(){gb.disabled=false;toast('Busca de endereço indisponível agora.','err')});
        });
        setTimeout(function(){map.invalidateSize()},200);
      }
      // CEP → endereço (ViaCEP)
      form.cep.addEventListener('blur',function(){var c=digits(form.cep.value);if(c.length!==8||ro)return;
        fetch('https://viacep.com.br/ws/'+c+'/json/').then(function(r){return r.json()}).then(function(d){if(d.erro)return;if(!form.logradouro.value)form.logradouro.value=d.logradouro||'';if(!form.bairro.value)form.bairro.value=d.bairro||'';if(!form.cidade.value)form.cidade.value=d.localidade||'';form.uf.value=d.uf||form.uf.value;ready()}).catch(function(){})});

      // prontidão para publicar
      function checks(){return [[!!form.nome.value.trim(),'Nome'],[!!form.categoria_id.value,'Categoria'],[!!form.cidade.value.trim(),'Cidade'],[!!(form.c_whatsapp.value.trim()||form.c_telefone.value.trim()),'WhatsApp ou telefone'],[!!form.descricao.value.trim()||!!form.resumo.value.trim(),'Resumo ou descrição'],[!!form.lat.value,'Ponto no mapa (opcional)',true]]}
      function ready(){var c=checks();$('[data-ready]',form).innerHTML=c.map(function(x){return '<li class="'+(x[0]?'ok':(x[2]?'opt':'no'))+'">'+(x[0]?'✓':'·')+' '+x[1]+'</li>'}).join('')}
      $$('input,select,textarea',form).forEach(function(i){i.addEventListener('input',ready)});ready();
      function pronto(){return checks().every(function(x){return x[0]||x[2]})}

      // ações de status
      var acts=[];
      if(can('editar')){acts.push(['salvar','Salvar',null,'btn-pet']);
        if(['rascunho','em_revisao','recusado','arquivado'].indexOf(P.status)>-1||novo)acts.push(['pendente','Enviar para revisão','pendente','btn-car']);}
      if(can('publicar')){
        if(P.status!=='publicado')acts.push(['publicado','Publicar agora','publicado','btn-ver']);
        if(['pendente','em_revisao','rascunho'].indexOf(P.status)>-1&&!novo)acts.push(['aprovado','Aprovar (sem publicar)','aprovado','btn-ghost']);
        acts.push(['agendado','Agendar publicação…','agendado','btn-ghost']);
        if(['publicado','agendado','aprovado'].indexOf(P.status)>-1)acts.push(['em_revisao','Tirar do ar para ajustes','em_revisao','btn-ghost']);
        if(['pendente','em_revisao'].indexOf(P.status)>-1)acts.push(['recusado','Recusar…','recusado','btn-ghost danger']);
        if(P.status!=='arquivado'&&!novo)acts.push(['arquivado','Arquivar','arquivado','btn-ghost']);
      }
      $('[data-acts]',form).innerHTML=acts.map(function(a){return '<button type="button" class="btn '+a[3]+' btn-sm btn-block" data-act="'+a[0]+'">'+a[1]+'</button>'}).join('')+(acts.length?'':'<p class="note">Seu papel é só de leitura.</p>');
      $$('[data-act]',form).forEach(function(b){b.addEventListener('click',function(){
        var a=b.getAttribute('data-act'),extra={};
        if(a==='publicado'||a==='aprovado'||a==='agendado'){if(!pronto()){toast('Complete os itens obrigatórios antes de publicar.','err');return}}
        if(a==='agendado'){var w=prompt('Publicar em (dd/mm/aaaa hh:mm):');if(!w)return;var m=w.match(/(\d{1,2})\/(\d{1,2})\/(\d{4})\s+(\d{1,2}):(\d{2})/);if(!m){toast('Use o formato dd/mm/aaaa hh:mm','err');return}extra.agendado_para=new Date(+m[3],+m[2]-1,+m[1],+m[4],+m[5]).toISOString()}
        if(a==='recusado'){var mo=prompt('Motivo da recusa (o comercial vê esta nota):');if(!mo)return;extra.motivo_recusa=mo}
        save(a==='salvar'?null:a,extra,b);
      })});

      function save(status,extra,btn){
        if(!form.nome.value.trim()||!form.slug.value.trim()){toast('Preencha nome e endereço da página.','err');return}
        if(!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(form.slug.value)){toast('O endereço da página usa só letras minúsculas, números e hífen.','err');return}
        btn.disabled=true;
        var row={nome:form.nome.value.trim(),slug:form.slug.value.trim(),categoria_id:form.categoria_id.value?+form.categoria_id.value:null,resumo:form.resumo.value.trim()||null,descricao:form.descricao.value.trim()||null,
          servicos:form.servicos.value.split(',').map(function(s){return s.trim()}).filter(Boolean),horarios:H.filter(function(h){return h.dia&&h.dia.trim()}),notas_internas:form.notas_internas.value.trim()||null};
        if(can('publicar')){row.selo_verificado=form.selo_verificado.checked;row.patrocinado=form.patrocinado.checked;row.destaque_ordem=+form.destaque_ordem.value||0}
        if(status)row.status=status;if(status&&status!=='recusado')row.motivo_recusa=null;
        Object.keys(extra).forEach(function(k){row[k]=extra[k]});
        var pid;
        var p1=novo?db.from('parceiros').insert(row).select('id').single():db.from('parceiros').update(row).eq('id',id).select('id').single();
        p1.then(function(r){pid=ok(r).id;
          var loc={parceiro_id:pid,cep:form.cep.value.trim()||null,logradouro:form.logradouro.value.trim()||null,numero:form.numero.value.trim()||null,complemento:form.complemento.value.trim()||null,bairro:form.bairro.value.trim()||null,cidade:form.cidade.value.trim(),uf:(form.uf.value||'SP').toUpperCase().slice(0,2),atende_domicilio:form.atende_domicilio.checked,lat:form.lat.value?+String(form.lat.value).replace(',','.'):null,lng:form.lng.value?+String(form.lng.value).replace(',','.'):null};
          var jobs=[];
          if(loc.cidade)jobs.push(db.from('parceiro_localizacao').upsert(loc));
          var cont=['whatsapp','telefone','instagram','email','site'].map(function(t){return {parceiro_id:pid,tipo:t,valor:form['c_'+t].value.trim(),principal:true}}).filter(function(c){return c.valor});
          jobs.push(db.from('parceiro_contatos').delete().eq('parceiro_id',pid).then(function(r){ok(r);return cont.length?db.from('parceiro_contatos').insert(cont):r}));
          jobs.push(db.from('parceiro_especialidades').delete().eq('parceiro_id',pid).then(function(r){ok(r);return E.length?db.from('parceiro_especialidades').insert(E.map(function(e){return {parceiro_id:pid,especialidade_id:e}})):r}));
          return Promise.all(jobs).then(function(rs){rs.forEach(ok)});
        }).then(function(){
          toast(status?'Status: '+STATUS[status][0]+'.':'Salvo.','ok');
          if(novo)location.hash='#parceiro/'+pid;else route();
        }).catch(function(e){btn.disabled=false;if(/duplicate key.*slug/i.test(e.message||''))e={message:'Já existe um parceiro com esse endereço de página (slug).'};fail(e)});
      }

      // fotos
      if(!novo)drawMidia();
      function drawMidia(){
        var box=$('[data-midia]',form);if(!box)return;
        var grp=function(papel,titulo,multi){var it=M.filter(function(m){return m.papel===papel});
          return '<div class="mgrp"><b>'+titulo+'</b><div class="mlist">'+it.map(function(m){return '<figure><img src="'+esc(midia(m.midia.caminho))+'" alt=""><figcaption>'+(m.midia.autorizacao_uso?'<span class="mini ver">autorizada</span>':'<span class="mini dam">sem autorização: não aparece no site</span>')+(ro?'':'<button type="button" class="x" data-mdel="'+m.midia.id+'" aria-label="Remover">×</button>')+'</figcaption></figure>'}).join('')+
          ((multi||!it.length)&&!ro?'<label class="mup"><input type="file" accept="image/jpeg,image/png,image/webp" data-up="'+papel+'"'+(multi?' multiple':'')+'><span>'+ic('pata')+' Enviar</span></label>':'')+'</div></div>'};
        box.innerHTML=(ro?'':'<label class="check auth-check"><input type="checkbox" data-autoriza> Tenho autorização do parceiro para usar estas imagens (obrigatório para aparecerem no site).</label>')+grp('capa','Capa')+grp('logo','Logo')+grp('galeria','Galeria',true)+'<p class="note">JPG, PNG ou WebP até 5 MB. Prefira fotos horizontais para a capa.</p>';
        $$('[data-up]',box).forEach(function(inp){inp.addEventListener('change',function(){
          var aut=$('[data-autoriza]',box).checked,papel=inp.getAttribute('data-up'),files=Array.prototype.slice.call(inp.files);
          if(!aut&&!confirm('Sem autorização de uso, a imagem fica só no painel e não aparece no site. Enviar mesmo assim?'))return;
          inp.disabled=true;
          Promise.all(files.map(function(file,i){
            if(file.size>5242880)throw new Error('Arquivo acima de 5 MB: '+file.name);
            var ext=(file.name.split('.').pop()||'jpg').toLowerCase().replace(/[^a-z0-9]/g,''),path=id+'/'+papel+'-'+Date.now()+'-'+i+'.'+ext;
            return db.storage.from('midia').upload(path,file,{contentType:file.type,upsert:false}).then(function(r){ok(r);
              return db.from('midia').insert({caminho:path,alt:P.nome,autorizacao_uso:aut,autorizacao_nota:aut?'Confirmada no painel por '+S.me.nome:null,enviado_por:S.user.id}).select('*').single()})
            .then(function(r){var m=ok(r);return db.from('parceiro_midia').insert({parceiro_id:id,midia_id:m.id,papel:papel,ordem:M.length+i}).then(function(x){ok(x);M.push({papel:papel,ordem:M.length,midia:m})})});
          })).then(function(){toast('Foto enviada.','ok');drawMidia()}).catch(function(e){inp.disabled=false;fail(e)});
        })});
        $$('[data-mdel]',box).forEach(function(b){b.addEventListener('click',function(){
          var mid=b.getAttribute('data-mdel'),m=M.filter(function(x){return x.midia.id===mid})[0];if(!m||!confirm('Remover esta foto?'))return;
          db.storage.from('midia').remove([m.midia.caminho]).then(function(){return db.from('midia').delete().eq('id',mid)}).then(function(r){ok(r);M=M.filter(function(x){return x!==m});drawMidia()}).catch(fail);
        })});
      }

      // assinaturas
      var ab=$('[data-ass]',form);
      if(ab){
        ab.innerHTML=(A.length?'<ul class="ass">'+A.map(function(a){return '<li><b>'+esc(a.planos&&a.planos.nome||'Plano')+'</b> <span class="mini">'+esc(a.status)+'</span><br><span class="note">'+dia(a.inicio)+' → '+(a.fim?dia(a.fim):'sem fim')+(a.valor!=null?' · R$ '+(+a.valor).toFixed(2).replace('.',','):'')+'</span></li>'}).join('')+'</ul>':'<p class="note">Nenhum plano registrado.</p>')+
          (can('comercial')?'<details class="add-ass"><summary>+ Registrar plano</summary><div class="form"><div class="fl"><label>Plano</label><select class="in" data-a="plano_id">'+S.planos.map(function(p){return '<option value="'+p.id+'">'+esc(p.nome)+'</option>'}).join('')+'</select></div><div class="row"><div class="fl"><label>Início</label><input class="in" type="date" data-a="inicio"></div><div class="fl"><label>Fim</label><input class="in" type="date" data-a="fim"></div></div><div class="fl"><label>Valor mensal combinado (R$)</label><input class="in" inputmode="decimal" data-a="valor"></div><button type="button" class="btn btn-pet btn-sm" data-add-ass>Registrar</button></div></details>':'');
        var aa=$('[data-add-ass]',ab);if(aa)aa.addEventListener('click',function(){
          var g=function(k){return $('[data-a='+k+']',ab).value};
          db.from('assinaturas').insert({parceiro_id:id,plano_id:+g('plano_id'),inicio:g('inicio')||undefined,fim:g('fim')||null,valor:g('valor')?+g('valor').replace(',','.'):null}).then(function(r){ok(r);toast('Plano registrado.','ok');route()}).catch(fail);
        });
      }
      var del=$('[data-del]',form);if(del)del.addEventListener('click',function(){if(prompt('Para excluir de vez, digite EXCLUIR. (Prefira Arquivar.)')!=='EXCLUIR')return;db.from('parceiros').delete().eq('id',id).then(function(r){ok(r);toast('Parceiro excluído.','ok');location.hash='#parceiros'}).catch(fail)});
    });
  }

  /* ---------------- leads (CRM) ---------------- */
  function leads(){
    return db.from('leads').select('*').order('criado_em',{ascending:false}).limit(500).then(function(r){
      var rows=ok(r),edit=can('comercial');
      view.innerHTML=top('Leads','<span class="chip chip-dam">'+rows.length+' no total</span>')+
        (rows.length?'':'<div class="box empty"><b style="color:var(--pet)">Nenhum lead ainda.</b><span>Cada envio do formulário “Anuncie” aparece aqui automaticamente.</span></div>')+
        '<div class="kanban">'+Object.keys(LEAD).map(function(s){var it=rows.filter(function(l){return l.status===s});
          return '<div class="kcol"><h3>'+LEAD[s]+' <span>'+it.length+'</span></h3>'+it.map(function(l){
            return '<article class="lead" data-id="'+l.id+'"><b>'+esc(l.empresa)+'</b><span>'+esc(l.nome)+(l.cidade?' · '+esc(l.cidade):'')+'</span>'+
              (l.categoria?'<span class="mini">'+esc(l.categoria)+'</span> ':'')+(l.plano_interesse?'<span class="mini dam">'+esc(l.plano_interesse)+'</span>':'')+
              (l.mensagem?'<p>'+esc(l.mensagem)+'</p>':'')+
              '<a class="wa" target="_blank" rel="noopener" href="https://wa.me/'+(digits(l.whatsapp).length<=11?'55':'')+digits(l.whatsapp)+'">'+esc(l.whatsapp)+'</a><small>'+dt(l.criado_em)+'</small>'+
              (edit?'<select class="in" data-st>'+Object.keys(LEAD).map(function(k){return '<option value="'+k+'"'+(k===l.status?' selected':'')+'>'+LEAD[k]+'</option>'}).join('')+'</select><textarea class="in" data-notas rows="2" placeholder="Notas">'+esc(l.notas||'')+'</textarea>'+
                (l.parceiro_id?'<a class="btn btn-ghost btn-sm" href="#parceiro/'+l.parceiro_id+'">Abrir perfil</a>':(can('editar')?'<button type="button" class="btn btn-car btn-sm" data-conv>Criar perfil a partir do lead</button>':'')):'')+'</article>'}).join('')+'</div>'}).join('')+'</div>';
      $$('.lead',view).forEach(function(card){
        var id=card.getAttribute('data-id'),l=rows.filter(function(x){return x.id===id})[0];
        var st=$('[data-st]',card);if(st)st.addEventListener('change',function(){db.from('leads').update({status:st.value}).eq('id',id).then(function(r){ok(r);toast('Lead atualizado.','ok');route()}).catch(fail)});
        var nt=$('[data-notas]',card);if(nt)nt.addEventListener('change',function(){db.from('leads').update({notas:nt.value}).eq('id',id).then(function(r){ok(r);toast('Notas salvas.','ok')}).catch(fail)});
        var cv=$('[data-conv]',card);if(cv)cv.addEventListener('click',function(){
          var cat=S.cats.filter(function(c){return c.nome===l.categoria})[0],slug=slugify(l.empresa)+'-'+Math.random().toString(36).slice(2,5);
          db.from('parceiros').insert({nome:l.empresa,slug:slug,categoria_id:cat?cat.id:null,notas_internas:'Criado a partir do lead de '+l.nome+(l.mensagem?': '+l.mensagem:'')}).select('id').single().then(function(r){var pid=ok(r).id;
            return Promise.all([db.from('parceiro_contatos').insert({parceiro_id:pid,tipo:'whatsapp',valor:l.whatsapp,principal:true}),l.cidade?db.from('parceiro_localizacao').insert({parceiro_id:pid,cidade:l.cidade}):null,db.from('leads').update({parceiro_id:pid,status:l.status==='novo'?'em_conversa':l.status}).eq('id',id)]).then(function(){location.hash='#parceiro/'+pid})}).catch(fail);
        });
      });
    });
  }

  /* ---------------- categorias ---------------- */
  var CORES=[['#15568C','Azul escuro'],['#50AEEB','Azul claro'],['#1E6AAB','Azul médio'],['#E84393','Rosa'],['#C9307A','Rosa escuro'],['#2E9E6B','Verde']];
  function categorias(){
    return loadBase().then(function(){
      var ed=can('publicar');
      view.innerHTML=top('Categorias e especialidades','<span class="chip">lista inicial em validação com a equipe</span>')+
        '<div class="cats-adm">'+S.cats.map(function(c){var es=S.esps.filter(function(e){return e.categoria_id===c.id});
          return '<section class="box" data-cat="'+c.id+'"><div class="box-h"><div class="ch"><span class="tile" style="--c:'+c.cor+'">'+ic(c.icone)+'</span><div><h2>'+esc(c.nome)+'</h2><span class="note">'+(c.ativa?'ativa':'inativa')+' · ordem '+c.ordem+'</span></div></div>'+
          (ed?'<button type="button" class="btn btn-ghost btn-sm" data-tog>'+(c.ativa?'Desativar':'Ativar')+'</button>':'')+'</div>'+
          '<div class="esps">'+(es.length?es.map(function(e){return '<span class="mini'+(e.ativa?'':' off')+'">'+esc(e.nome)+(ed?' <button type="button" class="x" data-etog="'+e.id+'" title="'+(e.ativa?'Desativar':'Ativar')+'">'+(e.ativa?'×':'↺')+'</button>':'')+'</span>'}).join(''):'<span class="note">Sem especialidades.</span>')+'</div>'+
          (ed?'<div class="inline-add"><input class="in" placeholder="Nova especialidade" data-enova><button type="button" class="btn btn-car btn-sm" data-eadd>Adicionar</button></div>':'')+'</section>'}).join('')+'</div>'+
        (ed?'<section class="box"><h2>Nova categoria</h2><div class="form"><div class="row"><div class="fl"><label>Nome</label><input class="in" data-n="nome"></div><div class="fl"><label>Ícone</label><select class="in" data-n="icone">'+Object.keys(I).map(function(k){return '<option>'+k+'</option>'}).join('')+'</select></div></div><div class="row"><div class="fl"><label>Cor</label><select class="in" data-n="cor">'+CORES.map(function(c){return '<option value="'+c[0]+'">'+c[1]+'</option>'}).join('')+'</select></div><div class="fl"><label>Ordem</label><input class="in" type="number" data-n="ordem" value="'+(S.cats.length+1)+'"></div></div><button type="button" class="btn btn-pet btn-sm" data-cadd>Criar categoria</button></div></section>':'');
      $$('[data-cat]',view).forEach(function(box){var cid=+box.getAttribute('data-cat'),c=S.cats.filter(function(x){return x.id===cid})[0];
        var t=$('[data-tog]',box);if(t)t.addEventListener('click',function(){db.from('categorias').update({ativa:!c.ativa}).eq('id',cid).then(function(r){ok(r);route()}).catch(fail)});
        var a=$('[data-eadd]',box);if(a)a.addEventListener('click',function(){var n=$('[data-enova]',box).value.trim();if(!n)return;db.from('especialidades').insert({categoria_id:cid,nome:n,slug:slugify(n)}).then(function(r){ok(r);route()}).catch(fail)});
        $$('[data-etog]',box).forEach(function(b){b.addEventListener('click',function(){var eid=+b.getAttribute('data-etog'),e=S.esps.filter(function(x){return x.id===eid})[0];db.from('especialidades').update({ativa:!e.ativa}).eq('id',eid).then(function(r){ok(r);route()}).catch(fail)})});
      });
      var ca=$('[data-cadd]',view);if(ca)ca.addEventListener('click',function(){var g=function(k){return $('[data-n='+k+']',view).value};if(!g('nome').trim())return;
        db.from('categorias').insert({nome:g('nome').trim(),slug:slugify(g('nome')),icone:g('icone'),cor:g('cor'),ordem:+g('ordem')||0}).then(function(r){ok(r);toast('Categoria criada.','ok');route()}).catch(fail)});
    });
  }

  /* ---------------- planos ---------------- */
  function planos(){
    return loadBase().then(function(){
      var ed=can('admin');
      view.innerHTML=top('Planos','<span class="chip">preços e benefícios finais a confirmar com a Paula</span>')+'<div class="plans-adm">'+S.planos.map(function(p){
        return '<section class="box" data-pl="'+p.id+'"><div class="box-h"><h2>'+esc(p.nome)+'</h2><span class="mini">nível '+p.nivel+'</span></div><div class="form">'+
        '<div class="fl"><label>Descrição</label><input class="in" data-k="descricao" value="'+esc(p.descricao||'')+'"'+(ed?'':' disabled')+'></div>'+
        '<div class="fl"><label>Preço mensal (R$) · vazio = a confirmar</label><input class="in" data-k="preco_mensal" inputmode="decimal" value="'+(p.preco_mensal==null?'':String(p.preco_mensal).replace('.',','))+'"'+(ed?'':' disabled')+'></div>'+
        '<div class="fl"><label>Benefícios (um por linha)</label><textarea class="in" rows="5" data-k="beneficios"'+(ed?'':' disabled')+'>'+esc((p.beneficios||[]).join('\n'))+'</textarea></div>'+
        '<label class="check"><input type="checkbox" data-k="ativo"'+(p.ativo?' checked':'')+(ed?'':' disabled')+'> Ativo</label>'+
        (ed?'<button type="button" class="btn btn-pet btn-sm" data-save>Salvar plano</button>':'')+'</div></section>'}).join('')+'</div>'+
        '<p class="note">'+ic('coleira')+' Os preços aqui são internos. A página Anuncie continua mostrando “a confirmar” até a tabela ser aprovada.</p>';
      $$('[data-pl]',view).forEach(function(box){var s=$('[data-save]',box);if(!s)return;s.addEventListener('click',function(){
        var g=function(k){return $('[data-k='+k+']',box)},pr=g('preco_mensal').value.trim();
        db.from('planos').update({descricao:g('descricao').value.trim(),preco_mensal:pr?+pr.replace(/\./g,'').replace(',','.'):null,beneficios:g('beneficios').value.split('\n').map(function(x){return x.trim()}).filter(Boolean),ativo:g('ativo').checked}).eq('id',+box.getAttribute('data-pl')).then(function(r){ok(r);toast('Plano salvo.','ok')}).catch(fail);
      })});
    });
  }

  /* ---------------- equipe ---------------- */
  function equipe(){
    return db.from('equipe').select('*').order('criado_em').then(function(r){
      var rows=ok(r),ed=can('admin');
      view.innerHTML=top('Equipe')+'<div class="boxes"><section class="box"><h2>Quem acessa o painel</h2><div class="tbl"><table><thead><tr><th>Nome</th><th>E-mail</th><th>Papel</th><th>Ativo</th></tr></thead><tbody>'+rows.map(function(m){
        return '<tr data-u="'+m.user_id+'"><td><b>'+esc(m.nome)+'</b></td><td>'+esc(m.email||'—')+'</td><td>'+(ed&&m.user_id!==S.user.id?'<select class="in" data-p>'+Object.keys(PAPEL).map(function(p){return '<option value="'+p+'"'+(p===m.papel?' selected':'')+'>'+p+'</option>'}).join('')+'</select>':esc(m.papel))+'</td><td>'+(ed&&m.user_id!==S.user.id?'<input type="checkbox" data-a'+(m.ativo?' checked':'')+'>':(m.ativo?'sim':'não'))+'</td></tr>'}).join('')+'</tbody></table></div></section>'+
        '<section class="box"><h2>Papéis</h2><ul class="papeis">'+Object.keys(PAPEL).map(function(p){return '<li>'+esc(PAPEL[p])+'</li>'}).join('')+'</ul>'+
        (ed?'<h3 style="margin-top:1.2rem">Dar acesso a alguém</h3><p class="note">1) A pessoa cria a conta na tela de entrada do painel. 2) Você informa o e-mail dela aqui.</p><div class="form"><div class="fl"><label>E-mail</label><input class="in" type="email" data-ne></div><div class="row"><div class="fl"><label>Nome</label><input class="in" data-nn></div><div class="fl"><label>Papel</label><select class="in" data-np>'+Object.keys(PAPEL).map(function(p){return '<option>'+p+'</option>'}).join('')+'</select></div></div><button type="button" class="btn btn-pet btn-sm" data-dar>Liberar acesso</button></div>':'')+'</section></div>';
      $$('tr[data-u]',view).forEach(function(tr){var u=tr.getAttribute('data-u');
        var p=$('[data-p]',tr);if(p)p.addEventListener('change',function(){db.from('equipe').update({papel:p.value}).eq('user_id',u).then(function(r){ok(r);toast('Papel atualizado.','ok')}).catch(fail)});
        var a=$('[data-a]',tr);if(a)a.addEventListener('change',function(){db.from('equipe').update({ativo:a.checked}).eq('user_id',u).then(function(r){ok(r);toast(a.checked?'Acesso reativado.':'Acesso suspenso.','ok')}).catch(fail)});
      });
      var d=$('[data-dar]',view);if(d)d.addEventListener('click',function(){db.rpc('definir_papel',{p_email:$('[data-ne]',view).value,p_papel:$('[data-np]',view).value,p_nome:$('[data-nn]',view).value}).then(function(r){ok(r);toast('Acesso liberado.','ok');route()}).catch(fail)});
    });
  }

  /* ---------------- lista de espera ---------------- */
  function avisos(){
    return db.from('avisos').select('*').order('criado_em',{ascending:false}).limit(1000).then(function(r){
      var rows=ok(r);
      view.innerHTML=top('Lista de espera','<button type="button" class="btn btn-ghost btn-sm" data-csv style="margin-left:auto">Baixar planilha (CSV)</button>')+
        '<section class="box">'+(rows.length?'<div class="tbl"><table><thead><tr><th>Área</th><th>Nome</th><th>Contato</th><th>Quando</th></tr></thead><tbody>'+rows.map(function(a){return '<tr><td><span class="mini">'+esc(a.area)+'</span></td><td>'+esc(a.nome||'—')+'</td><td>'+esc(a.contato)+'</td><td>'+dt(a.criado_em)+'</td></tr>'}).join('')+'</tbody></table></div>':'<div class="empty"><b style="color:var(--pet)">Ninguém na lista ainda.</b><span>Os pedidos de aviso das páginas “em breve” e do login aparecem aqui.</span></div>')+'</section>';
      $('[data-csv]',view).addEventListener('click',function(){
        var csv='area;nome;contato;criado_em\n'+rows.map(function(a){return [a.area,a.nome||'',a.contato,a.criado_em].map(function(v){return '"'+String(v).replace(/"/g,'""')+'"'}).join(';')}).join('\n');
        var b=new Blob(['﻿'+csv],{type:'text/csv;charset=utf-8'}),u=URL.createObjectURL(b),a=document.createElement('a');a.href=u;a.download='dicanimal-lista-de-espera.csv';a.click();URL.revokeObjectURL(u);
      });
    });
  }

  /* ---------------- auditoria ---------------- */
  function auditoria(){
    if(!can('admin')){view.innerHTML=top('Auditoria')+'<div class="box empty">Só admin vê a auditoria.</div>';return}
    return Promise.all([db.from('auditoria').select('*').order('criado_em',{ascending:false}).limit(150),db.from('equipe').select('user_id,nome')]).then(function(r){
      var rows=ok(r[0]),eq={};ok(r[1]).forEach(function(m){eq[m.user_id]=m.nome});
      var nome=function(a){var d=a.depois||a.antes||{};return d.nome||d.empresa||d.valor||d.cidade||''};
      view.innerHTML=top('Auditoria','<span class="chip">últimas 150 ações</span>')+'<section class="box"><div class="tbl"><table><thead><tr><th>Quando</th><th>Quem</th><th>O quê</th><th>Registro</th></tr></thead><tbody>'+rows.map(function(a){
        var ch='';if(a.acao==='update'&&a.antes&&a.depois){var k=Object.keys(a.depois).filter(function(k){return k!=='atualizado_em'&&JSON.stringify(a.antes[k])!==JSON.stringify(a.depois[k])});ch=k.slice(0,4).join(', ')}
        return '<tr><td>'+dt(a.criado_em)+'</td><td>'+esc(eq[a.user_id]||(a.user_id?'conta '+a.user_id.slice(0,6):'site público'))+'</td><td><span class="mini">'+esc(a.tabela)+'</span> '+esc({insert:'criou',update:'alterou',delete:'apagou'}[a.acao]||a.acao)+(ch?' <span class="note">('+esc(ch)+')</span>':'')+'</td><td>'+esc(nome(a))+'</td></tr>'}).join('')+'</tbody></table></div></section>';
    });
  }


  /* ================= MODERAÇÃO: tudo que o público envia ================= */
  var TIPO={adocao:['Animal para adoção','coracao','#E84393',true],interesse:['Interesse em adotar','social','#C9307A',false],protetor:['Protetor ou ONG','casa','#2E9E6B',true],historia:['História de adoção','revista','#1E6AAB',true],
    perdido:['Animal perdido','pin','#C98A00',true],achado:['Animal encontrado','focinho','#50AEEB',true],texto:['Texto para a Revista','revista','#15568C',false],pauta:['Sugestão de pauta','estrela','#1E6AAB',false],
    indicacao:['Indicação para o Guia','pin','#15568C',false],evento:['Feira ou evento','desperta','#2E9E6B',true]};
  var EST={pendente:['Pendente','#C98A00'],em_analise:['Em análise','#1E6AAB'],publicado:['Publicado','#2E9E6B'],recusado:['Recusado','#C9307A'],encerrado:['Encerrado','#4B6276'],arquivado:['Arquivado','#8a96a3']};
  var CAMPO={especie:'Espécie',porte:'Porte',sexo:'Sexo',idade:'Idade',cidade:'Cidade',uf:'UF',bairro:'Bairro',data_ref:'Data'};
  var VAL={cao:'Cão',gato:'Gato',outro:'Outro',pequeno:'Pequeno',medio:'Médio',grande:'Grande',macho:'Macho',femea:'Fêmea',nao_sei:'Não sei'};
  function ebadge(st){var s=EST[st]||[st,'#4B6276'];return '<span class="st-badge" style="--c:'+s[1]+'">'+s[0]+'</span>'}
  function foto(path){return C.supabaseUrl+'/storage/v1/object/public/envios/'+String(path).split('/').map(encodeURIComponent).join('/')}
  function moderacao(arg){
    var st={tipo:'',status:'pendente'};if(arg&&TIPO[arg])st.tipo=arg;else if(arg&&EST[arg])st.status=arg;
    view.innerHTML=top('Moderação','<span class="chip chip-dam">nada do público vai ao ar sem revisão</span>')+
      '<div class="box"><div class="filters"><select class="in" data-f="tipo"><option value="">Todos os tipos</option>'+Object.keys(TIPO).map(function(k){return '<option value="'+k+'"'+(k===st.tipo?' selected':'')+'>'+TIPO[k][0]+'</option>'}).join('')+'</select>'+
      '<select class="in" data-f="status"><option value="">Todos os status</option>'+Object.keys(EST).map(function(k){return '<option value="'+k+'"'+(k===st.status?' selected':'')+'>'+EST[k][0]+'</option>'}).join('')+'</select></div><div data-list></div></div>'+
      '<p class="note">'+ic('coracao')+' Regras: nenhuma venda de animais; nada de imagens de sofrimento; contato só aparece no site se a pessoa autorizou; perdidos e achados saem do ar sozinhos em 60 dias.</p>';
    var list=$('[data-list]',view);
    function load(){
      var q=db.from('envios').select('id,tipo,status,titulo,cidade,uf,nome,criado_em,fotos').order('criado_em',{ascending:false}).limit(300);
      if(st.tipo)q=q.eq('tipo',st.tipo);if(st.status)q=q.eq('status',st.status);
      return q.then(function(r){var rows=ok(r);
        if(!rows.length){list.innerHTML='<div class="empty"><b style="color:var(--pet)">Nada aqui.</b><span>Os envios do site (adoção, perdidos e achados, protetores, textos, pautas, indicações e eventos) chegam nesta fila.</span></div>';return}
        list.innerHTML='<div class="tbl"><table><thead><tr><th>Envio</th><th>Tipo</th><th>Cidade</th><th>Status</th><th>Recebido</th></tr></thead><tbody>'+rows.map(function(e){var t=TIPO[e.tipo]||[e.tipo];
          return '<tr data-href="#envio/'+e.id+'"><td><b>'+esc(e.titulo)+'</b>'+(e.fotos&&e.fotos.length?' <span class="mini">'+e.fotos.length+' foto(s)</span>':'')+'<br><span class="note">por '+esc(e.nome)+'</span></td><td><span class="mini" style="--c:'+t[2]+'">'+esc(t[0])+'</span></td><td>'+esc([e.cidade,e.uf].filter(Boolean).join('/')||'—')+'</td><td>'+ebadge(e.status)+'</td><td>'+dt(e.criado_em)+'</td></tr>'}).join('')+'</tbody></table></div>';
        $$('tr[data-href]',list).forEach(function(tr){tr.addEventListener('click',function(){location.hash=tr.getAttribute('data-href')})});
      });
    }
    $$('[data-f]',view).forEach(function(el){el.addEventListener('change',function(){st[el.getAttribute('data-f')]=el.value;load().catch(fail)})});
    return load();
  }
  function envio(id){
    return db.from('envios').select('*').eq('id',id).single().then(function(r){
      var e=ok(r),t=TIPO[e.tipo]||[e.tipo,'pata','#15568C',false],ed=can('editar'),pub=can('publicar');
      var ref=e.ref_id?db.from('envios').select('id,titulo,tipo').eq('id',e.ref_id).maybeSingle():Promise.resolve({data:null});
      return ref.then(function(rr){var R=rr.data;
      var campos=Object.keys(CAMPO).filter(function(k){return e[k]}).map(function(k){return '<div><span>'+CAMPO[k]+'</span><b>'+esc(VAL[e[k]]||(k==='data_ref'?dia(e[k]):e[k]))+'</b></div>'}).join('')+
        Object.keys(e.dados||{}).map(function(k){var v=e.dados[k];if(v===''||v==null)return '';return '<div><span>'+esc(k.replace(/_/g,' '))+'</span><b>'+esc(Array.isArray(v)?v.join(', '):(v===true?'sim':v===false?'não':v))+'</b></div>'}).join('');
      view.innerHTML=top(esc(t[0]),ebadge(e.status)+'<a class="btn btn-ghost btn-sm" href="#moderacao" style="margin-left:auto">← Moderação</a>')+
      '<div class="ed"><div class="ed-main">'+
        '<section class="box"><h2>Conteúdo enviado</h2><div class="form">'+
          '<div class="fl"><label>Título (pode corrigir antes de publicar)</label><input class="in" data-k="titulo" value="'+esc(e.titulo)+'"'+(ed?'':' disabled')+'></div>'+
          '<div class="fl"><label>Texto</label><textarea class="in" rows="8" data-k="texto"'+(ed?'':' disabled')+'>'+esc(e.texto||'')+'</textarea></div>'+
          '<div class="row"><div class="fl"><label>Cidade</label><input class="in" data-k="cidade" value="'+esc(e.cidade||'')+'"'+(ed?'':' disabled')+'></div><div class="fl"><label>UF</label><input class="in" data-k="uf" maxlength="2" value="'+esc(e.uf||'')+'"'+(ed?'':' disabled')+'></div></div>'+
          (campos?'<div class="kv">'+campos+'</div>':'')+
          (R?'<p class="note">Referente a: <a href="#envio/'+R.id+'">'+esc(R.titulo)+'</a></p>':'')+
          (e.fotos.length?'<div class="mlist">'+e.fotos.map(function(f){return '<figure><a href="'+esc(foto(f))+'" target="_blank" rel="noopener"><img src="'+esc(foto(f))+'" alt=""></a></figure>'}).join('')+'</div>':'<p class="note">Sem fotos.</p>')+
        '</div></section>'+
        '<section class="box"><h2>Anotações da equipe</h2><textarea class="in" rows="3" data-k="notas_equipe"'+(ed?'':' disabled')+'>'+esc(e.notas_equipe||'')+'</textarea></section>'+
      '</div><aside class="ed-side">'+
        '<section class="box"><h2>Quem enviou</h2><p><b>'+esc(e.nome)+'</b><br>'+esc(e.contato)+'</p><p class="note">'+(e.contato_publico?'Autorizou mostrar o contato no site.':'NÃO autorizou mostrar o contato no site. A equipe faz a ponte.')+'</p><p class="note">Recebido em '+dt(e.criado_em)+(e.publicado_em?'<br>Publicado em '+dt(e.publicado_em):'')+(e.expira_em?'<br>Sai do ar em '+dt(e.expira_em):'')+'</p></section>'+
        (ed?'<section class="box"><h2>Decisão</h2><div class="acts-col">'+
          (t[3]&&pub?'<button type="button" class="btn btn-ver btn-block" data-st="publicado">Aprovar e publicar</button>':'')+
          (!t[3]?'<button type="button" class="btn btn-pet btn-block" data-st="em_analise">Marcar em análise</button>':'')+
          (e.tipo==='texto'&&pub?'<button type="button" class="btn btn-car btn-block" data-mat>Criar matéria a partir do texto</button>':'')+
          (e.tipo==='pauta'&&pub?'<button type="button" class="btn btn-car btn-block" data-mat>Criar rascunho de matéria</button>':'')+
          (e.tipo==='indicacao'?'<button type="button" class="btn btn-car btn-block" data-parc>Criar parceiro em rascunho</button>':'')+
          '<button type="button" class="btn btn-ghost btn-block" data-st="encerrado">'+({adocao:'Encerrar (adotado)',perdido:'Encerrar (reencontrado)',achado:'Encerrar (tutor achado)'}[e.tipo]||'Encerrar')+'</button>'+
          '<button type="button" class="btn btn-ghost btn-block" data-st="recusado">Recusar</button>'+
          '<button type="button" class="btn btn-ghost btn-block" data-save>Salvar correções</button>'+
          (can('admin')?'<button type="button" class="btn btn-ghost btn-block" data-del>Excluir de vez</button>':'')+
        '</div><p class="note">Ao publicar, aparece na página pública da frente. Recusas não avisam a pessoa automaticamente: responda pelo contato dela.</p></section>':'')+
      '</aside></div>';
      function patch(extra){var g=function(k){var el=$('[data-k='+k+']',view);return el?el.value.trim():null};
        var d={titulo:g('titulo'),texto:g('texto')||null,cidade:g('cidade')||null,uf:(g('uf')||'').toUpperCase()||null,notas_equipe:g('notas_equipe')||null};
        Object.keys(extra||{}).forEach(function(k){d[k]=extra[k]});return db.from('envios').update(d).eq('id',id).then(ok)}
      $$('[data-st]',view).forEach(function(b){b.addEventListener('click',function(){
        var s=b.getAttribute('data-st'),ex={status:s};
        if(s==='recusado'){var m=prompt('Motivo da recusa (fica só no painel):');if(m===null)return;ex.motivo_recusa=m}
        if(s==='publicado'&&e.tipo==='adocao'&&!confirm('Confirma que não há venda, as fotos não mostram sofrimento e os dados conferem?'))return;
        patch(ex).then(function(){toast('Status: '+EST[s][0]+'.','ok');route()}).catch(fail)})});
      var sv=$('[data-save]',view);if(sv)sv.addEventListener('click',function(){patch().then(function(){toast('Correções salvas.','ok')}).catch(fail)});
      var dl=$('[data-del]',view);if(dl)dl.addEventListener('click',function(){if(prompt('Para excluir de vez, digite EXCLUIR.')!=='EXCLUIR')return;
        (e.fotos.length?db.storage.from('envios').remove(e.fotos):Promise.resolve()).then(function(){return db.from('envios').delete().eq('id',id)}).then(function(r){ok(r);toast('Envio excluído.','ok');location.hash='#moderacao'}).catch(fail)});
      var mt=$('[data-mat]',view);if(mt)mt.addEventListener('click',function(){
        db.from('materias').insert({titulo:e.titulo.slice(0,160),slug:slugify(e.titulo)+'-'+Math.random().toString(36).slice(2,5),corpo:e.texto,autor_nome:e.tipo==='texto'?e.nome:null,envio_id:e.id,status:'rascunho'}).select('id').single()
          .then(function(x){var mid=ok(x).id;return patch({status:'em_analise'}).then(function(){location.hash='#materia/'+mid})}).catch(fail)});
      var pc=$('[data-parc]',view);if(pc)pc.addEventListener('click',function(){
        db.from('parceiros').insert({nome:e.titulo.slice(0,120),slug:slugify(e.titulo)+'-'+Math.random().toString(36).slice(2,5),notas_internas:'Indicação do público ('+e.nome+'): '+(e.texto||'')}).select('id').single()
          .then(function(x){var pid=ok(x).id;return (e.cidade?db.from('parceiro_localizacao').insert({parceiro_id:pid,cidade:e.cidade,uf:e.uf||'SP'}):Promise.resolve()).then(function(){return patch({status:'encerrado'})}).then(function(){location.hash='#parceiro/'+pid})}).catch(fail)});
      });
    });
  }

  /* ================= REVISTA ================= */
  function rcats(){return db.from('revista_categorias').select('*').order('ordem').then(ok)}
  function materias(){
    return Promise.all([db.from('materias').select('id,titulo,status,destaque,categoria_id,autor_nome,atualizado_em').order('atualizado_em',{ascending:false}).limit(300),rcats()]).then(function(r){
      var rows=ok(r[0]),cats=r[1],cn=function(id){var c=cats.filter(function(x){return x.id===id})[0];return c?c.nome:'—'};
      view.innerHTML=top('Revista',can('editar')?'<a class="btn btn-dam btn-sm" href="#materia/novo" style="margin-left:auto">+ Nova matéria</a>':'')+
        '<section class="box">'+(rows.length?'<div class="tbl"><table><thead><tr><th>Matéria</th><th>Editoria</th><th>Status</th><th>Atualizada</th></tr></thead><tbody>'+rows.map(function(m){
          return '<tr data-href="#materia/'+m.id+'"><td><b>'+esc(m.titulo)+'</b>'+(m.destaque?' <span class="mini dam">destaque</span>':'')+(m.autor_nome?'<br><span class="note">'+esc(m.autor_nome)+'</span>':'')+'</td><td>'+esc(cn(m.categoria_id))+'</td><td>'+badge(m.status)+'</td><td>'+dt(m.atualizado_em)+'</td></tr>'}).join('')+'</tbody></table></div>'
          :'<div class="empty"><b style="color:var(--pet)">Nenhuma matéria ainda.</b><span>Crie a primeira ou transforme um texto enviado pelo público (Moderação → Texto para a Revista).</span></div>')+'</section>'+
        '<section class="box"><h2>Editorias</h2><div class="esps">'+cats.map(function(c){return '<span class="mini" style="--c:'+c.cor+'">'+esc(c.nome)+'</span>'}).join('')+'</div><p class="note">Lista inicial proposta, a confirmar com a Paula.</p></section>';
      $$('tr[data-href]',view).forEach(function(tr){tr.addEventListener('click',function(){location.hash=tr.getAttribute('data-href')})});
    });
  }
  function materia(id){
    var novo=!id||id==='novo';
    return Promise.all([novo?Promise.resolve({data:{titulo:'',slug:'',status:'rascunho',destaque:false}}):db.from('materias').select('*').eq('id',id).single(),rcats()]).then(function(r){
      var M=ok(r[0]),cats=r[1],ed=can('editar'),pub=can('publicar'),dis=ed?'':' disabled';
      var f=function(l,k,a){return '<div class="fl"><label>'+l+'</label><input class="in" name="'+k+'" value="'+esc(M[k]==null?'':M[k])+'" '+(a||'')+dis+'></div>'};
      view.innerHTML=top(novo?'Nova matéria':esc(M.titulo),(novo?'':badge(M.status))+'<a class="btn btn-ghost btn-sm" href="#materias" style="margin-left:auto">← Revista</a>')+
      '<form class="ed" novalidate><div class="ed-main"><section class="box"><div class="form">'+
        f('Título *','titulo','maxlength="160" required')+f('Endereço (slug) *','slug','pattern="[a-z0-9]+(-[a-z0-9]+)*"')+f('Linha fina','linha_fina','maxlength="280"')+
        '<div class="fl"><label>Texto (parágrafos separados por linha em branco; "## " no começo vira intertítulo)</label><textarea class="in" name="corpo" rows="16"'+dis+'>'+esc(M.corpo||'')+'</textarea></div>'+
      '</div></section></div><aside class="ed-side"><section class="box"><h2>Publicação</h2><div class="form">'+
        '<div class="fl"><label>Editoria</label><select class="in" name="categoria_id"'+dis+'><option value="">—</option>'+cats.map(function(c){return '<option value="'+c.id+'"'+(c.id===M.categoria_id?' selected':'')+'>'+esc(c.nome)+'</option>'}).join('')+'</select></div>'+
        f('Autor','autor_nome')+f('Revisão técnica (obrigatória em Saúde)','revisao_tecnica','placeholder="Ex.: Revisado por médica-veterinária, CRMV…"')+
        '<label class="check"><input type="checkbox" name="destaque"'+(M.destaque?' checked':'')+dis+'> Destaque na Revista</label>'+
        '<div class="fl"><label>Capa</label>'+(M.capa?'<img src="'+esc(midia(M.capa))+'" alt="" style="width:100%;border-radius:12px;margin-bottom:.5rem">':'')+(ed?'<input type="file" accept="image/jpeg,image/png,image/webp" data-capa>':'')+'</div>'+
        '<div class="fl"><label>Status</label><select class="in" name="status"'+dis+'>'+['rascunho','pendente','publicado','arquivado'].filter(function(s){return pub||s==='rascunho'||s==='pendente'||s===M.status}).map(function(s){return '<option value="'+s+'"'+(s===M.status?' selected':'')+'>'+STATUS[s][0]+'</option>'}).join('')+'</select></div>'+
        (ed?'<button type="submit" class="btn btn-pet btn-block">Salvar</button>':'')+
        (M.status==='publicado'&&M.slug?'<a class="btn btn-ghost btn-block" target="_blank" href="../materia.html?m='+esc(M.slug)+'">Ver no site</a>':'')+
      '</div></section></aside></form>';
      var form=$('form',view);
      form.titulo.addEventListener('input',function(){if(novo)form.slug.value=slugify(form.titulo.value)});
      var capa=M.capa||null,cf=$('[data-capa]',view);
      if(cf)cf.addEventListener('change',function(){var file=cf.files[0];if(!file)return;if(file.size>5242880){toast('Arquivo acima de 5 MB.','err');return}
        var path='revista/'+Date.now()+'-'+slugify(file.name).slice(0,40)+'.'+((file.name.split('.').pop()||'jpg').toLowerCase());
        db.storage.from('midia').upload(path,file,{contentType:file.type}).then(function(x){ok(x);capa=path;toast('Capa enviada. Salve para aplicar.','ok')}).catch(fail)});
      form.addEventListener('submit',function(ev){ev.preventDefault();
        var cat=cats.filter(function(c){return c.id===+form.categoria_id.value})[0];
        if(form.status.value==='publicado'&&cat&&cat.slug==='saude'&&!form.revisao_tecnica.value.trim()){toast('Matéria de Saúde só publica com revisão técnica informada.','err');return}
        var d={titulo:form.titulo.value.trim(),slug:form.slug.value.trim()||slugify(form.titulo.value),linha_fina:form.linha_fina.value.trim()||null,corpo:form.corpo.value,categoria_id:+form.categoria_id.value||null,autor_nome:form.autor_nome.value.trim()||null,revisao_tecnica:form.revisao_tecnica.value.trim()||null,destaque:form.destaque.checked,status:form.status.value,capa:capa};
        (novo?db.from('materias').insert(d).select('id').single():db.from('materias').update(d).eq('id',id).select('id').single()).then(function(x){var nid=ok(x).id;toast('Matéria salva.','ok');if(novo)location.hash='#materia/'+nid;else route()}).catch(fail);
      });
    });
  }

  /* ================= STORE e KIDS ================= */
  function produtos(){
    return db.from('produtos').select('id,nome,linha,catalogo,preco,status,atualizado_em').order('linha').order('ordem').limit(300).then(function(r){
      var rows=ok(r);
      view.innerHTML=top('Store e Kids',can('publicar')?'<a class="btn btn-dam btn-sm" href="#produto/novo" style="margin-left:auto">+ Novo produto</a>':'')+
        '<section class="box">'+(rows.length?'<div class="tbl"><table><thead><tr><th>Produto</th><th>Linha</th><th>Catálogo</th><th>Preço</th><th>Status</th></tr></thead><tbody>'+rows.map(function(p){
          return '<tr data-href="#produto/'+p.id+'"><td><b>'+esc(p.nome)+'</b></td><td>'+(p.linha==='kids'?'Kids':'Store')+'</td><td>'+(p.catalogo==='digital'?'Digital':'Físico')+'</td><td>'+esc(p.preco||'sob consulta')+'</td><td>'+badge(p.status)+'</td></tr>'}).join('')+'</tbody></table></div>'
          :'<div class="empty"><b style="color:var(--pet)">Catálogo vazio.</b><span>A Store começa do zero: cadastre os produtos físicos e digitais quando o catálogo for aprovado.</span></div>')+'</section>'+
        '<p class="note">'+ic('sacola')+' O pedido é fechado com a equipe (WhatsApp oficial quando configurado). Nenhum pagamento acontece no site.</p>';
      $$('tr[data-href]',view).forEach(function(tr){tr.addEventListener('click',function(){location.hash=tr.getAttribute('data-href')})});
    });
  }
  function produto(id){
    var novo=!id||id==='novo';
    return (novo?Promise.resolve({data:{nome:'',slug:'',linha:'store',catalogo:'fisico',status:'rascunho',fotos:[],ordem:0}}):db.from('produtos').select('*').eq('id',id).single()).then(function(r){
      var P=ok(r),ed=can('publicar'),dis=ed?'':' disabled';
      var f=function(l,k,a){return '<div class="fl"><label>'+l+'</label><input class="in" name="'+k+'" value="'+esc(P[k]==null?'':P[k])+'" '+(a||'')+dis+'></div>'};
      var sel=function(l,k,o){return '<div class="fl"><label>'+l+'</label><select class="in" name="'+k+'"'+dis+'>'+o.map(function(x){return '<option value="'+x[0]+'"'+(x[0]===P[k]?' selected':'')+'>'+x[1]+'</option>'}).join('')+'</select></div>'};
      view.innerHTML=top(novo?'Novo produto':esc(P.nome),'<a class="btn btn-ghost btn-sm" href="#produtos" style="margin-left:auto">← Store e Kids</a>')+
      '<form class="ed" novalidate><div class="ed-main"><section class="box"><div class="form">'+f('Nome *','nome','required maxlength="140"')+f('Endereço (slug) *','slug')+
        '<div class="row">'+sel('Linha','linha',[['store','Store'],['kids','Kids']])+sel('Catálogo','catalogo',[['fisico','Físico'],['digital','Digital (e-book, guia)']])+'</div>'+
        '<div class="fl"><label>Descrição</label><textarea class="in" name="descricao" rows="6"'+dis+'>'+esc(P.descricao||'')+'</textarea></div>'+
        f('Preço (texto; vazio = sob consulta)','preco')+f('Ordem','ordem','type="number"')+
        '<div class="fl"><label>Foto</label>'+(P.fotos[0]?'<img src="'+esc(midia(P.fotos[0]))+'" alt="" style="width:160px;border-radius:12px">':'')+(ed?'<input type="file" accept="image/jpeg,image/png,image/webp" data-foto>':'')+'</div>'+
        sel('Status','status',[['rascunho','Rascunho'],['publicado','Publicado'],['arquivado','Arquivado']])+
        (ed?'<button type="submit" class="btn btn-pet">Salvar</button>':'')+'</div></section></div></form>';
      var form=$('form',view),fotos=P.fotos.slice(),ff=$('[data-foto]',view);
      form.nome.addEventListener('input',function(){if(novo)form.slug.value=slugify(form.nome.value)});
      if(ff)ff.addEventListener('change',function(){var file=ff.files[0];if(!file)return;var path='store/'+Date.now()+'-'+slugify(file.name).slice(0,40)+'.'+((file.name.split('.').pop()||'jpg').toLowerCase());
        db.storage.from('midia').upload(path,file,{contentType:file.type}).then(function(x){ok(x);fotos=[path];toast('Foto enviada. Salve para aplicar.','ok')}).catch(fail)});
      form.addEventListener('submit',function(ev){ev.preventDefault();
        var d={nome:form.nome.value.trim(),slug:form.slug.value.trim()||slugify(form.nome.value),linha:form.linha.value,catalogo:form.catalogo.value,descricao:form.descricao.value.trim()||null,preco:form.preco.value.trim()||null,ordem:+form.ordem.value||0,status:form.status.value,fotos:fotos};
        (novo?db.from('produtos').insert(d).select('id').single():db.from('produtos').update(d).eq('id',id).select('id').single()).then(function(x){toast('Produto salvo.','ok');if(novo)location.hash='#produto/'+ok(x).id;else route()}).catch(fail)});
    });
  }
  ROUTES.moderacao=moderacao;ROUTES.envio=envio;ROUTES.materias=materias;ROUTES.materia=materia;ROUTES.produtos=produtos;ROUTES.produto=produto;

  // menu no celular
  boot();
})();

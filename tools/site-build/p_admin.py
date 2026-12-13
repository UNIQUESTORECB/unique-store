# -*- coding: utf-8 -*-
"""Painel da equipe (usa o CSS próprio admin.css; não carrega o site.js)."""
import re
from comp import *
from comp import _v

# ------------------------------------------------------------------ PAINEL (shell)
def admin():
    base = '../'
    nav = [('#inicio', 'Visão geral', 'casa', ''), ('#moderacao', 'Moderação', 'coracao', ''), ('#parceiros', 'Parceiros', 'pin', ''), ('#leads', 'Leads (CRM)', 'celular', ''),
           ('#materias', 'Revista', 'revista', ''), ('#produtos', 'Store e Kids', 'sacola', ''),
           ('#categorias', 'Categorias', 'estrela', ''), ('#planos', 'Planos', 'coleira', ''), ('#avisos', 'Lista de espera', 'desperta', ''),
           ('#equipe', 'Equipe', 'social', ''), ('#auditoria', 'Auditoria', 'revista', 'admin')]
    navh = '<small>Operação</small>' + ''.join(f'<a href="{h}"{" class=on" if k == 0 else ""}>{ic(i)} {l}</a>' for k, (h, l, i, o) in enumerate(nav[:6]))
    navh += '<small>Gestão</small>' + ''.join(f'<a href="{h}"{f" data-only={o}" if o else ""}>{ic(i)} {l}</a>' for h, l, i, o in nav[6:])
    spark = '<svg class="spark" viewBox="0 0 80 34" aria-hidden="true"><path d="M0 28 H80" stroke="#DDF0FC" stroke-width="3" stroke-linecap="round" fill="none"/><path d="M0 28 H80" stroke="var(--c)" stroke-width="3" stroke-linecap="round" stroke-dasharray="4 7" fill="none" opacity=".6"/></svg>'
    kpis = ''.join(f'<div class="kpi rv" style="--c:{c};--d:{k}"><span class="tile" style="--c:{c}">{ic(i)}</span>{spark}<b>0</b><span>{l}</span></div>'
                   for k, (l, i, c) in enumerate([('Leads novos', 'celular', DAM), ('Perfis a revisar', 'revista', CAR), ('Perfis no ar', 'pin', VER), ('Renovações em 30 dias', 'coleira', PET)]))
    states = ''.join(f'<div><b>0</b>{s}</div>' for s in ['Rascunho', 'Pendente', 'Aprovado', 'Publicado'])
    funnel = ''.join(f'<div><b>0</b>{s}</div>' for s in ['Novo lead', 'Em conversa', 'Proposta', 'Fechado'])
    body = f'''<div class="adm">
  <aside class="adm-side">
    {wmark('', '')}
    <a class="brand brand-light" href="{base}index.html">{sym_use('sym sym-light')}<span class="word"><b>DICANIMAL</b><small>Painel da equipe</small></span></a>
    <nav class="adm-nav" aria-label="Painel">{navh}</nav>
    <div class="adm-foot"><div class="me" data-me></div><button type="button" class="btn btn-glass btn-sm" data-sair>Sair</button></div>
  </aside>
  <main class="adm-main" id="conteudo">
  <div class="adm-offline" data-offline hidden>{ic('desperta')}<div><b>Banco de dados ainda não conectado.</b><span>Esta é uma prévia do painel. Assim que o Supabase for ligado, o login e o cadastro real aparecem aqui.</span></div></div>
  <div data-view>
    <div class="adm-top"><h1>Visão geral</h1><span class="chip chip-dam"><span class="dot"></span>sem dados ainda</span><a class="btn btn-ghost btn-sm" href="{base}index.html" style="margin-left:auto">Ver o site {ARROW}</a></div>
    <section class="adm-hero bg-pet on-dark rv">
      {wmark('r', 'drift')}{lights(('car', '70%', '-40%', '360px'))}
      <div><p class="eyebrow">Painel Dicanimal</p><h2 style="font-size:clamp(1.6rem,3vw,2.3rem);margin:0 0 .5rem">Vamos operar <em>por exceção.</em></h2>
      <p style="margin:0;max-width:52ch">A tela inicial mostra só o que precisa de ação hoje. Está tudo zerado porque ainda não há dados: eles entram quando a mecânica for ligada ao banco.</p></div>
      <div class="adm-seal seal-spin">{S('parceiro', label=False)}</div>
    </section>
    <div class="kpis">{kpis}</div>
    <div class="boxes">
      <div class="box rv"><div class="box-h"><h2>Precisa de você hoje</h2><span class="chip">0 itens</span></div>
        <div class="empty">{S('adote', cls='seal seal-hop', label=False)}<b style="color:var(--pet)">Nenhuma pendência.</b><span>Leads, perfis a aprovar e renovações aparecem aqui.</span></div></div>
      <div class="box rv" style="--d:1"><div class="box-h"><h2>Publicação</h2><span class="chip chip-ver">fluxo</span></div><div class="flow">{states}</div>
        <p class="note" style="margin-top:1rem">{paw()} Todo perfil passa por revisão humana antes de publicar.</p></div>
      <div class="box rv" style="--d:2"><div class="box-h"><h2>Funil comercial</h2><span class="chip chip-dam">CRM</span></div><div class="flow">{funnel}</div>
        <p class="note" style="margin-top:1rem">{paw()} Cada envio do formulário Anuncie vira um lead aqui.</p></div>
      <div class="box rv" style="--d:3"><div class="box-h"><h2>Parceiros recentes</h2><a class="btn btn-pet btn-sm" href="#">+ Novo parceiro</a></div>
        <div class="empty">{S('parceiro', cls='seal', label=False)}<b style="color:var(--pet)">Sem parceiros cadastrados.</b><span>Cadastro, revisão e publicação ficam em Guia e Mapa.</span></div></div>
    </div>
  </div>
  </main>
</div>
<div class="auth-screen bg-pet on-dark" data-login hidden>
  {rings()}{wmark('l', 'drift')}{lights(('car', '60%', '-10%', '520px'))}
  <div class="auth-card panel">
    <a class="brand" href="{base}index.html">{sym_live()}<span class="word"><b>DICANIMAL</b><small>Painel da equipe</small></span></a>
    <form class="form" novalidate>
      <div data-mode="entrar">
        <h1 class="h3" style="margin:1.4rem 0 .3rem">Entrar no painel</h1>
        <p class="note" style="margin:0 0 1rem">Acesso só para a equipe Dicanimal.</p>
        <div class="fl"><label for="le">E-mail</label><input class="in" id="le" name="email" type="email" autocomplete="username"></div>
        <div class="fl" style="margin-top:.8rem"><label for="ls">Senha</label><input class="in" id="ls" name="senha" type="password" autocomplete="current-password" minlength="8"></div>
        <button class="btn btn-dam btn-block" type="submit" data-act="entrar" style="margin-top:1.1rem">Entrar {ARROW}</button>
        <div class="auth-links"><button type="submit" class="lnk" data-act="criar">Criar minha conta</button><button type="submit" class="lnk" data-act="esqueci">Esqueci a senha</button></div>
        <p class="note">Ao criar a conta, peça a um admin para liberar seu acesso.</p>
      </div>
      <div data-mode="espera" hidden>
        <h1 class="h3" style="margin:1.4rem 0 .3rem">Conta criada</h1>
        <p>A conta <b data-espera-email></b> ainda não tem acesso ao painel. Peça a um admin da Dicanimal para liberar em Equipe.</p>
        <button type="button" class="btn btn-ghost btn-block" data-sair>Sair</button>
      </div>
      <div data-mode="nova" hidden>
        <h1 class="h3" style="margin:1.4rem 0 .3rem">Nova senha</h1>
        <div class="fl"><label for="ln">Nova senha (mín. 8)</label><input class="in" id="ln" name="nova" type="password" minlength="8" autocomplete="new-password"></div>
        <button class="btn btn-dam btn-block" type="submit" style="margin-top:1rem">Salvar senha</button>
      </div>
      <p class="auth-msg" data-login-msg aria-live="polite"></p>
    </form>
  </div>
</div>'''
    sc = (f'<link rel="stylesheet" href="{base}assets/vendor/leaflet/leaflet.css">\n'
          f'<script src="{base}assets/js/config.js?v={_v("assets/js/config.js")}" defer></script>\n'
          f'<script src="{base}assets/vendor/supabase.js" defer></script>\n'
          f'<script src="{base}assets/vendor/leaflet/leaflet.js" defer></script>\n'
          f'<script src="{base}assets/js/icons.js?v={_v("assets/js/icons.js")}" defer></script>\n'
          f'<script src="{base}assets/js/admin.js?v={_v("assets/js/admin.js")}" defer></script>\n')
    html = page('Painel · Dicanimal', 'Painel da equipe Dicanimal.', '', body, base=base, noindex=True, bare=True, data=False, scripts=sc)
    html = html.replace('<body>', '<body class="adm-body">')
    html = re.sub(r'\b rv( rv-s)?\b', '', html)
    return html



def pages():
    return [('admin/index.html', admin())]

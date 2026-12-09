# -*- coding: utf-8 -*-
"""Páginas internas do site Dicanimal (design system v2)."""
from comp import *
from comp import _v
from p_home import partner

PIN = 'M23 0C10.3 0 0 10.1 0 22.6 0 39.5 23 58 23 58s23-18.5 23-35.4C46 10.1 35.7 0 23 0z'

# Exemplos do Guia (sempre rotulados como exemplo)
EX = [
    ('beagle.webp', 'Clínica Vida Animal', 'Veterinária', 'saude', PET, 'Araraquara/SP', True, 'vet'),
    ('dalmata.webp', 'Amigo Fiel Pet Shop', 'Pet shop', 'sacola', DAM, 'Araraquara/SP', False, 'petshop'),
    ('jack.webp', 'Espaço Banho e Tosa', 'Banho e tosa', 'focinho', CAR, 'Araraquara/SP', False, 'banho'),
    ('corgi.webp', 'Adestramento Leal', 'Adestramento', 'estrela', VER, 'Araraquara/SP', False, 'adestra'),
    ('filhote.webp', 'Patas Hospedagem', 'Hospedagem', 'casa', PET3, 'Araraquara/SP', False, 'hosp'),
    ('grupo.webp', 'Day Care Alegre', 'Passeio e day care', 'pata', DAM2, 'Araraquara/SP', False, 'passeio'),
]
TABS = [('todas', 'Todas', 'pata'), ('vet', 'Veterinária', 'saude'), ('petshop', 'Pet shop', 'sacola'), ('banho', 'Banho e tosa', 'focinho'),
        ('adestra', 'Adestramento', 'estrela'), ('hosp', 'Hospedagem', 'casa'), ('passeio', 'Passeio', 'pata')]


def crumbs(items, base=''):
    out = f'<a href="{base}index.html">Início</a>'
    for label, href in items:
        out += paw() + (f'<a href="{base}{href}">{label}</a>' if href else f'<span>{label}</span>')
    return f'<nav class="crumbs rv" aria-label="Você está em">{out}</nav>'


def phero(bg, crumb, eyebrow, title, lead, side, to, extra='', dark=True, wm='r'):
    od = ' on-dark' if dark else ''
    return f'''<section class="phero {bg}{od}">
  {rings() if dark else ''}{lights(('car', '64%', '-20%', '460px'), ('dam', '-12%', '55%', '340px')) if bg in ('bg-pet', 'bg-deep') else lights(('car', '64%', '-20%', '460px'))}
  {wmark(wm, 'drift')}{trail(6, 6, 84, 9, -4)}
  <div class="wrap phero-grid">
    <div>
      {crumb}
      <p class="eyebrow rv">{eyebrow}</p>
      <h1 data-split>{title}</h1>
      <p class="lead rv" style="--d:3">{lead}</p>
      {extra}
    </div>
    <div class="seal-big rv rv-s" style="--d:2">{side}</div>
  </div>
  {curve(to, 'a')}
</section>'''


def cta_box(bg='bg-car', title='Sua empresa no Guia, <em>com selo de confiança.</em>', lead='Apareça para quem já está procurando serviços pet na sua região, com a curadoria da equipe Dicanimal.', base=''):
    return f'''<section class="sec bg-mar tight">
  <div class="wrap">
    <div class="cta-box {bg} rv rv-s">
      {wmark('r', 'drift')}{trail(6, 4, 90, 9, -6)}
      <div>
        <p class="eyebrow">Para empresas e profissionais</p>
        <h2 data-split>{title}</h2>
        <p class="lead">{lead}</p>
        <div style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.4rem"><a class="btn btn-pet" href="{base}anuncie.html">Ver planos {ARROW}</a><a class="btn btn-white" data-wa="Olá! Quero anunciar minha empresa no Guia da Dicanimal.">{WA} Falar no WhatsApp</a></div>
      </div>
      <div class="sealwrap"><div class="medal">{ic('coleira')}</div><div class="seal-hop">{S('parceiro')}</div></div>
    </div>
  </div>
</section>'''


# ------------------------------------------------------------------ GUIA
def guia():
    tabs = ''.join(f'<button type="button" data-f="{k}" aria-selected="{str(k == "todas").lower()}">{ic(i)} {l}</button>' for k, l, i in TABS)
    cards = [partner(img, n, c, i, col, f'Bairro a confirmar · {a}', ad, k_i, key=key) for k_i, (img, n, c, i, col, a, ad, key) in enumerate(EX)]
    promo = f'''<aside class="promo bg-pet on-dark rv" style="--d:1">
      {S('parceiro', cls='seal seal-wm seal-spin', label=False)}
      <div><span class="chip chip-glass">{paw()} Espaço reservado</span>
      <h3 style="margin-top:1rem;font-size:1.7rem">Sua empresa <em style="color:var(--dcl)">aqui.</em></h3>
      <p style="margin:0;max-width:26ch">Perfil completo, pin no Mapa e contato direto com tutores da sua região.</p></div>
      <a class="btn btn-dam" href="anuncie.html">Quero aparecer {ARROW}</a>
    </aside>'''
    grid = ''.join(cards[:2]) + promo + ''.join(cards[2:])
    body = f'''
{phero('bg-pet', crumbs([('Guia Animal', None)]), 'Guia Animal · o mapa de quem cuida',
       'Encontre quem cuida, <em>perto de você.</em>',
       'Veterinários, pet shops, banho e tosa, adestradores e mais. Perfis revisados pela equipe Dicanimal e contato direto pelo WhatsApp.',
       f'<div class="seal-spin">{S("parceiro")}</div><span class="sticker dam stk-a">contato direto!</span>', CARL,
       extra=f'<div class="hero-chips rv" style="--d:4"><span class="chip chip-glass">{ic("pin")} Busca por cidade</span><span class="chip chip-glass">{ic("coracao")} Selo de confiança</span><span class="chip chip-glass">{ic("celular")} WhatsApp direto</span></div>')}

<section class="sec bg-carl tight guia-sec">
  {wmark('l', 'drift')}
  <div class="wrap">
    <div class="toolbar">
      <div class="in">
        <form class="search" data-search data-local role="search" aria-label="Buscar no Guia">
          <div class="f">{ic('pin')}<div style="flex:1"><label for="gq">O que você procura</label><input id="gq" name="q" placeholder="Ex.: veterinário, tosa…" autocomplete="off"></div></div>
          <div class="f">{ic('casa')}<div style="flex:1"><label for="go">Onde</label><input id="go" name="onde" placeholder="Sua cidade" autocomplete="off"></div></div>
          <button class="btn btn-dam" type="submit">Buscar {ARROW}</button>
        </form>
        <div class="row">
          <div class="tabs" data-tabs role="tablist" aria-label="Categorias">{tabs}</div>
          <div class="selects">
            <label class="pill-sel"><span class="sr">Especialidade</span><select><option>Especialidade</option><option>Clínica geral</option><option>Dermatologia</option><option>Animais exóticos</option></select></label>
            <label class="pill-sel"><span class="sr">Ordenar</span><select><option>Mais relevantes</option><option>Mais próximos</option><option>Mais recentes</option></select></label>
          </div>
        </div>
      </div>
    </div>
    <div class="result-info rv"><b><span data-count>6</span> perfis</b><span class="chip">{paw()} exemplos do layout</span>
      <div class="legend"><span><i style="background:var(--dam)"></i>Patrocinado, sempre identificado</span><span><i style="background:var(--pet)"></i>Parceiro</span><span><i style="background:var(--ver)"></i>Selo após revisão</span></div></div>
    <div class="grid g3" data-guide>{grid}</div>
    <div class="panel empty-guide" data-empty style="display:none">
      <div class="empty">{S('adote', cls='seal seal-hop', label=False)}<h3>Nenhum perfil com esse filtro… ainda.</h3><p>O Guia cresce junto com a rede de parceiros. Conhece alguém que deveria estar aqui?</p>
      <div style="display:flex;gap:.6rem;flex-wrap:wrap;justify-content:center"><a class="btn btn-pet btn-sm" href="anuncie.html">Indicar uma empresa</a><button class="btn btn-ghost btn-sm" type="button" onclick="filterGuide('','todas')">Ver todos</button></div></div>
    </div>
    <p class="note rv" data-guide-note style="margin-top:1.8rem">{paw()} Cartões de exemplo. Os parceiros reais entram pelo painel, passam pela revisão da equipe e aparecem aqui automaticamente. Categorias e cidades iniciais a confirmar.</p>
  </div>
  {curve(MAR, 'b')}
</section>

{ribbon(RIB_GUIA, 'pet')}

<section class="sec bg-mar">
  {trail(6, 70, 18, 5, 9)}
  <div class="wrap">
    {sec_head('01', 'Como o Guia funciona', 'Confiança vem <em>antes</em> do anúncio.', 'Três regras que valem para todo perfil. Ninguém compra lugar na frente do tutor sem ser identificado.')}
    <div class="grid g3">
      <div class="card rule rv" style="--c:{CAR};--d:1">{paw('pw-wm')}{seal(t='Busca orgânica', i='pin', s='c', bg=CAR, fg=PET2, ac=MAR, cls='seal rule-s', label=False)}<h3>Resultado honesto primeiro</h3><p>A busca mostra quem atende o que você procura, na sua região. Relevância antes de qualquer destaque.</p><span class="bar"></span></div>
      <div class="card rule rv" style="--c:{DAM};--d:2">{paw('pw-wm')}{seal(t='Patrocinado', i='estrela', s='r', bg=DAM, fg=PET2, ac=MAR, cls='seal rule-s', label=False)}<h3>Patrocinado sempre identificado</h3><p>Quem paga por destaque ganha visibilidade, mas o rótulo está sempre ali. O tutor sabe o que está vendo.</p><span class="bar"></span></div>
      <div class="card rule rv" style="--c:{VER};--d:3">{paw('pw-wm')}{seal(t='Revisado pela equipe', i='coracao', s='c', bg=VER, fg=MAR, ac=DCL, cls='seal rule-s', label=False)}<h3>Selo só depois da revisão</h3><p>Cada perfil passa pela equipe Dicanimal antes de ir ao ar. O selo de parceiro é conquistado, não comprado.</p><span class="bar"></span></div>
    </div>
    <div class="split-cta rv">
      <div class="sc-map">{ic('pin')}<div><b>Prefere ver no mapa?</b><span>Mesma base do Guia, organizada por região.</span></div><a class="btn btn-car btn-sm" href="mapa.html">Abrir o Mapa {ARROW}</a></div>
    </div>
  </div>
</section>

{cta_box()}
'''
    return page('Guia Animal · Dicanimal — profissionais e serviços pet perto de você',
                'Encontre veterinários, pet shops, banho e tosa, adestramento e hospedagem perto de você no Guia Animal da Dicanimal. Contato direto pelo WhatsApp.',
                'guia', body)


# ------------------------------------------------------------------ PARCEIRO (perfil de exemplo)
def parceiro():
    serv = ['Consultas', 'Vacinação', 'Exames', 'Dermatologia', 'Retornos', 'Orientação de cuidados']
    chips = ''.join(f'<span class="svc">{ic("pata")} {s}</span>' for s in serv)
    hours = [('Segunda a sexta', '08h às 18h'), ('Sábado', '08h às 12h'), ('Domingo e feriados', 'fechado')]
    hrs = ''.join(f'<div{" class=today" if i == 0 else ""}><span>{d}</span><b>{h}</b></div>' for i, (d, h) in enumerate(hours))
    others = ''.join(partner(img, n, c, i, col, f'Bairro a confirmar · {a}', ad, k, key=None) for k, (img, n, c, i, col, a, ad, key) in enumerate(EX[1:4]))
    body = f'''<div data-perfil>
<div class="cover">
  <img src="assets/img/beagle.webp" alt="" fetchpriority="high" data-pf="cover">
  {trail(6, 60, 70, 6, -8, 'color:rgba(251,247,240,.6);z-index:2')}
  <div class="wrap cover-in"><nav class="crumbs rv" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<a href="guia.html">Guia Animal</a>{paw()}<span data-pf="crumb-cat"><a href="guia.html?q=Veterinária">Veterinária</a></span>{paw()}<span data-pf="crumb-name"><span>Perfil de exemplo</span></span></nav></div>
</div>
<section class="pf-head">
  <div class="wrap">
    <div class="pf-card rv">
      <div class="mono" style="--c:{PET}" data-pf="mono">{ic('saude')}{S('parceiro', cls='seal seal-mini', label=False)}</div>
      <div>
        <div class="pf-tags" data-pf="tags"><span class="chip chip-dam"><span class="dot"></span>Patrocinado</span><span class="chip chip-ver">{ic('coracao')} Revisado pela equipe</span><span class="chip ex-only">perfil de exemplo</span></div>
        <h1 class="pf-name" data-pf="name">Clínica Vida Animal</h1>
        <p class="pf-meta" data-pf="meta">Veterinária · Clínica geral e dermatologia <span>·</span> {ic('pin')} Araraquara/SP</p>
      </div>
      <div class="pf-act"><a class="btn btn-ver" data-pf-wa data-wa="Olá! Encontrei vocês no Guia da Dicanimal.">{WA} Falar no WhatsApp</a><a class="btn btn-ghost" href="mapa.html" data-pf-rota>{ic('pin')} Como chegar</a></div>
    </div>
  </div>
</section>

<section class="sec bg-mar tight pf-body">
  {wmark('r', 'drift')}
  <div class="wrap pf-grid">
    <div class="pf-main">
      <article class="card rv">
        <p class="eyebrow">Sobre</p>
        <h2 class="h3" data-pf="about-title">Cuidado de perto, <em>com carinho.</em></h2>
        <div class="pf-about"><p data-pf="about">Este é um <b>perfil ilustrativo</b>. Aqui o parceiro apresenta seus serviços, diferenciais e forma de atendimento. O conteúdo real é preenchido pela equipe no painel e revisado antes de publicar.</p></div>
        <div class="svcs" data-pf="svcs">{chips}</div>
      </article>
      <article class="card rv" data-pf="gal-card">
        <div class="box-h"><div><p class="eyebrow">Galeria</p><h2 class="h3">Por dentro do espaço</h2></div><span class="chip" data-pf="gal-chip">imagens de exemplo</span></div>
        <div class="gal" data-pf="gal"><img src="assets/img/flatlay.webp" alt="" loading="lazy"><img src="assets/img/filhote.webp" alt="" loading="lazy"><img src="assets/img/jack.webp" alt="" loading="lazy"></div>
        <p class="note" data-pf="gal-note" style="margin-top:1rem">{paw()} A mídia real é enviada pelo parceiro com autorização de uso registrada.</p>
      </article>
      <article class="card trust rv" style="--c:{VER}" data-pf="trust">
        {S('parceiro', cls='seal trust-s seal-spin', label=False)}
        <div><p class="eyebrow" style="color:var(--ver2)">Selo de parceiro</p><h2 class="h3">O que o selo garante</h2>
        <ul class="ticks"><li><span class="ck">{CHECK}</span>Dados conferidos pela equipe Dicanimal</li><li><span class="ck">{CHECK}</span>Contato e endereço verificados</li><li><span class="ck">{CHECK}</span>Patrocínio sempre identificado</li></ul></div>
        <span class="bar"></span>
      </article>
    </div>
    <aside class="pf-side">
      <div class="card side-card rv">
        <p class="eyebrow">Contato</p>
        <div class="info" data-pf="info">
          <div class="it"><span class="tile" style="--c:{VER}">{ic('celular')}</span><div><b>WhatsApp</b><span>número do parceiro</span></div></div>
          <div class="it"><span class="tile" style="--c:{PET}">{ic('pin')}</span><div><b>Endereço</b><span>a preencher no painel · Araraquara/SP</span></div></div>
          <div class="it"><span class="tile" style="--c:{DAM}">{ic('social')}</span><div><b>Instagram</b><span>@perfil do parceiro</span></div></div>
        </div>
        <div class="mini-map" data-pf="minimap">{city_svg(small=True)}<div class="pin" style="left:52%;top:58%"><span class="pulse"></span>{pin_svg(PET, 'saude')}</div></div>
      </div>
      <div class="card side-card rv" style="--d:1" data-pf="hours-card">
        <p class="eyebrow">Horários</p>
        <div class="hours" data-pf="hours">{hrs}</div>
        <p class="note" data-pf="hours-note" style="margin-top:.8rem">{paw()} Horários de exemplo.</p>
      </div>
    </aside>
  </div>
</section>

<section class="sec bg-carl has-cb" data-pf="others-sec">
  {curve(MAR, 'c', 't')}
  <div class="wrap">
    {sec_head('', 'Mais perto de você', 'Outros parceiros <em>da região.</em>')}
    <div class="grid g3" data-pf="others">{others}</div>
  </div>
  {curve(MAR, 'b')}
</section>

{cta_box()}
<div class="sticky-cta"><a class="btn btn-ver btn-sm" data-pf-wa data-wa="Olá! Encontrei vocês no Guia da Dicanimal.">{WA} WhatsApp</a><a class="btn btn-pet btn-sm" href="mapa.html" data-pf-rota>{ic('pin', '', '--acc:#F7B8D4')} Como chegar</a></div>
</div>
'''
    return page('Clínica Vida Animal (perfil de exemplo) · Guia Animal Dicanimal',
                'Perfil de exemplo do Guia Animal da Dicanimal: serviços, horários, galeria e contato direto pelo WhatsApp.',
                'guia', body, noindex=True, leaflet=True)


# ------------------------------------------------------------------ MAPA
def pin_svg(color, icon):
    return (f'<svg viewBox="0 0 46 58" aria-hidden="true"><path d="{PIN}" fill="{color}"/><circle cx="23" cy="22" r="15" fill="#fff"/>'
            f'<svg x="11" y="10" width="24" height="24" viewBox="0 0 48 48" class="ic" style="color:{color};--acc:{DAM if color != DAM else PET}">{ICONS[icon][1]}</svg></svg>')


def city_svg(small=False):
    blocks = ''
    for r in range(7):
        for c in range(10):
            x, y = 20 + c * 82, 20 + r * 84
            if (r, c) in [(2, 3), (2, 4), (3, 3), (3, 4)] or (r + c * 3) % 11 == 0:
                continue
            w = 62 if (r + c) % 3 else 54
            blocks += f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="12"/>'
    park = '<path d="M262 186h140c14 0 26 12 26 26v116c0 14-12 26-26 26H262c-14 0-26-12-26-26V212c0-14 12-26 26-26z" fill="#CFEBDC"/>'
    trees = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9FD7BA"/>' for x, y, r in [(280, 220, 14), (330, 250, 18), (380, 215, 12), (300, 300, 16), (370, 310, 20)])
    return f'''<svg class="city" viewBox="0 0 840 620" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="840" height="620" fill="#E7F3FB"/>
  <path d="M-20 520 C 160 470 260 560 420 520 S 700 430 860 470" fill="none" stroke="#BFE2F7" stroke-width="46" stroke-linecap="round"/>
  <path d="M-20 520 C 160 470 260 560 420 520 S 700 430 860 470" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-dasharray="6 14"/>
  <g fill="#fff" opacity=".95">{blocks}</g>
  {park}{trees}
  <g stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none"><path d="M0 268 H840"/><path d="M512 0 V620"/><path d="M0 60 L840 420" stroke-opacity=".9"/></g>
  <g stroke="#CFE4F3" stroke-width="2" stroke-dasharray="10 12" fill="none"><path d="M0 268 H840"/><path d="M512 0 V620"/></g>
  {'' if small else '<g fill="#15568C" opacity=".07"><circle cx="512" cy="268" r="160"/></g><circle cx="512" cy="268" r="160" fill="none" stroke="#50AEEB" stroke-width="2" stroke-dasharray="4 8"/>'}
</svg>'''


def mapa():
    pts = [('Clínica Vida Animal', 'Veterinária', 'saude', PET, '61%', '38%'),
           ('Amigo Fiel Pet Shop', 'Pet shop', 'sacola', DAM, '40%', '56%'),
           ('Espaço Banho e Tosa', 'Banho e tosa', 'focinho', CAR, '73%', '62%'),
           ('Adestramento Leal', 'Adestramento', 'estrela', VER, '28%', '30%'),
           ('Patas Hospedagem', 'Hospedagem', 'casa', PET3, '84%', '28%'),
           ('Day Care Alegre', 'Passeio e day care', 'pata', DAM2, '50%', '78%')]
    items = ''.join(f'<li class="mi-item rv{" on" if k == 0 else ""}" data-k="{k}" style="--d:{k}" tabindex="0"><span class="tile" style="--c:{c}">{ic(i)}</span><div><b>{n}</b><span>{cat} · Araraquara/SP</span></div><span class="dist">exemplo</span></li>'
                    for k, (n, cat, i, c, x, y) in enumerate(pts))
    pins = ''.join(f'<div class="pin{" on" if k == 0 else ""}" data-k="{k}" style="left:{x};top:{y};animation-delay:-{k * .4:.1f}s"><span class="pulse"></span>{pin_svg(c, i)}</div>'
                   for k, (n, cat, i, c, x, y) in enumerate(pts))
    tabs = ''.join(f'<button type="button"{" class=on" if k == "todas" else ""}>{ic(i)} {l}</button>' for k, l, i in TABS)
    body = f'''
{phero('bg-car', crumbs([('Mapa de especialistas', None)]), 'Mapa de especialistas',
       'Veja quem atende <em>na sua região.</em>',
       'Mapa e lista andam juntos: escolha a categoria e encontre o parceiro mais perto de você. É a mesma base de dados do Guia Animal.',
       f'<div class="seal-spin">{seal(t="Mapa de especialistas", i="pin", s="r", bg=PET, fg=MAR, ac=DAM)}</div><span class="sticker stk-a">pertinho de você</span>', MAR, dark=False)}

<section class="sec bg-mar tight map-sec">
  <div class="wrap">
    <div class="map-head rv">
      <div class="tabs" aria-label="Categorias">{tabs}</div>
      <div class="map-tabs tabs" role="tablist"><button type="button" data-view-btn="lista" aria-selected="true">{ic('revista')} Lista</button><button type="button" data-view-btn="mapa" aria-selected="false">{ic('pin')} Mapa</button></div>
    </div>
    <div class="map-wrap rv rv-s" data-view="lista">
      <ol class="map-list">
        <li class="ml-head"><b>6 pontos</b><span>pontos de exemplo</span></li>
        {items}
      </ol>
      <div class="map-canvas">
        {city_svg()}
        {pins}
        <div class="map-ui"><button type="button" aria-label="Aproximar">+</button><button type="button" aria-label="Afastar">−</button><button type="button" aria-label="Minha localização">{ic('pin')}</button></div>
        <div class="map-badge">{sym_use('sym', '--dl:#15568C;--de:#E84393;--dn:#E84393;--dh:#FBF7F0')}<span><b>Raio de busca</b>em volta de você</span></div>
        <div class="map-note">{paw()} Mapa ilustrativo. O mapa real, com geolocalização, entra com a base de parceiros.</div>
      </div>
    </div>
  </div>
</section>

<section class="sec bg-pet on-dark has-cb">
  {curve(MAR, 'c', 't')}{lights(('car', '70%', '0%', '420px'))}{wmark('l', 'drift')}
  <div class="wrap">
    {sec_head('01', 'Como vai funcionar', 'Um mapa pensado <em>para o tutor.</em>', 'Tudo nasce do mesmo cadastro: o parceiro entra uma vez e aparece no Guia, no Mapa e no perfil.')}
    <div class="grid g3">
      <div class="card glass rv" style="--d:1"><span class="tile" style="--c:{CAR}">{ic('pin')}</span><h3>Perto de verdade</h3><p>Pins por categoria, com a lista ao lado. No celular, alterne entre lista e mapa num toque.</p></div>
      <div class="card glass rv" style="--d:2"><span class="tile" style="--c:{DAM}">{ic('celular')}</span><h3>Contato em um toque</h3><p>De cada ponto, abra o perfil, chame no WhatsApp ou trace a rota até o parceiro.</p></div>
      <div class="card glass rv" style="--d:3"><span class="tile" style="--c:{VER}">{ic('coracao')}</span><h3>Só quem foi revisado</h3><p>No mapa aparecem apenas perfis publicados pela equipe, com o selo de parceiro.</p></div>
    </div>
  </div>
  {curve(MAR, 'b')}
</section>

{cta_box()}
'''
    return page('Mapa de especialistas · Dicanimal — quem atende na sua região',
                'Veja no mapa veterinários, pet shops, banho e tosa e outros serviços pet perto de você. Mesma base do Guia Animal da Dicanimal.',
                'mapa', body, leaflet=True)


# ------------------------------------------------------------------ ANUNCIE
def plan(lvl, name, desc, feats, color, sk, i, feat=False):
    lis = ''.join(f'<li><span class="ck">{CHECK}</span>{f}</li>' for f in feats)
    tag = f'<span class="ribbon-tag">{paw()} Recomendado</span>' if feat else ''
    btn = 'btn-dam' if feat else 'btn-pet'
    return f'''<article class="plan rv{" feat" if feat else ""}" data-tilt style="--c:{color};--d:{i}">{tag}
  <div class="seal-c">{sk}</div>
  <p class="lvl">{lvl}</p><h3>{name}</h3><p class="desc">{desc}</p>
  <div class="price">R$ —<small>/mês<br>valor a confirmar</small></div>
  <ul>{lis}</ul>
  <a class="btn {btn} btn-block" href="#form" data-plan="{name}">Quero o {name} {ARROW}</a>
</article>'''


def anuncie():
    plans = (plan('Nível 1', 'Presença', 'Para estar no Guia e ser encontrado.', ['Perfil completo no Guia Animal', '1 categoria principal', 'Pin no Mapa de especialistas', 'Botão de WhatsApp direto'], CAR,
                  seal(t='Presença', i='pin', s='c', bg=CAR, fg=PET2, ac=MAR, label=False), 1)
             + plan('Nível 2', 'Destaque', 'Mais visibilidade e prova social.', ['Tudo do Presença', 'Selo de Destaque no perfil', 'Prioridade na busca da categoria', 'Galeria ampliada', 'Estatísticas básicas de visitas'], DAM,
                    seal(t='Destaque', i='estrela', s='r', bg=DAM, fg=PET2, ac=MAR, label=False), 2, True)
             + plan('Nível 3', 'Premium', 'O topo da sua categoria.', ['Tudo do Destaque', 'Topo da categoria', 'Banner em destaque no Guia', 'Mais de uma unidade', 'Destaque na Home'], VER,
                    seal(t='Premium', i='coracao', s='c', bg=VER, fg=MAR, ac=DCL, label=False), 3))
    why = [('Público certo', 'Quem chega ao Guia já está procurando um serviço pet na sua região.', 'focinho', CAR),
           ('Contato direto', 'O tutor fala com você pelo WhatsApp, sem intermediários e sem comissão por contato.', 'celular', VER),
           ('Selo de confiança', 'Perfis revisados pela equipe ganham o selo de parceiro Dicanimal.', 'coracao', DAM),
           ('Marca com história', 'Mais de dez anos de Dicanimal, desde a revista, falando com quem ama bicho.', 'revista', PET)]
    whyc = ''.join(f'<div class="card why rv" data-tilt style="--c:{c};--d:{k}">{paw("pw-wm")}<span class="tile" style="--c:{c}">{ic(i)}</span><h3>{t}</h3><p>{d}</p><span class="bar"></span></div>' for k, (t, d, i, c) in enumerate(why))
    faq = [('Quanto custa?', 'Os valores de cada plano estão sendo definidos com a equipe Dicanimal. Deixe seu contato e a gente apresenta a tabela assim que for fechada.'),
           ('O pagamento é feito no site?', 'Não. Nenhum pagamento acontece aqui. A equipe conversa com você pelo WhatsApp e combina tudo diretamente.'),
           ('Quem aprova o meu perfil?', 'A equipe Dicanimal. Todo perfil é revisado antes de ir ao ar, e o selo de parceiro só aparece depois dessa revisão.'),
           ('Posso aparecer sem plano pago?', 'Está prevista uma camada gratuita de cadastro básico no Guia. As regras finais estão em definição com a equipe.')]
    faqs = ''.join(f'<details class="faq rv" style="--d:{k}"><summary>{q}<span class="pm"></span></summary><p>{a}</p></details>' for k, (q, a) in enumerate(faq))
    body = f'''
{phero('bg-car', crumbs([('Anuncie', None)]), 'Para empresas e profissionais pet',
       'Apareça para quem <em>já procura por você.</em>',
       'Coloque sua empresa no Guia e no Mapa da Dicanimal e fale direto com tutores da sua região. Você escolhe o plano; a equipe cuida do resto.',
       f'<div class="medal">{ic("coleira")}</div><div class="seal-hop">{S("parceiro")}</div><span class="sticker dam stk-a">selo de confiança</span>', MAR, dark=False,
       extra=f'<div style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.6rem" class="rv"><a class="btn btn-pet" href="#planos">Ver planos {ARROW}</a><a class="btn btn-white" href="#form">{WA} Quero anunciar</a></div>')}

<section class="sec bg-mar">
  {trail(6, 72, 16, 4, 10)}
  <div class="wrap">
    {sec_head('01', 'Por que estar no Guia', 'Visibilidade com <em>a cara da Dicanimal.</em>')}
    <div class="grid g4">{whyc}</div>
  </div>
</section>

{ribbon(['Presença', 'Destaque', 'Premium', 'Contato direto', 'Selo de confiança'], 'dam')}

<section class="sec bg-carl has-cb" id="planos">
  {wmark('r', 'drift')}{lights(('car', '-10%', '10%', '420px'))}
  <div class="wrap">
    {sec_head('02', 'Planos', 'Três níveis, <em>do essencial ao topo.</em>', 'Benefícios cumulativos: cada plano leva tudo do anterior. A tabela final de preços e benefícios é definida com a Paula.', center=True)}
    <div class="free-bar rv"><span class="tile" style="--c:{PET}">{ic('pata')}</span><div><b>Camada gratuita prevista</b><span>Cadastro básico no Guia, com revisão da equipe. Regras a confirmar.</span></div><span class="chip">a confirmar</span></div>
    <div class="plans">{plans}</div>
  </div>
  {curve(MAR, 'b')}
</section>

<section class="sec bg-mar tight">
  <div class="wrap">
    {sec_head('03', 'Como funciona', 'Do formulário ao <em>perfil no ar.</em>', '', center=True)}
    <div class="steps">
      <div class="step rv" style="--d:1"><div class="n">{ic('revista')}<i>1</i></div><div><h3>Você se inscreve</h3><p>Preencha o formulário com os dados da empresa. Leva dois minutos.</p></div></div>
      <div class="step rv" style="--d:2"><div class="n">{ic('celular')}<i>2</i></div><div><h3>A equipe conversa</h3><p>Abrimos uma conversa no WhatsApp para alinhar plano e detalhes.</p></div></div>
      <div class="step rv" style="--d:3"><div class="n">{ic('pin')}<i>3</i></div><div><h3>Seu perfil entra no ar</h3><p>Montamos, revisamos e publicamos seu perfil no Guia e no Mapa.</p></div></div>
    </div>
  </div>
</section>

<section class="sec bg-pet on-dark has-cb" id="form">
  {curve(MAR, 'c', 't')}{lights(('car', '60%', '-10%', '480px'), ('dam', '-10%', '70%', '320px'))}{wmark('l', 'drift')}{trail(6, 4, 86, 7, -5)}
  <div class="wrap form-grid">
    <div>
      <p class="eyebrow rv">Quero anunciar</p>
      <h2 data-split>Vamos colocar sua empresa <em>no mapa.</em></h2>
      <p class="lead rv">Preencha e continue a conversa no WhatsApp. Nenhum pagamento acontece aqui.</p>
      <ul class="ticks on rv"><li><span class="ck">{CHECK}</span>Resposta da equipe Dicanimal</li><li><span class="ck">{CHECK}</span>Perfil montado com você</li><li><span class="ck">{CHECK}</span>Revisão antes de publicar</li></ul>
      <div class="faqs">{faqs}</div>
    </div>
    <div class="panel framed rv rv-s">
      {S('parceiro', cls='seal form-seal seal-spin', label=False)}
      <form class="form" data-db="leads" data-wa-form="Olá! Quero anunciar no Guia da Dicanimal.">
        <div class="row"><div class="fl"><label for="fe">Nome da empresa</label><input id="fe" name="empresa" data-label="Empresa" required></div>
        <div class="fl"><label for="fn">Seu nome</label><input id="fn" name="nome" data-label="Nome" required></div></div>
        <div class="row"><div class="fl"><label for="fc">Categoria</label><select id="fc" name="categoria" data-label="Categoria"><option>Veterinária</option><option>Pet shop</option><option>Banho e tosa</option><option>Adestramento</option><option>Hospedagem</option><option>Passeio e day care</option><option>Outro</option></select></div>
        <div class="fl"><label for="fci">Cidade</label><input id="fci" name="cidade" data-label="Cidade" required></div></div>
        <div class="row"><div class="fl"><label for="fw">WhatsApp</label><input id="fw" name="whatsapp" data-label="WhatsApp" inputmode="tel" required></div>
        <div class="fl"><label for="fp">Plano de interesse</label><select id="fp" name="plano" data-label="Plano"><option>Ainda não sei</option><option>Presença</option><option>Destaque</option><option>Premium</option></select></div></div>
        <div class="fl"><label for="fm">Conte um pouco sobre a empresa</label><textarea id="fm" name="msg" data-label="Sobre" rows="3"></textarea></div>
        <label class="check"><input type="checkbox" name="consentimento" required> Autorizo o contato da Dicanimal sobre o anúncio e o uso dos meus dados para esse fim (LGPD).</label>
        <button class="btn btn-dam btn-block" type="submit">{WA} Enviar e abrir o WhatsApp</button>
        <p class="ok-msg" data-ok hidden>{CHECK} Pronto! Continue a conversa no WhatsApp que acabou de abrir.</p>
      </form>
    </div>
  </div>
  {curve(MAR, 'b')}
</section>
'''
    return page('Anuncie no Guia Animal · Dicanimal — planos para empresas pet',
                'Coloque sua empresa pet no Guia e no Mapa da Dicanimal. Planos Presença, Destaque e Premium, contato direto pelo WhatsApp.',
                'anuncie', body)


# ------------------------------------------------------------------ MINHA HISTÓRIA
def historia():
    tl = [('o começo', 'Começou como revista', 'Nasceu do desejo de informar com carinho e verdade sobre o cuidado animal.', 'revista', 'flatlay.webp'),
          ('crescimento', 'Virou referência local', 'A comunidade cresceu e a marca passou a reunir cada vez mais parceiros e leitores.', 'parceiro', None),
          ('a causa', 'A adoção no centro', '“Não compre, adote” deixou de ser frase e virou compromisso da marca.', 'adocao', 'filhote.webp'),
          ('hoje', 'Um universo completo', 'Guia, Mapa, conteúdo, causa, Store e Kids, tudo ligado ao bem-estar animal.', 'social', None)]
    items = ''
    for k, (yr, t, d, sk, img) in enumerate(tl):
        im = f'<img src="assets/img/{img}" alt="" loading="lazy">' if img else ''
        items += (f'<div class="tl-it"><div class="dot rv rv-s">{S(sk, label=False, cls="seal seal-float")}</div>'
                  f'<div class="card rv" style="--c:{[CAR, PET, DAM, VER][k]}"><span class="yr">{yr}</span><h3>{t}</h3><p>{d}</p>'
                  f'<span class="fill-note">{ic("revista")} texto e data a preencher com a Paula</span>{im}<span class="bar"></span></div></div>')
    vals = [('Informação com verdade', 'O que publicamos é para ajudar quem cuida.', 'revista', CAR),
            ('Cuidado e afeto', 'Do jeito que todo bicho merece.', 'coracao', DAM),
            ('Adoção responsável', 'A causa no centro de tudo o que fazemos.', 'casa', VER),
            ('Parceiros de confiança', 'Indicamos só quem a equipe conhece e revisa.', 'pin', PET)]
    valc = ''.join(f'<div class="card why rv" data-tilt style="--c:{c};--d:{k}">{paw("pw-wm")}<span class="tile" style="--c:{c}">{ic(i)}</span><h3>{t}</h3><p>{d}</p><span class="bar"></span></div>' for k, (t, d, i, c) in enumerate(vals))
    body = f'''
{phero('bg-pet', crumbs([('Minha História', None)]), 'Minha História',
       'De uma revista <em>a um universo pet.</em>',
       'Mais de dez anos dedicados a quem ama os animais. Esta é a história que nos trouxe até aqui, e que segue sendo escrita.',
       f'<div class="seal-spin">{S("revista")}</div><span class="sticker car stk-a">desde a revista</span>', CRE)}

<section class="sec bg-cre tight">
  {trail(6, 66, 14, 5, 9)}
  <div class="wrap manifesto rv">
    <p class="hand mf-hand">Nascemos revista.</p>
    <p class="mf-big">Crescemos <em>universo.</em></p>
    <div class="hero-stats mf-stats"><div class="stat"><b>+10</b><span>anos de história</span></div><div class="stat"><b>6</b><span>frentes num só universo</span></div><div class="stat"><b>1</b><span>causa: adoção responsável</span></div></div>
  </div>
</section>

<section class="sec bg-mar has-cb">
  {wmark('r', 'drift')}
  <div class="wrap">
    {sec_head('01', 'Linha do tempo', 'Cada capítulo <em>com um selo.</em>', 'Os marcos abaixo são a estrutura da história. Datas, fotos e textos definitivos entram com a Paula.', center=True)}
    <div class="tl">{items}</div>
  </div>
  {curve(CARL, 'b')}
</section>

<section class="sec bg-carl has-cb">
  {lights(('car', '70%', '0%', '420px'))}
  <div class="wrap founder">
    <div class="card dark founder-card rv rv-s" data-tilt>
      {wmark('', '')}
      <div class="fc-sym">{sym_live('sym sym-light')}</div>
      <p class="hand" style="font-size:2rem;color:var(--dcl);margin:0">quem faz</p>
      <h3 style="font-size:2rem;margin:.3rem 0">Paula Donnini Mancini</h3>
      <p style="margin:0">Fundadora · Araraquara/SP</p>
      <span class="fill-note" style="background:rgba(255,255,255,.12);color:var(--dcl)">{ic('celular')} foto a enviar pela equipe</span>
    </div>
    <div>
      <p class="eyebrow rv">Quem está por trás</p>
      <h2 data-split>Uma história feita <em>por quem ama bicho.</em></h2>
      <blockquote class="pq rv">{paw('pq-paw')}<p>Depoimento da Paula sobre o começo da revista e o sonho do universo Dicanimal.</p><span class="fill-note">{ic('revista')} a preencher com a Paula</span></blockquote>
    </div>
  </div>
  {curve(MAR, 'a')}
</section>

<section class="sec bg-mar tight">
  <div class="wrap">
    {sec_head('02', 'O que nos guia', 'Quatro compromissos, <em>um só jeito.</em>')}
    <div class="grid g4">{valc}</div>
  </div>
</section>

{ribbon(RIB_MAIN, 'car')}

<section class="sec bg-ver on-dark">
  {wmark('l', 'drift')}{trail(6, 50, 84, 8, -4)}
  <div class="wrap center">
    <p class="eyebrow rv" style="justify-content:center">Faça parte</p>
    <h2 data-split>A próxima página <em>tem você nela.</em></h2>
    <p class="lead rv">Tutor, parceiro ou protetor: o universo Dicanimal cresce com quem cuida.</p>
    <div class="rv" style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center;margin-top:1.6rem"><a class="btn btn-dam" href="guia.html">Explorar o Guia {ARROW}</a><a class="btn btn-glass" href="adote.html">{ic('coracao', '', '--acc:#fff')} Conhecer a causa</a></div>
  </div>
</section>
'''
    return page('Minha História · Dicanimal — de uma revista a um universo pet',
                'A história da Dicanimal: mais de dez anos de revista, cuidado e afeto, agora um universo pet completo com a adoção responsável no centro.',
                'historia', body)


# ------------------------------------------------------------------ ENTRAR
def entrar():
    body = f'''
<section class="sec bg-pet on-dark auth has-cb">
  {rings()}{lights(('car', '60%', '-10%', '520px'), ('dam', '-10%', '60%', '360px'))}{wmark('l', 'drift')}{trail(7, 4, 88, 8, -4)}
  <div class="wrap auth-grid">
    <div>
      {crumbs([('Entrar', None)])}
      <p class="eyebrow rv">Sua conta Dicanimal</p>
      <h1 data-split>Uma conta, <em>o universo inteiro.</em></h1>
      <p class="lead rv">O login do tutor chega com a fase de Comunidade. Deixe seu contato e avisamos quando abrir.</p>
      <ul class="soon-feats rv">
        <li><span class="tile" style="--c:{DAM}">{ic('coracao')}</span><div><b>Favoritos</b>Guarde os parceiros que você mais gosta.</div></li>
        <li><span class="tile" style="--c:{CAR}">{ic('pata')}</span><div><b>Perfil do pet</b>Os dados do seu bicho num só lugar.</div></li>
        <li><span class="tile" style="--c:{VER}">{ic('casa')}</span><div><b>Avisos da causa</b>Novidades de adoção na sua região.</div></li>
      </ul>
    </div>
    <div class="panel framed auth-panel rv rv-s">
      {S('adote', cls='seal form-seal seal-spin', label=False)}
      <div class="tabs" role="tablist"><a class="on" href="#" aria-current="true">{ic('pata')} Sou tutor</a><a href="anuncie.html">{ic('coleira')} Sou empresa</a><a href="admin/">{ic('pin')} Equipe</a></div>
      <h2 class="h3" style="margin:1.4rem 0 .4rem">Avise-me quando abrir</h2>
      <p style="color:var(--mut);margin:0 0 1.2rem">Sem senha por enquanto. Só o seu contato.</p>
      <form class="form" data-db="avisos" data-area="login" data-wa-form="Olá! Quero ser avisado quando o login da Dicanimal abrir.">
        <div class="fl"><label for="en">Seu nome</label><input id="en" name="nome" data-label="Nome" required></div>
        <div class="fl"><label for="ee">E-mail ou WhatsApp</label><input id="ee" name="contato" data-label="Contato" required></div>
        <label class="check"><input type="checkbox" name="consentimento" required> Autorizo a Dicanimal a me avisar sobre a abertura das contas (LGPD).</label>
        <button class="btn btn-dam btn-block" type="submit">Quero ser avisado {ARROW}</button>
        <p class="ok-msg" data-ok hidden>{CHECK} Recebido! Continue no WhatsApp que acabou de abrir.</p>
      </form>
    </div>
  </div>
  {curve(MAR, 'b')}
</section>
'''
    return page('Entrar · Dicanimal', 'Sua conta Dicanimal: favoritos, perfil do pet e avisos da causa. Em breve.', 'entrar', body)


# ------------------------------------------------------------------ EM BREVE (frentes)
SOONS = {
    'revista': dict(title='Revista Dicanimal', h1='A revista que começou tudo <em>está voltando.</em>', color=CAR, bg='bg-car', dark=False, sk='revista', stk='desde o começo',
                    lead='Dicas, notícias e histórias para quem ama bicho. A herança editorial da Dicanimal ganha casa nova, no digital.',
                    feats=[('Dicas de cuidado', 'Saúde, alimentação, comportamento e rotina, com informação revisada.', 'saude', PET),
                           ('Histórias e notícias', 'O que acontece no universo pet da região, contado com afeto.', 'revista', DAM),
                           ('Acervo da revista', 'Edições e matérias que marcaram mais de dez anos de Dicanimal.', 'estrela', VER)]),
    'adote': dict(title='Adote', h1='Ele não precisa de raça. <em>Precisa de um lar.</em>', color=DAM2, bg='bg-ver', dark=True, sk='adocao', stk='não compre, adote!',
                  lead='O espaço da causa: adoção responsável e conscientização, sempre com respeito e sem apelo ao sofrimento.',
                  feats=[('Histórias de adoção', 'Encontros que deram certo, contados com alegria e respeito.', 'coracao', DAM),
                         ('Rede de protetores', 'Conexão com quem já faz o trabalho de resgate e cuidado. Formato a definir com a equipe.', 'social', PET),
                         ('Guarda responsável', 'Conteúdo para quem quer adotar com consciência e preparo.', 'casa', CAR)]),
    'store': dict(title='Store Dicanimal', h1='Uma Store, <em>dois catálogos.</em>', color=DAM, bg='bg-deep', dark=True, sk='store', stk='em preparação',
                  lead='Produtos físicos para pets e tutores e produtos digitais como e-books e guias. Pedidos e pagamento pelo WhatsApp.',
                  feats=None),
    'kids': dict(title='Dicanimal Kids', h1='Histórias para quem <em>cresce com bicho.</em>', color=PET, bg='bg-pet', dark=True, sk='kids', stk='para os pequenos',
                 lead='Livros e histórias que ensinam, desde cedo, o cuidado e o respeito pelos animais.',
                 feats=[('Livros e histórias', 'Personagens e aventuras com o jeito Dicanimal.', 'revista', DAM),
                        ('Atividades', 'Brincadeiras que ensinam cuidado e responsabilidade.', 'estrela', CAR),
                        ('Leitura em família', 'Momentos para ler junto e conversar sobre bichos.', 'coracao', VER)]),
}


def soon_page(key):
    d = SOONS[key]
    fronts = [(h, l, k, i, c, ds) for (h, l, k, i, c, ds) in SOON if k != key]
    others = ''.join(f'<a class="card other rv" style="--c:{c};--d:{n}" href="{h}"><span class="tile" style="--c:{c}">{ic(i)}</span><div><b>{l}</b><span>{ds}</span></div>{ARROW}<span class="bar"></span></a>' for n, (h, l, k, i, c, ds) in enumerate(fronts))
    others += f'<a class="card other rv" style="--c:{VER};--d:3" href="guia.html"><span class="tile" style="--c:{VER}">{ic("pin")}</span><div><b>Guia Animal <span class="chip chip-ver" style="padding:.25rem .5rem;font-size:.6rem"><span class="dot"></span>no ar</span></b><span>Profissionais e serviços pet</span></div>{ARROW}<span class="bar"></span></a>'
    if d['feats']:
        cards = ''.join(f'<div class="card why rv" data-tilt style="--c:{c};--d:{k}">{paw("pw-wm")}<span class="tile" style="--c:{c}">{ic(i)}</span><h3>{t}</h3><p>{ds}</p><span class="badge-soon">em breve</span><span class="bar"></span></div>' for k, (t, ds, i, c) in enumerate(d['feats']))
        mid = f'''<section class="sec bg-mar">
  {trail(6, 70, 16, 4, 10)}
  <div class="wrap">
    {sec_head('01', 'O que vem aí', f'O que você vai encontrar <em>na {d["title"].split()[0]}.</em>')}
    <div class="grid g3">{cards}</div>
  </div>
</section>'''
    else:
        mid = f'''<section class="sec bg-mar">
  {trail(6, 70, 16, 4, 10)}
  <div class="wrap">
    {sec_head('01', 'Dois catálogos', 'Físicos e digitais, <em>uma só Store.</em>', 'A Store começa do zero, com curadoria da equipe. O catálogo e os preços entram pelo painel.')}
    <div class="grid g2">
      <article class="catalog bg-pet on-dark rv" data-tilt>
        {S('store', cls='seal cat-seal seal-spin', label=False)}{wmark('l', '')}
        <span class="chip chip-glass">Catálogo 1</span><h3>Produtos físicos</h3><p>Roupas e acessórios para pets e tutores, com a identidade Dicanimal.</p>
        <ul class="ticks on"><li><span class="ck">{CHECK}</span>Vitrine com fotos e tamanhos</li><li><span class="ck">{CHECK}</span>Pedido direto pelo WhatsApp</li></ul>
        <span class="badge-soon">em breve</span>
      </article>
      <article class="catalog bg-car rv" id="digitais" data-tilt style="--d:1">
        {S('digital', cls='seal cat-seal seal-spin', label=False)}{wmark('l', '')}
        <span class="chip">Catálogo 2</span><h3>Produtos digitais</h3><p>E-books e guias produzidos pelo time editorial da Dicanimal.</p>
        <ul class="ticks"><li><span class="ck">{CHECK}</span>Conteúdo com a curadoria da Revista</li><li><span class="ck">{CHECK}</span>Entrega digital após o pedido</li></ul>
        <span class="badge-soon">em breve</span>
      </article>
    </div>
  </div>
</section>'''
    body = f'''
{phero(d['bg'], crumbs([(d['title'], None)]), f'{d["title"]} · em breve', d['h1'], d['lead'],
       f'<div class="seal-spin">{S(d["sk"])}</div><span class="sticker dam stk-a">{d["stk"]}</span>', MAR, dark=d['dark'],
       extra=f'<div class="soon-status rv"><span class="badge-soon">em breve</span><span>Estrutura pronta · conteúdo em preparação</span></div>')}

{mid}

{ribbon(RIB_MAIN, 'car', rev=True)}

<section class="sec bg-carl">
  {wmark('r', 'drift')}
  <div class="wrap notify-wrap">
    <div class="rv">
      <p class="eyebrow">Seja o primeiro a saber</p>
      <h2 data-split>Avisamos você <em>quando abrir.</em></h2>
      <p class="lead">Deixe seu contato e a equipe Dicanimal avisa assim que a {d['title']} estiver no ar.</p>
    </div>
    <form class="notify rv rv-s" data-db="avisos" data-area="{key}" data-wa-form="Olá! Quero ser avisado quando a {d['title']} abrir.">
      <label class="sr" for="nt">Seu e-mail ou WhatsApp</label><input id="nt" name="contato" data-label="Contato" placeholder="Seu e-mail ou WhatsApp" required>
      <button class="btn btn-dam" type="submit">Quero ser avisado {ARROW}</button>
      <label class="check nt-check"><input type="checkbox" name="consentimento" required> Autorizo a Dicanimal a me avisar sobre a abertura (LGPD).</label>
      <p class="ok-msg" data-ok hidden>{CHECK} Recebido!</p>
    </form>
  </div>
</section>

<section class="sec bg-mar tight">
  <div class="wrap">
    {sec_head('', 'Enquanto isso', 'Explore outras portas <em>do universo.</em>')}
    <div class="grid g4 others">{others}</div>
  </div>
</section>
'''
    return page(f'{d["title"]} · Dicanimal — em breve', d['lead'], key, body)


def em_breve():
    body = f'''
<section class="sec bg-pet on-dark soon-generic">
  {rings()}{lights(('car', '60%', '-10%', '520px'), ('dam', '-10%', '60%', '360px'))}{wmark('r', 'drift')}{trail(7, 6, 86, 8, -5)}
  <div class="wrap center">
    <div class="sg-seal rv rv-s"><div class="seal-spin">{seal(t="Em breve", i="desperta", s="r", bg=CAR, fg=PET2, ac=DAM)}</div></div>
    <p class="eyebrow rv" style="justify-content:center"><span data-area>Esta área</span> · em breve</p>
    <h1 data-split>Estamos preparando <em>com todo o cuidado.</em></h1>
    <p class="lead rv" style="margin-inline:auto">A estrutura já existe. Em breve este espaço ganha vida, conteúdo e muito carinho.</p>
    <div class="rv" style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center;margin-top:1.6rem"><a class="btn btn-dam" href="index.html">Voltar ao início {ARROW}</a><a class="btn btn-glass" data-wa="Olá! Quero ser avisado quando essa área da Dicanimal abrir.">{WA} Quero ser avisado</a></div>
  </div>
</section>
'''
    return page('Em breve · Dicanimal', 'Estamos preparando esta área do universo Dicanimal.', '', body, noindex=True, data=False)


def notfound():
    body = f'''
<section class="sec bg-carl soon-generic">
  {wmark('r', 'drift')}{trail(8, 4, 80, 12, -6)}
  <div class="wrap center">
    <div class="e404 rv rv-s"><span>4</span><span class="e404-sym">{sym_live()}</span><span>4</span></div>
    <p class="hand rv" style="font-size:2.2rem;color:var(--dam);margin:0">ops, farejamos errado!</p>
    <h1 data-split style="font-size:clamp(2.2rem,5vw,3.6rem)">Essa página <em>não existe.</em></h1>
    <p class="lead rv" style="margin-inline:auto">Talvez o endereço tenha mudado. Que tal voltar pelo começo?</p>
    <div class="rv" style="display:flex;gap:.8rem;flex-wrap:wrap;justify-content:center;margin-top:1.6rem"><a class="btn btn-pet" href="/index.html">Ir para o início {ARROW}</a><a class="btn btn-car" href="/guia.html">{ic('pin')} Abrir o Guia</a></div>
  </div>
</section>
'''
    return page('Página não encontrada · Dicanimal', 'Página não encontrada.', '', body, base='/', noindex=True, data=False)


# ------------------------------------------------------------------ PAINEL (shell)
def admin():
    base = '../'
    nav = [('#inicio', 'Visão geral', 'casa', ''), ('#parceiros', 'Parceiros', 'pin', ''), ('#leads', 'Leads (CRM)', 'celular', ''),
           ('#categorias', 'Categorias', 'estrela', ''), ('#planos', 'Planos', 'coleira', ''), ('#avisos', 'Lista de espera', 'desperta', ''),
           ('#equipe', 'Equipe', 'social', ''), ('#auditoria', 'Auditoria', 'revista', 'admin')]
    navh = '<small>Operação</small>' + ''.join(f'<a href="{h}"{" class=on" if k == 0 else ""}>{ic(i)} {l}</a>' for k, (h, l, i, o) in enumerate(nav[:3]))
    navh += '<small>Gestão</small>' + ''.join(f'<a href="{h}"{f" data-only={o}" if o else ""}>{ic(i)} {l}</a>' for h, l, i, o in nav[3:])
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
    return html


def pages():
    out = [('guia.html', guia()), ('parceiro.html', parceiro()), ('mapa.html', mapa()), ('anuncie.html', anuncie()),
           ('minha-historia.html', historia()), ('entrar.html', entrar()), ('em-breve.html', em_breve()), ('404.html', notfound()),
           ('admin/index.html', admin())]
    for k in SOONS:
        out.append((f'{k}.html', soon_page(k)))
    return out

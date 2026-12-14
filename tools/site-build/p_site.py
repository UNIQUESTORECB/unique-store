# -*- coding: utf-8 -*-
"""Site público Dicanimal v3. Gera todas as páginas públicas."""
import re
from ui import *

PIN = 'M23 0C10.3 0 0 10.1 0 22.6 0 39.5 23 58 23 58s23-18.5 23-35.4C46 10.1 35.7 0 23 0z'


def cat_opts(first='Qualquer categoria'):
    return f'<option value="">{first}</option>' + ''.join(f'<option value="{k}">{n}</option>' for k, n, *_ in CATS)


def search_card(idp='h', local=False):
    loc = ' data-local' if local else ''
    return f'''<form class="search" data-search{loc} role="search" aria-label="Buscar no Guia Animal" id="busca">
  <label class="sf"><span class="sf-ic">{ic('focinho')}</span><span class="sf-t"><span class="sf-l">O que você procura</span><input id="{idp}q" name="q" placeholder="Veterinário, banho e tosa…" autocomplete="off" enterkeyhint="search"></span></label>
  <label class="sf"><span class="sf-ic">{ic('pin')}</span><span class="sf-t"><span class="sf-l">Onde</span><input id="{idp}o" name="onde" placeholder="Sua cidade" autocomplete="address-level2"></span></label>
  <button class="btn btn-dam" type="submit"><span>Buscar</span>{ARROW}</button>
</form>'''


def aviso_form(area, title, txt, button='Quero ser avisado', guia=False, dark=False):
    extra = ''
    if guia:
        extra = (f'<div class="row2"><label class="fl"><span>Categoria</span><select name="categoria">{cat_opts()}</select></label>'
                 f'<label class="fl"><span>Cidade</span><input name="cidade" placeholder="Sua cidade" required></label></div>')
    return f'''<form class="form form-aviso{' on-dark' if dark else ''}" data-form="aviso" data-area="{area}" novalidate>
  <div class="form-h"><h3>{title}</h3><p>{txt}</p></div>
  {extra}
  <div class="row2"><label class="fl"><span>Seu nome</span><input name="nome" autocomplete="given-name" placeholder="Como podemos te chamar"></label>
  <label class="fl"><span>E-mail ou WhatsApp</span><input name="contato" required minlength="5" autocomplete="email" placeholder="Para avisarmos você"></label></div>
  {consent('Autorizo a Dicanimal a me avisar sobre isso.')}
  <button class="btn btn-dam" type="submit"><span>{button}</span>{ARROW}</button>
  {ok_box('Pronto, você está na lista.', 'A equipe Dicanimal avisa assim que tiver novidade. Nada de spam.')}
</form>'''


def steps(items, cls=''):
    li = ''.join(f'<li data-r style="--d:{k}"><span class="st-n">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for k, (t, d, i) in enumerate(items))
    return f'<ol class="steps {cls}"><svg class="steps-line" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 10 100"><path d="M5 0 V100"/></svg>{li}</ol>'


def cat_tiles():
    return ''.join(f'<a class="cat" data-r style="--c:{c};--d:{k}" href="guia.html?cat={key}"><span class="tile">{ic(i)}</span><b>{n}</b><small>{s}</small>{ARROW}</a>'
                   for k, (key, n, s, i, c) in enumerate(CATS))


def demo_card(name='dalmata', title='Seu negócio aqui', cat='Pet shop', icon='sacola', color=DAM2):
    return f'''<article class="partner is-demo" style="--c:{color}">
  <div class="ph">{pic(name, '', sizes='(max-width:700px) 92vw, 380px')}<span class="flag">{paw()} Demonstração</span></div>
  <div class="bd"><span class="cat-l">{ic(icon)} {cat}</span><h3>{title}</h3>
  <p class="meta">{ic('pin')} Bairro · Cidade</p>
  <div class="pft"><a class="btn btn-ver btn-s" href="parceiro.html">{WA}<span>WhatsApp</span></a><a class="btn btn-ghost btn-s" href="parceiro.html"><span>Perfil</span></a></div></div>
  <span class="bar"></span>
</article>'''


# ================================================================ HOME
def home():
    fronts = [
        ('guia.html', 'Guia Animal', 'Profissionais e serviços pet, com perfis revisados pela equipe.', S('parceiro', cls='seal', label=False), VER, 'no ar'),
        ('adote.html', 'Adote', 'Animais esperando um lar, protetores e ONGs. A causa no centro.', S('adocao', cls='seal', label=False), DAM, 'no ar'),
        ('perdidos.html', 'Perdidos e achados', 'Avisos revisados para ajudar cada pet a voltar para casa.', S('adote', cls='seal', label=False), CAR, 'no ar'),
        ('revista.html', 'Revista', 'A herança editorial de mais de dez anos, agora no digital e aberta a quem lê.', S('revista', cls='seal', label=False), PET3, 'no ar'),
        ('store.html', 'Store', 'Uma Store, dois catálogos: produtos físicos e digitais.', S('store', cls='seal', label=False), DAM2, 'em preparação'),
        ('kids.html', 'Kids', 'Histórias que ensinam, desde cedo, o cuidado com os bichos.', S('kids', cls='seal', label=False), PET, 'em preparação'),
    ]
    fr = ''.join(f'<a class="front" href="{h}" style="--c:{c}"><span class="front-s">{s}</span><span class="st{" st-live" if st == "no ar" else ""}"><i></i>{st}</span><h3>{t}</h3><p>{d}</p><span class="go">{"Explorar" if st == "no ar" else "Ver o que vem"} {ARROW}</span></a>' for h, t, d, s, c, st in fronts)
    words = ['veterinários', 'banho e tosa', 'pet shops', 'adestradores', 'hospedagem']
    rot = ''.join(f'<span>{w}</span>' for w in words)
    body = f'''
<section class="hero band-car">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-g">
    <div class="hero-txt">
      {kick('O Universo Pet · desde a revista')}
      <h1 data-r>O guia de quem <em>cuida do seu pet.</em></h1>
      <p class="rot" data-r aria-label="Encontre veterinários, banho e tosa, pet shops, adestradores e hospedagem perto de você">
        <span aria-hidden="true">Encontre</span> <span class="rot-w" aria-hidden="true" data-rot>{rot}</span><span aria-hidden="true">perto de você.</span>
      </p>
      <p class="lead" data-r>Profissionais e serviços pet indicados por quem informa quem ama bicho há mais de dez anos. Contato direto, sem intermediário.</p>
    </div>
    <div class="hero-vis">{dframe('corgi', 'Corgi piscando, de coleira azul com a medalha do símbolo Dicanimal', 'dfr-hero', eager=True)}</div>
    <div class="hero-search" data-r>{search_card('h')}
      <nav class="quick" aria-label="Atalhos">{''.join(f'<a href="guia.html?cat={k}">{ic(i)}{n}</a>' for k, n, s, i, c in CATS[:4])}</nav>
    </div>
  </div>
  {curve(MAR, 'd')}
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('Guia Animal')}<h2 data-r>Comece pelo que o seu pet <em>precisa hoje.</em></h2>
    <p class="lead" data-r>Seis portas de entrada para o Guia. A lista cresce junto com a rede de parceiros.</p></div>
    <div class="cats">{cat_tiles()}</div>
  </div>
</section>

<section class="sec band-carl">
  {wm('l')}
  <div class="wrap g-split">
    <div class="sh">{kick('Como funciona')}<h2 data-r>Do “preciso de ajuda” ao <em>contato direto.</em></h2>
    <p class="lead" data-r>Sem cadastro, sem comissão e sem letra miúda para o tutor.</p></div>
    {steps([('Busque', 'Diga o que procura e onde. O Guia e o Mapa mostram quem atende perto de você.', 'focinho'),
            ('Compare com confiança', 'Perfis revisados pela equipe. Patrocinado aparece sempre identificado.', 'coracao'),
            ('Fale direto', 'Um toque e você conversa com o profissional, sem intermediário.', 'celular')])}
  </div>
  {curve(PET, 'w')}
</section>

<section class="sec band-pet cause">
  <div class="wrap g-split g-rev">
    <div class="cause-vis">{dframe('poodle', 'Poodle sorridente de chapéu de palha com flores e bandana azul do símbolo Dicanimal', 'dfr-cause')}
      <div class="cause-seal" data-r>{S('adocao', cls='seal seal-turn', label=False)}</div></div>
    <div>
      {kick('A causa no centro', 'k-light')}
      <h2 data-r>Ele não precisa de raça. <em>Precisa de um lar.</em></h2>
      <p class="lead" data-r>A adoção responsável é o coração da Dicanimal. Informação para adotar com preparo, sempre com respeito e sem apelo ao sofrimento.</p>
      <ul class="ticks" data-r><li>{CHECK}Antes de adotar: tempo, espaço e custos reais</li><li>{CHECK}Histórias de quem adotou, contadas com alegria</li><li>{CHECK}Ponte com quem já faz o trabalho de proteção</li></ul>
      <div class="acts" data-r>{btn('Conhecer a causa', 'adote.html', 'dam')}</div>
    </div>
  </div>
  {curve(MAR, 'r')}
</section>

<div class="words" aria-hidden="true"><div class="words-trk" data-words><span>Informação</span>{paw()}<em>cuidado</em>{paw()}<span>afeto</span>{paw()}<em>adoção responsável</em>{paw()}<span>Informação</span>{paw()}<em>cuidado</em>{paw()}<span>afeto</span>{paw()}</div></div>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('O universo Dicanimal')}<h2 data-r>Uma marca, <em>seis portas.</em></h2>
    <p class="lead" data-r>A marca-mãe assina tudo e cada frente tem o seu selo. Guia, Adote, Perdidos e achados e Revista já estão abertos; Store e Kids chegam com o mesmo cuidado.</p></div>
    <div class="fronts" data-carousel>{fr}</div>
    <div class="car-nav" aria-hidden="true"><button type="button" data-car="-1" aria-label="Anterior">{ARROW}</button><button type="button" data-car="1" aria-label="Próximo">{ARROW}</button></div>
  </div>
</section>

<section class="sec band-cre" id="primeiros">
  <div class="wrap">
    <div class="sh">{kick('Vitrine do Guia')}<h2 data-r>Os primeiros parceiros <em>estão chegando.</em></h2>
    <p class="lead" data-r data-vitrine-note>Cada perfil passa pela revisão da equipe antes de aparecer aqui. Diga o que você procura e avisamos quando estiver no ar.</p></div>
    <div class="grid g3 vitrine" data-vitrine hidden></div>
    <div class="first" data-vitrine-empty>
      <div class="first-demo">{demo_card()}<p class="note">{paw()} Assim cada parceiro aparece para o tutor.</p></div>
      {aviso_form('guia', 'Avise quando houver na minha cidade', 'Escolha a categoria e a cidade. Você recebe um único aviso quando o primeiro perfil for publicado.', guia=True)}
    </div>
  </div>
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="biz" data-r>
      {wm('r')}
      <div class="biz-txt">{kick('Para empresas e profissionais', 'k-light')}
        <h2>Sua empresa no Guia, <em>com selo de confiança.</em></h2>
        <p class="lead">Apareça para quem já está procurando serviços pet na sua região, com a curadoria da equipe Dicanimal.</p>
        <div class="acts">{btn('Quero anunciar', 'anuncie.html', 'dam')}{btn('Ver como funciona', 'anuncie.html#planos', 'line', arrow=False)}</div></div>
      <div class="biz-seal">{S('parceiro', cls='seal seal-turn', label=False)}</div>
    </div>
  </div>
</section>

<section class="sec band-cre heritage">
  <div class="wrap her-g">
    <div class="her-num" data-r><b data-count-to="10">+10</b><span>anos de Dicanimal, desde a revista</span></div>
    <blockquote data-r><p>Informação, cuidado e afeto. <em>Do jeito que todo bicho merece.</em></p><footer>{sym('sym')} Manifesto Dicanimal</footer></blockquote>
    <div data-r>{btn('Conhecer a nossa história', 'minha-historia.html', 'ghost')}</div>
  </div>
</section>
'''
    return page('index.html', 'Dicanimal · O Universo Pet · Guia de profissionais e serviços pet',
                'O guia de quem cuida do seu pet: veterinários, banho e tosa, pet shops, adestramento e hospedagem perto de você, com contato direto. Desde a revista, há mais de dez anos.',
                'home', body, prev_ft=CRE)


# ================================================================ GUIA
def guia_switch(active):
    return (f'<div class="seg" role="tablist" aria-label="Ver como"><a href="guia.html"{" aria-current=page" if active == "lista" else ""}>{ic("revista")}Lista</a>'
            f'<a href="mapa.html"{" aria-current=page" if active == "mapa" else ""}>{ic("pin")}Mapa</a></div>')


def ghero(active, h1, lead):
    return f'''<section class="phero band-pet">
  {wm('r')}
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Guia Animal</span></nav>
    {kick('Guia Animal', 'k-light')}
    <h1 data-r>{h1}</h1>
    <p class="lead" data-r>{lead}</p>
    <div data-r>{guia_switch(active)}</div>
  </div>
  {curve(CARL, 'd')}
</section>'''


RULES = [('Resultado honesto primeiro', 'A busca mostra quem atende o que você procura, na sua região. Relevância antes de qualquer destaque.', S('parceiro', cls='seal', label=False, t='Busca orgânica', i='pin', bg=CAR, fg=PET2, ac=MAR, s='c')),
         ('Patrocinado sempre identificado', 'Quem paga por destaque ganha visibilidade, mas o rótulo está sempre ali.', S('parceiro', cls='seal', label=False, t='Patrocinado', i='estrela', bg=DAM, fg=PET2, ac=MAR, s='r')),
         ('Selo só depois da revisão', 'Cada perfil passa pela equipe antes de ir ao ar. O selo é conquistado, não comprado.', S('parceiro', cls='seal', label=False, t='Revisado pela equipe', i='coracao', bg=VER, fg=MAR, ac=DCL, s='c'))]


def rules():
    return ''.join(f'<div class="rule" data-r style="--d:{k}"><span class="rule-s">{s}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, s) in enumerate(RULES))


def guia():
    tabs = f'<button type="button" data-f="todas" aria-selected="true">{ic("pata")}Todas</button>' + ''.join(f'<button type="button" data-f="{k}" aria-selected="false">{ic(i)}{n}</button>' for k, n, s, i, c in CATS)
    body = f'''
{ghero('lista', 'Encontre quem cuida, <em>perto de você.</em>', 'Veterinários, pet shops, banho e tosa, adestradores e hospedagem. Perfis revisados pela equipe Dicanimal e contato direto.')}

<section class="sec band-carl guia-sec">
  <div class="wrap">
    <div class="toolbar" data-r>{search_card('g', local=True)}
      <div class="tabs-wrap"><div class="tabs" data-tabs role="tablist" aria-label="Categorias">{tabs}</div></div>
      <div class="selects"></div>
    </div>
    <div class="result-info" data-results hidden><b><span data-count>0</span> perfis</b><span class="legend"><span><i style="background:var(--dam)"></i>Patrocinado</span><span><i style="background:var(--ver)"></i>Revisado pela equipe</span></span></div>
    <div class="grid g3" data-guide></div>
    <div class="empty" data-empty hidden>{S('adote', cls='seal', label=False)}<h3>Ninguém com esse filtro… ainda.</h3><p>O Guia cresce junto com a rede de parceiros. Peça um aviso abaixo ou indique uma empresa.</p>
      <div class="acts"><button class="btn btn-pet btn-s" type="button" data-reset><span>Ver todos</span></button><a class="btn btn-ghost btn-s" href="anuncie.html"><span>Indicar uma empresa</span></a></div></div>
    <div class="first" data-guide-first>
      <div class="first-txt">
        <h2 data-r>Os primeiros perfis <em>estão em revisão.</em></h2>
        <p class="lead" data-r>Cada parceiro é conferido pela equipe antes de aparecer aqui. Peça um aviso e saiba assim que houver quem atenda na sua cidade.</p>
        <div class="first-demo" data-r>{demo_card('jack', 'Seu negócio aqui', 'Banho e tosa', 'focinho', PET3)}<p class="note">{paw()} Prévia de como cada perfil aparece.</p></div>
      </div>
      {aviso_form('guia', 'Avise quando houver na minha cidade', 'Um único aviso, quando o primeiro perfil da categoria for publicado na sua cidade.', guia=True)}
    </div>
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('Como o Guia funciona')}<h2 data-r>Confiança vem <em>antes</em> do anúncio.</h2></div>
    <div class="rules">{rules()}</div>
  </div>
</section>

{indicar()}

{biz_band()}
'''
    return page('guia.html', 'Guia Animal · Dicanimal · profissionais e serviços pet perto de você',
                'Encontre veterinários, pet shops, banho e tosa, adestramento e hospedagem perto de você no Guia Animal da Dicanimal, com perfis revisados e contato direto.',
                'guia', body)


def indicar():
    from p_comunidade import envio_form, fl, uf_sel, quem
    form = envio_form('indicacao', 'Indicar uma empresa', 'Conhece um bom profissional ou serviço pet? Indique. A equipe entra em contato com a empresa e confere tudo antes de qualquer perfil ir ao ar.',
        f'''<div class="row2">{fl('Nome da empresa ou profissional', 'titulo', req=True, attrs='maxlength="120"')}<label class="fl"><span>Categoria</span><select name="categoria">{cat_opts('Escolha')}</select></label></div>
  <div class="row2">{fl('Cidade', 'cidade', req=True)}{uf_sel()}</div>
  <div class="row2">{fl('Instagram, site ou telefone da empresa', 'referencia')}{fl('Bairro', 'bairro', attrs='maxlength="80"')}</div>
  {fl('Por que você indica', 'texto', 'area', attrs='rows="3" maxlength="1500"', full=True)}
  {quem(public=False)}''', 'Enviar indicação', 'Indicação recebida.', 'Obrigado. A equipe conversa com a empresa antes de qualquer publicação.')
    return f'''<section class="sec band-cre" id="indicar">
  <div class="wrap g-split form-g">
    <div class="sh">{kick('Indique')}<h2 data-r>Conhece alguém <em>que cuida bem?</em></h2>
    <p class="lead" data-r>As indicações ajudam a formar o Guia de cada cidade. Nenhuma empresa aparece sem conversar com a equipe e passar pela revisão.</p></div>
    {form}
  </div>
</section>'''


def biz_band():
    return f'''<section class="sec band-mar sec-t0">
  <div class="wrap">
    <div class="biz" data-r>
      {wm('r')}
      <div class="biz-txt">{kick('Para empresas e profissionais', 'k-light')}
        <h2>Seu negócio <em>no Guia.</em></h2>
        <p class="lead">Perfil completo, presença no Mapa e contato direto com tutores da sua região.</p>
        <div class="acts">{btn('Quero anunciar', 'anuncie.html', 'dam')}</div></div>
      <div class="biz-seal">{S('parceiro', cls='seal seal-turn', label=False)}</div>
    </div>
  </div>
</section>'''


# ================================================================ MAPA
def city_svg():
    blocks = ''
    for r in range(7):
        for c in range(10):
            x, y = 20 + c * 82, 20 + r * 84
            if (r, c) in [(2, 3), (2, 4), (3, 3), (3, 4)] or (r + c * 3) % 11 == 0:
                continue
            blocks += f'<rect x="{x}" y="{y}" width="{62 if (r + c) % 3 else 54}" height="62" rx="14"/>'
    return f'''<svg class="city" viewBox="0 0 840 620" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <rect width="840" height="620" fill="#E3F1FB"/>
  <path d="M-20 520 C 160 470 260 560 420 520 S 700 430 860 470" fill="none" stroke="#BFE2F7" stroke-width="46" stroke-linecap="round"/>
  <g fill="#fff">{blocks}</g>
  <path d="M262 186h140c14 0 26 12 26 26v116c0 14-12 26-26 26H262c-14 0-26-12-26-26V212c0-14 12-26 26-26z" fill="#D5EEE1"/>
  <g stroke="#fff" stroke-width="16" stroke-linecap="round" fill="none"><path d="M0 268 H840"/><path d="M512 0 V620"/><path d="M0 60 L840 420"/></g>
  <circle cx="512" cy="268" r="150" fill="#15568C" fill-opacity=".06" stroke="#50AEEB" stroke-width="2" stroke-dasharray="4 9" class="radar"/>
</svg>'''


def mapa():
    tabs = f'<button type="button" class="on" data-k="todas">{ic("pata")}Todas</button>' + ''.join(f'<button type="button" data-k="{k}">{ic(i)}{n}</button>' for k, n, s, i, c in CATS)
    body = f'''
{ghero('mapa', 'Veja quem atende <em>na sua região.</em>', 'Mapa e lista andam juntos: escolha a categoria e encontre o parceiro mais perto. É a mesma base do Guia Animal.')}

<section class="sec band-carl map-sec">
  <div class="wrap">
    <div class="map-head" data-r>
      <div class="tabs-wrap"><div class="tabs" aria-label="Categorias">{tabs}</div></div>
      <div class="map-tabs seg" role="tablist"><button type="button" data-view-btn="lista" aria-selected="true">{ic('revista')}Lista</button><button type="button" data-view-btn="mapa" aria-selected="false">{ic('pin')}Mapa</button></div>
    </div>
    <div class="map-wrap" data-view="lista" data-r>
      <ol class="map-list">
        <li class="ml-head"><b>Prévia do mapa</b><span>os pontos aparecem quando os primeiros parceiros forem publicados</span></li>
        <li class="ml-empty">{S('parceiro', cls='seal', label=False, t='Mapa de especialistas', i='pin', bg=PET, fg=MAR, ac=DAM, s='r')}<p>Nenhum ponto publicado ainda. Peça um aviso para a sua cidade.</p><a class="btn btn-pet btn-s" href="#aviso"><span>Quero ser avisado</span></a></li>
      </ol>
      <div class="map-canvas">
        {city_svg()}
        <div class="map-ui"><button type="button" aria-label="Aproximar">+</button><button type="button" aria-label="Afastar">−</button><button type="button" aria-label="Minha localização">{ic('pin')}</button></div>
        <div class="map-note">{sym('sym')}<span><b>Mapa em preparação</b>com geolocalização, assim que a base de parceiros estiver no ar</span></div>
      </div>
    </div>
  </div>
</section>

<section class="sec band-mar" id="aviso">
  <div class="wrap g-split">
    <div class="sh">{kick('Perto de você')}<h2 data-r>Um mapa pensado <em>para o tutor.</em></h2>
      <ul class="ticks" data-r><li>{CHECK}Pins por categoria, com a lista ao lado</li><li>{CHECK}Perfil, WhatsApp e rota a partir de cada ponto</li><li>{CHECK}Só perfis publicados e revisados pela equipe</li></ul></div>
    {aviso_form('mapa', 'Avise quando houver na minha cidade', 'Um único aviso, quando o primeiro ponto da categoria entrar no mapa.', guia=True)}
  </div>
</section>

{biz_band()}
'''
    return page('mapa.html', 'Mapa de especialistas · Dicanimal · quem atende na sua região',
                'Veja no mapa veterinários, pet shops, banho e tosa e outros serviços pet perto de você. Mesma base do Guia Animal da Dicanimal.',
                'guia', body, leaflet=True)


# ================================================================ PARCEIRO
def parceiro():
    serv = ['Banho', 'Tosa higiênica', 'Tosa na tesoura', 'Hidratação', 'Corte de unhas', 'Busca e entrega']
    chips = ''.join(f'<span class="svc">{ic("pata")}{s}</span>' for s in serv)
    hrs = ''.join(f'<div><span>{d}</span><b>{h}</b></div>' for d, h in [('Segunda a sexta', '08h às 18h'), ('Sábado', '08h às 13h'), ('Domingo', 'fechado')])
    body = f'''<div data-perfil>
<div class="demo-bar ex-only"><div class="wrap"><span>{sym('sym')}<b>Perfil de demonstração.</b> É assim que a sua empresa aparece no Guia.</span><a class="btn btn-dam btn-s" href="anuncie.html"><span>Quero o meu</span>{ARROW}</a></div></div>
<section class="pf-hero band-car">
  <div class="wrap pf-hg">
    <div class="pf-cov">{dframe('jack', 'Cão de gorro e cachecol azuis, com óculos', 'dfr-pf')}<img data-pf="cover" class="pf-cover-img" alt="" hidden></div>
    <div class="pf-card" data-r>
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<a href="guia.html">Guia</a>{paw()}<span data-pf="crumb-cat"><span>Banho e tosa</span></span></nav>
      <div class="pf-top"><div class="mono" style="--c:{PET3}" data-pf="mono">{ic('focinho')}</div>
      <div class="pf-tags" data-pf="tags"><span class="chip chip-ver">{ic('coracao')} Revisado pela equipe</span></div></div>
      <h1 class="pf-name" data-pf="name">Espaço Banho e Tosa</h1>
      <p class="pf-meta" data-pf="meta">Banho e tosa {ic('pin')} Bairro · Cidade</p>
      <div class="pf-act" data-pf-main><a class="btn btn-ver" data-pf-wa href="#" data-demo>{WA}<span>Falar no WhatsApp</span></a><a class="btn btn-ghost" href="#" data-pf-rota data-demo>{ic('pin')}<span>Como chegar</span></a></div>
    </div>
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar pf-body">
  <div class="wrap pf-grid">
    <div class="pf-main">
      <article class="box" data-r>
        <p class="box-k">Sobre</p>
        <h2 class="h3" data-pf="about-title">Banho e tosa com calma, no tempo do seu pet.</h2>
        <div class="pf-about"><p data-pf="about">Aqui o parceiro apresenta seus serviços, o jeito de atender e o que torna o espaço especial. O texto real é escrito com a empresa e revisado pela equipe Dicanimal antes de ir ao ar.</p></div>
        <div class="svcs" data-pf="svcs">{chips}</div>
      </article>
      <article class="box" data-pf="gal-card" data-r>
        <p class="box-k">Galeria</p>
        <div class="gal" data-pf="gal">{pic('poodle', '', sizes='300px')}{pic('chihuahua', '', sizes='300px')}{pic('basset', '', sizes='300px')}</div>
      </article>
      <article class="box trust" data-pf="trust" data-r>
        <span class="trust-s">{S('parceiro', cls='seal seal-turn', label=False)}</span>
        <div><p class="box-k">Selo de parceiro</p><h2 class="h3">O que o selo garante</h2>
        <ul class="ticks"><li>{CHECK}Dados conferidos pela equipe Dicanimal</li><li>{CHECK}Contato e endereço verificados</li><li>{CHECK}Patrocínio sempre identificado</li></ul></div>
      </article>
    </div>
    <aside class="pf-side">
      <div class="box" data-r><p class="box-k">Contato</p>
        <div class="info" data-pf="info">
          <div class="it"><span class="tile" style="--c:{VER}">{ic('celular')}</span><div><b>WhatsApp</b><span>direto com a empresa</span></div></div>
          <div class="it"><span class="tile" style="--c:{PET}">{ic('pin')}</span><div><b>Endereço</b><span>com rota pelo mapa</span></div></div>
        </div>
        <div class="mini-map" data-pf="minimap">{city_svg()}<span class="mm-pin">{ic('pin')}</span></div>
      </div>
      <div class="box" data-pf="hours-card" data-r><p class="box-k">Horários</p><div class="hours" data-pf="hours">{hrs}</div></div>
    </aside>
  </div>
</section>

<section class="sec band-carl" data-pf="others-sec" hidden>
  <div class="wrap"><div class="sh">{kick('Mais perto de você')}<h2>Outros parceiros <em>da região.</em></h2></div>
  <div class="grid g3" data-pf="others"></div></div>
</section>

<div class="sticky-cta" data-sticky hidden><a class="btn btn-ver" data-pf-wa href="#" data-demo>{WA}<span>WhatsApp</span></a><a class="btn btn-pet" href="#" data-pf-rota data-demo>{ic('pin')}<span>Como chegar</span></a></div>
</div>
'''
    return page('parceiro.html', 'Perfil no Guia Animal · Dicanimal',
                'Perfil de parceiro no Guia Animal da Dicanimal: serviços, horários, galeria e contato direto.',
                'guia', body, noindex=True, leaflet=True)


# ================================================================ ANUNCIE
def plan(lvl, name, desc, feats, color, i, feat=False):
    lis = ''.join(f'<li>{CHECK}{f}</li>' for f in feats)
    tag = '<span class="plan-tag">Mais escolhido pela equipe</span>' if False else ''
    return f'''<article class="plan{" plan-feat" if feat else ""}" data-r style="--c:{color};--d:{i}">{tag}
  <p class="plan-l"><i></i>{lvl}</p><h3>{name}</h3><p class="plan-d">{desc}</p>
  <div class="price"><b>Sob consulta</b><span>valores apresentados pela equipe no retorno do cadastro</span></div>
  <ul>{lis}</ul>
  <a class="btn {"btn-dam" if feat else "btn-pet"}" href="#cadastro" data-plan="{name}"><span>Escolher {name}</span>{ARROW}</a>
</article>'''


def anuncie():
    why = [('Público certo', 'Quem chega ao Guia já está procurando um serviço pet na região.', 'focinho', PET3),
           ('Contato direto', 'O tutor fala com você, sem intermediário e sem comissão por contato.', 'celular', VER2),
           ('Selo de confiança', 'Perfis revisados pela equipe ganham o selo de parceiro.', 'coracao', DAM2),
           ('Marca com história', 'Mais de dez anos de Dicanimal, desde a revista, falando com quem ama bicho.', 'revista', PET)]
    whyc = ''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, i, c) in enumerate(why))
    plans = (plan('Nível 1', 'Presença', 'Para estar no Guia e ser encontrado.', ['Perfil completo no Guia Animal', 'Uma categoria principal', 'Pin no Mapa de especialistas', 'Botão de contato direto'], PET3, 0)
             + plan('Nível 2', 'Destaque', 'Mais visibilidade e prova social.', ['Tudo do Presença', 'Selo de Destaque no perfil', 'Prioridade na busca da categoria', 'Galeria ampliada', 'Estatísticas básicas de visitas'], DAM, 1, True)
             + plan('Nível 3', 'Premium', 'O topo da sua categoria.', ['Tudo do Destaque', 'Topo da categoria', 'Banner em destaque no Guia', 'Mais de uma unidade', 'Destaque na Home'], VER2, 2))
    faq = [('Quanto custa?', 'Os valores de cada plano são apresentados pela equipe Dicanimal no retorno do seu cadastro, de acordo com a categoria e a região.'),
           ('O pagamento é feito no site?', 'Não. Nenhum pagamento acontece aqui. A equipe conversa com você e combina tudo diretamente.'),
           ('Quem aprova o meu perfil?', 'A equipe Dicanimal. Todo perfil é revisado antes de ir ao ar, e o selo de parceiro só aparece depois dessa revisão.'),
           ('Existe cadastro gratuito?', 'Está prevista uma camada gratuita de cadastro básico no Guia. A equipe explica as condições no retorno.')]
    faqs = ''.join(f'<details class="faq"><summary>{q}<span class="pm" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in faq)
    body = f'''
<section class="phero band-car biz-hero">
  <div class="wrap hero-g">
    <div class="hero-txt">
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Anuncie</span></nav>
      {kick('Para empresas e profissionais pet')}
      <h1 data-r>Apareça para quem <em>já procura por você.</em></h1>
      <p class="lead" data-r>Coloque sua empresa no Guia e no Mapa da Dicanimal e fale direto com tutores da sua região. A equipe monta e revisa o seu perfil.</p>
      <div class="acts" data-r>{btn('Cadastrar minha empresa', '#cadastro', 'dam')}{btn('Ver os planos', '#planos', 'pet', arrow=False)}</div>
    </div>
    <div class="hero-vis">{dframe('beagle', 'Beagle de chapéu e camisa com o símbolo Dicanimal', 'dfr-hero')}</div>
  </div>
  {curve(MAR, 'd')}
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('Por que estar no Guia')}<h2 data-r>Visibilidade com <em>a cara da Dicanimal.</em></h2></div>
    <div class="feats">{whyc}</div>
  </div>
</section>

<section class="sec band-carl" id="planos">
  {wm('r')}
  <div class="wrap">
    <div class="sh sh-c">{kick('Planos')}<h2 data-r>Três níveis, <em>do essencial ao topo.</em></h2>
    <p class="lead" data-r>Benefícios cumulativos: cada plano leva tudo do anterior. Está prevista também uma camada gratuita de cadastro básico.</p></div>
    <div class="plans" data-carousel>{plans}</div>
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar">
  <div class="wrap g-split">
    <div class="sh">{kick('Como funciona')}<h2 data-r>Do cadastro <em>ao perfil no ar.</em></h2></div>
    {steps([('Você se cadastra', 'Preencha os dados da empresa. Leva dois minutos.', 'revista'),
            ('A equipe conversa com você', 'Alinhamos plano, fotos e textos do perfil.', 'celular'),
            ('Seu perfil entra no ar', 'Montamos, revisamos e publicamos no Guia e no Mapa.', 'pin')])}
  </div>
  {curve(PET, 'r')}
</section>

<section class="sec band-pet" id="cadastro">
  <div class="wrap g-split form-g">
    <div>
      {kick('Cadastro de empresa', 'k-light')}
      <h2 data-r>Vamos colocar sua empresa <em>no mapa.</em></h2>
      <p class="lead" data-r>Nenhum pagamento acontece aqui. A equipe Dicanimal retorna o contato para alinhar tudo.</p>
      <div class="faqs" data-r>{faqs}</div>
    </div>
    <form class="form form-lead" data-form="lead" novalidate data-r>
      <div class="form-h"><h3>Dados da empresa</h3><p>Todos os campos com * são obrigatórios.</p></div>
      <div class="row2"><label class="fl"><span>Nome da empresa *</span><input name="empresa" required autocomplete="organization"></label>
      <label class="fl"><span>Seu nome *</span><input name="nome" required autocomplete="name"></label></div>
      <div class="row2"><label class="fl"><span>Categoria</span><select name="categoria">{''.join(f'<option>{n}</option>' for k, n, *_ in CATS)}<option>Outra</option></select></label>
      <label class="fl"><span>Cidade *</span><input name="cidade" required autocomplete="address-level2"></label></div>
      <div class="row2"><label class="fl"><span>WhatsApp *</span><input name="whatsapp" required inputmode="tel" autocomplete="tel" placeholder="(16) 90000-0000"></label>
      <label class="fl"><span>Plano de interesse</span><select name="plano" id="fp"><option>Ainda não sei</option><option>Presença</option><option>Destaque</option><option>Premium</option></select></label></div>
      <label class="fl"><span>Conte um pouco sobre a empresa</span><textarea name="msg" rows="3"></textarea></label>
      {consent('Autorizo o contato da Dicanimal sobre o anúncio e o uso destes dados para esse fim.')}
      <button class="btn btn-dam" type="submit"><span>Enviar cadastro</span>{ARROW}</button>
      {ok_box('Cadastro recebido.', 'A equipe Dicanimal vai entrar em contato pelo WhatsApp informado para alinhar o seu perfil.')}
      <a class="btn btn-ver wa-after" data-wa="Olá! Acabei de cadastrar minha empresa no site da Dicanimal." hidden>{WA}<span>Adiantar a conversa no WhatsApp</span></a>
    </form>
  </div>
  {curve(MAR, 'w')}
</section>
'''
    return page('anuncie.html', 'Anuncie no Guia Animal · Dicanimal · planos para empresas pet',
                'Coloque sua empresa pet no Guia e no Mapa da Dicanimal. Planos Presença, Destaque e Premium, perfil revisado pela equipe e contato direto com tutores.',
                'anuncie', body)


# ================================================================ ADOTE
def adote():
    before = [('Tempo e rotina', 'Passeios, brincadeira, cuidado diário. Um bicho precisa de presença, não só de espaço.', 'desperta'),
              ('Espaço e segurança', 'Casa telada ou quintal seguro, lugar para dormir e para ficar quando você sai.', 'casa'),
              ('Custos reais', 'Alimentação, vacinas, vermífugo, castração e consultas fazem parte do orçamento.', 'saude'),
              ('Compromisso longo', 'Cães e gatos vivem muitos anos. Adotar é uma decisão para a vida inteira do animal.', 'coracao'),
              ('A família toda de acordo', 'Todos da casa precisam querer, inclusive quem vai dividir o espaço.', 'social')]
    bc = ''.join(f'<li class="bf" data-r style="--d:{k}"><span class="tile">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for k, (t, d, i) in enumerate(before))
    coming = [('Histórias de adoção', 'Encontros que deram certo, contados com alegria e respeito.', 'coracao', DAM2),
              ('Rede de protetores', 'Ponte com quem já faz o trabalho de proteção. Formato em definição com a equipe.', 'social', PET),
              ('Guarda responsável', 'Conteúdo para cuidar bem depois da adoção, da chegada em casa à rotina.', 'casa', VER2)]
    cc = ''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p><span class="soon">em preparação</span></div>' for k, (t, d, i, c) in enumerate(coming))
    body = f'''
<section class="phero band-pet adote-hero">
  <div class="wrap hero-g">
    <div class="hero-txt">
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Adote</span></nav>
      {kick('A causa no centro', 'k-light')}
      <h1 data-r>Ele não precisa de raça. <em>Precisa de um lar.</em></h1>
      <p class="lead" data-r>Não compre, adote. A adoção responsável é o coração da Dicanimal: informação para adotar com preparo, sempre com respeito e sem apelo ao sofrimento.</p>
      <div class="acts" data-r>{btn('Antes de adotar', '#antes', 'dam')}</div>
    </div>
    <div class="hero-vis">{dframe('dalmata', 'Dálmata com bandana rosa e coleira azul do símbolo Dicanimal', 'dfr-hero')}
      <div class="cause-seal" data-r>{S('adote', cls='seal seal-turn', label=False)}</div></div>
  </div>
  {curve(MAR, 'd')}
</section>

<section class="sec band-mar" id="antes">
  <div class="wrap g-split">
    <div class="sh sticky-sh">{kick('Antes de adotar')}<h2 data-r>Cinco perguntas <em>para fazer em casa.</em></h2>
    <p class="lead" data-r>Adotar bem começa antes do encontro. Estas são as conversas que evitam devoluções e garantem um lar de verdade.</p></div>
    <ol class="before">{bc}</ol>
  </div>
</section>

<section class="sec band-carl">
  {wm('l')}
  <div class="wrap">
    <div class="sh">{kick('O que vem aí')}<h2 data-r>A Adote <em>está crescendo.</em></h2></div>
    <div class="feats f3">{cc}</div>
  </div>
  {curve(CRE, 'w')}
</section>

<section class="sec band-cre">
  <div class="wrap g-split">
    <div class="sh">{kick('Faça parte')}<h2 data-r>Quer acompanhar <em>a causa de perto?</em></h2>
    <p class="lead" data-r>Protetor, tutor ou alguém que quer adotar: deixe o seu contato e a equipe avisa quando as novidades da Adote estiverem no ar.</p></div>
    {aviso_form('adote', 'Quero acompanhar a Adote', 'Um aviso quando histórias, rede de protetores e conteúdos estiverem no ar.')}
  </div>
</section>
'''
    return page('adote.html', 'Adote · Dicanimal · adoção responsável',
                'Não compre, adote. A causa da Dicanimal: adoção responsável com informação, respeito e preparo. Cinco perguntas para fazer antes de adotar.',
                'adote', body, prev_ft=CRE)


# ================================================================ MINHA HISTÓRIA
def historia():
    tl = [('O começo', 'Começou como revista', 'Nasceu do desejo de informar com carinho e verdade sobre o cuidado animal.', 'revista'),
          ('Crescimento', 'Virou referência', 'A comunidade cresceu e a marca passou a reunir cada vez mais parceiros e leitores.', 'parceiro'),
          ('A causa', 'A adoção no centro', '“Não compre, adote” deixou de ser frase e virou compromisso da marca.', 'adocao'),
          ('Hoje', 'Um universo completo', 'Guia, Mapa, causa, Revista, Store e Kids, tudo ligado ao bem-estar animal.', 'social')]
    items = ''.join(f'<li class="tl-it" data-r style="--d:{k}"><span class="tl-s">{S(sk, label=False)}</span><div class="tl-c"><span class="tl-k">{yr}</span><h3>{t}</h3><p>{d}</p></div></li>' for k, (yr, t, d, sk) in enumerate(tl))
    vals = [('Informação com verdade', 'O que publicamos é para ajudar quem cuida.', 'revista', PET3),
            ('Cuidado e afeto', 'Do jeito que todo bicho merece.', 'coracao', DAM2),
            ('Adoção responsável', 'A causa no centro de tudo o que fazemos.', 'casa', VER2),
            ('Parceiros de confiança', 'Indicamos só quem a equipe conhece e revisa.', 'pin', PET)]
    valc = ''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, i, c) in enumerate(vals))
    body = f'''
<section class="phero band-deep his-hero">
  {wm('r')}
  <div class="wrap his-g">
    <div>
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Minha História</span></nav>
      {kick('Minha História', 'k-light')}
      <h1 data-r>De uma revista <em>a um universo pet.</em></h1>
      <p class="lead" data-r>Mais de dez anos dedicados a quem ama os animais. Esta é a história que nos trouxe até aqui, e que segue sendo escrita.</p>
    </div>
    <div class="his-sym" data-r>{sym('sym-big', live=True)}</div>
  </div>
  {curve(CRE, 'd')}
</section>

<section class="sec band-cre manifesto">
  <div class="wrap">
    <p class="mf-1" data-r>Nascemos revista.</p>
    <p class="mf-2" data-r>Crescemos <em>universo.</em></p>
  </div>
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh sh-c">{kick('Linha do tempo')}<h2 data-r>Cada capítulo <em>com um selo.</em></h2></div>
    <ol class="tl"><svg class="tl-line" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 10 100"><path d="M5 0 V100"/></svg>{items}</ol>
  </div>
  {curve(PET, 'r')}
</section>

<section class="sec band-pet">
  <div class="wrap g-split founder">
    <div class="fc" data-r data-tilt>{sym('fc-sym')}<span class="fc-k">Quem faz</span><h3>Paula Donnini Mancini</h3><p>Fundadora da Dicanimal</p></div>
    <div>{kick('Quem está por trás', 'k-light')}<h2 data-r>Uma história feita <em>por quem ama bicho.</em></h2>
    <p class="lead" data-r>A Dicanimal nasceu do trabalho de quem acredita que informação de qualidade muda a vida dos animais e das famílias que cuidam deles.</p></div>
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('O que nos guia')}<h2 data-r>Quatro compromissos, <em>um só jeito.</em></h2></div>
    <div class="feats">{valc}</div>
    <div class="acts acts-c" data-r>{btn('Explorar o Guia', 'guia.html', 'dam')}{btn('Conhecer a causa', 'adote.html', 'ghost', arrow=False)}</div>
  </div>
</section>
'''
    return page('minha-historia.html', 'Minha História · Dicanimal · de uma revista a um universo pet',
                'A história da Dicanimal: mais de dez anos de revista, cuidado e afeto, agora um universo pet com a adoção responsável no centro.',
                'historia', body)


# ================================================================ O QUE VEM AÍ
def universo():
    blocks = [
        ('revista', 'Revista Dicanimal', 'A revista que começou tudo <em>está voltando.</em>', 'Dicas, notícias e histórias para quem ama bicho. A herança editorial ganha casa nova, no digital.',
         ['Dicas de cuidado, com informação revisada', 'Histórias e notícias do universo pet', 'Acervo de mais de dez anos de revista'], 'revista', 'band-mar', 'basset', 'Basset de suéter azul com listras rosa e o símbolo Dicanimal'),
        ('store', 'Store Dicanimal', 'Uma Store, <em>dois catálogos.</em>', 'Produtos físicos para pets e tutores e produtos digitais, como e-books e guias produzidos pelo time editorial.',
         ['Catálogo de produtos físicos com a identidade Dicanimal', 'Catálogo digital: e-books e guias', 'Pedido direto com a equipe'], 'store', 'band-carl', 'chihuahua', 'Chihuahua de chapéu de caubói azul e bandana do símbolo Dicanimal'),
        ('kids', 'Dicanimal Kids', 'Histórias para quem <em>cresce com bicho.</em>', 'Livros e histórias que ensinam, desde cedo, o cuidado e o respeito pelos animais.',
         ['Livros e histórias com o jeito Dicanimal', 'Atividades que ensinam cuidado', 'Leitura em família'], 'kids', 'band-mar', 'poodle', 'Poodle de chapéu de palha com flores'),
    ]
    sec = ''
    for k, (key, name, h2, lead, feats, sk, band, img, alt) in enumerate(blocks):
        lis = ''.join(f'<li>{CHECK}{f}</li>' for f in feats)
        sec += f'''<section class="sec {band}" id="{key}">
  <div class="wrap g-split{" g-rev" if k % 2 else ""}">
    <div class="uv-vis">{dframe(img, alt, 'dfr-uv')}<span class="uv-seal">{S(sk, cls='seal seal-turn', label=False)}</span></div>
    <div>{kick(name)}<span class="soon" data-r>em preparação</span><h2 data-r>{h2}</h2><p class="lead" data-r>{lead}</p><ul class="ticks" data-r>{lis}</ul></div>
  </div>
</section>'''
    body = f'''
<section class="phero band-deep">
  {wm('r')}
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>O que vem aí</span></nav>
    {kick('O que vem aí', 'k-light')}
    <h1 data-r>As próximas portas <em>do universo.</em></h1>
    <p class="lead" data-r>Revista, Store e Kids estão sendo preparadas com o mesmo cuidado do Guia. Veja o que vem e peça um aviso.</p>
    <nav class="jump" data-r aria-label="Ir para"><a href="#revista">Revista</a><a href="#store">Store</a><a href="#kids">Kids</a><a href="#conta">Conta do tutor</a></nav>
  </div>
  {curve(MAR, 'd')}
</section>
{sec}
<section class="sec band-pet" id="conta">
  <div class="wrap g-split">
    <div>{kick('Conta do tutor', 'k-light')}<span class="soon" data-r>em preparação</span><h2 data-r>Uma conta, <em>o universo inteiro.</em></h2>
    <p class="lead" data-r>Favoritos, perfil do pet e avisos da causa, tudo num só lugar.</p></div>
    <form class="form form-aviso on-dark" data-form="aviso" data-area="universo" novalidate>
      <div class="form-h"><h3>Avise-me quando abrir</h3><p>Escolha o que interessa. Você recebe só esses avisos.</p></div>
      <fieldset class="picks"><legend class="sr">Interesses</legend>
        <label><input type="checkbox" name="int" value="revista" checked><span>Revista</span></label><label><input type="checkbox" name="int" value="store"><span>Store</span></label>
        <label><input type="checkbox" name="int" value="kids"><span>Kids</span></label><label><input type="checkbox" name="int" value="conta"><span>Conta do tutor</span></label></fieldset>
      <div class="row2"><label class="fl"><span>Seu nome</span><input name="nome" autocomplete="given-name"></label>
      <label class="fl"><span>E-mail ou WhatsApp</span><input name="contato" required minlength="5" autocomplete="email"></label></div>
      {consent('Autorizo a Dicanimal a me avisar sobre essas novidades.')}
      <button class="btn btn-dam" type="submit"><span>Quero ser avisado</span>{ARROW}</button>
      {ok_box('Pronto, você está na lista.', 'Avisamos assim que cada porta abrir.')}
    </form>
  </div>
  {curve(MAR, 'w')}
</section>
'''
    return page('universo.html', 'O que vem aí · Dicanimal · Revista, Store e Kids',
                'As próximas frentes da Dicanimal: Revista, Store com catálogos físico e digital, Kids e a conta do tutor. Peça um aviso.',
                'universo', body)


# ================================================================ PRIVACIDADE
def privacidade():
    body = f'''
<section class="phero band-deep phero-s">
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Privacidade</span></nav>
    {kick('Privacidade', 'k-light')}
    <h1 data-r>Como usamos <em>os seus dados.</em></h1>
  </div>
  {curve(MAR, 'w')}
</section>
<section class="sec band-mar">
  <div class="wrap prose">
    <p class="lead">Este site coleta apenas o que você envia nos formulários, para a finalidade que você escolheu.</p>
    <h2>O que coletamos</h2>
    <ul><li><b>Avisos</b>: nome (opcional), e-mail ou WhatsApp, e o assunto do aviso (por exemplo, categoria e cidade no Guia).</li>
    <li><b>Cadastro de empresa</b>: nome da empresa, seu nome, categoria, cidade, WhatsApp, plano de interesse e a mensagem que você escrever.</li>
    <li><b>Uso do Guia</b>: contagens anônimas de buscas e de visitas a perfis, sem identificar quem buscou.</li></ul>
    <h2>Para que usamos</h2>
    <p>Para enviar o aviso que você pediu e para a equipe Dicanimal retornar o contato sobre o anúncio. Não vendemos nem compartilhamos esses dados com terceiros para publicidade.</p>
    <h2>Com o seu consentimento</h2>
    <p>Todo formulário pede a sua autorização antes do envio. Você pode pedir a qualquer momento para ver, corrigir ou apagar os seus dados.</p>
    <h2>Onde ficam guardados</h2>
    <p>Em banco de dados protegido, acessível apenas pela equipe autorizada da Dicanimal.</p>
    <p class="note">{paw()} Versão inicial deste aviso. O canal oficial para pedidos sobre dados será publicado aqui.</p>
  </div>
</section>
'''
    return page('privacidade.html', 'Privacidade · Dicanimal', 'Como a Dicanimal usa os dados enviados pelos formulários do site.', 'privacidade', body, data=False)


def notfound():
    body = f'''
<section class="phero band-car nf">
  <div class="wrap nf-in">
    <div class="nf-n" data-r><span>4</span>{sym('nf-sym', live=True)}<span>4</span></div>
    <h1 data-r>Essa página <em>não existe.</em></h1>
    <p class="lead" data-r>O endereço pode ter mudado. Comece pelo Guia ou volte ao início.</p>
    <div class="acts acts-c" data-r>{btn('Abrir o Guia', 'guia.html', 'dam')}{btn('Ir para o início', 'index.html', 'pet', arrow=False)}</div>
  </div>
  {curve(MAR, 'w')}
</section>'''
    html = page('404.html', 'Página não encontrada · Dicanimal', 'Página não encontrada.', '', body, noindex=True, data=False)
    # caminhos absolutos: a 404 é servida em qualquer endereço
    html = re.sub(r'(href|src)="(?!/|https?:|#|mailto:|data:)([^"]+)"', r'\1="/\2"', html)
    html = re.sub(r'(srcset="|, )assets/', r'\1/assets/', html)
    return html.replace('href="/index.html"', 'href="/"')

def pages():
    return [('index.html', home()), ('guia.html', guia()), ('mapa.html', mapa()), ('parceiro.html', parceiro()),
            ('anuncie.html', anuncie()), ('minha-historia.html', historia()),
            ('privacidade.html', privacidade()), ('404.html', notfound())]

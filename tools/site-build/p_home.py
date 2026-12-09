# -*- coding: utf-8 -*-
from comp import *

CATS = [
    ('Veterinária', 'Clínicas e consultórios', 'saude', PET),
    ('Pet shop', 'Produtos e acessórios', 'sacola', DAM),
    ('Banho e tosa', 'Higiene e estética', 'focinho', CAR),
    ('Adestramento', 'Comportamento e educação', 'estrela', VER),
    ('Hospedagem', 'Hotel e creche', 'casa', PET3),
    ('Passeio e day care', 'Rotina e energia', 'pata', DAM2),
]
FRONTS = [
    ('guia.html', 'Guia de parceiros', 'O mapa de quem cuida, com selo de confiança.', 'pin', VER, False),
    ('revista.html', 'Revista', 'Dicas, notícias e histórias. Herança editorial.', 'revista', CAR, True),
    ('adote.html', 'Adote', 'A causa. Adoção e conscientização.', 'casa', DAM2, True),
    ('store.html', 'Store', 'Roupas e acessórios para pets e tutores.', 'sacola', DAM, True),
    ('store.html#digitais', 'E-commerce e digital', 'Loja on-line, e-books e guias digitais.', 'celular', PET3, True),
    ('kids.html', 'Kids', 'Livros e histórias para os pequenos.', 'estrela', PET, True),
]


def cat_tile(name, sub, icon, color, i):
    return (f'<a class="cat rv" style="--c:{color};--d:{i}" href="guia.html?q={name.split()[0]}">'
            f'<span class="tile" style="--c:{color}">{ic(icon)}</span><b>{name}</b><small>{sub}</small></a>')


def front_card(href, name, desc, icon, color, soon, i):
    sl = seal(t=name, i=icon, s='r' if i % 2 else 'c', bg=color, fg=MAR, ac=DCL, cls='seal sl', label=False)
    badge = '<span class="badge-soon">em breve</span>' if soon else '<span class="chip chip-ver"><span class="dot"></span>no ar</span>'
    return (f'<a class="card front rv" data-tilt style="--c:{color};--d:{i}" href="{href}">{sl}'
            f'<div><h3>{name} {badge}</h3><p>{desc}</p><span class="go">{"Conhecer" if soon else "Explorar agora"} {ARROW}</span></div>'
            f'<span class="bar"></span></a>')


def build():
    cats = ''.join(cat_tile(*c, i) for i, c in enumerate(CATS))
    fronts = ''.join(front_card(*f, i) for i, f in enumerate(FRONTS))
    body = f'''
<section class="hero bg-pet on-dark">
  {rings()}{lights(('car', '62%', '-12%', '520px'), ('dam', '-10%', '60%', '380px'))}
  {wmark('l', 'drift')}
  {trail(7, 4, 88, 8, -3)}
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow rv">O Universo Pet · desde a revista</p>
      <h1 data-split>Tudo o que o seu pet ama, <em>num só universo.</em></h1>
      <p class="lead rv" style="--d:3">Encontre <span class="type" data-type="veterinários|banho e tosa|pet shops|adestradores|hospedagem">veterinários</span> perto de você, com contato direto e parceiros conferidos pela equipe Dicanimal.</p>
      <form class="search rv" style="--d:4;margin-top:1.8rem" data-search role="search" aria-label="Buscar no Guia Animal">
        <div class="f">{ic('pin')}<div style="flex:1"><label for="hq">O que você procura</label><input id="hq" name="q" placeholder="Ex.: veterinário, tosa…" autocomplete="off"></div></div>
        <div class="f">{ic('casa')}<div style="flex:1"><label for="ho">Onde</label><input id="ho" name="onde" placeholder="Sua cidade" autocomplete="off"></div></div>
        <button class="btn btn-dam" type="submit">Buscar {ARROW}</button>
      </form>
      <div class="quick rv" style="--d:5">
        <a href="guia.html?q=Veterinária">{ic('saude')} Veterinária</a><a href="guia.html?q=Banho">{ic('focinho')} Banho e tosa</a><a href="guia.html?q=Pet shop">{ic('sacola')} Pet shop</a><a href="mapa.html">{ic('pin')} Ver no mapa</a>
      </div>
      <div class="hero-stats rv" style="--d:6">
        <div class="stat"><b>+10</b><span>anos de história</span></div>
        <div class="stat"><b>6</b><span>frentes num só universo</span></div>
        <div class="stat"><b>1</b><span>causa: adoção responsável</span></div>
      </div>
    </div>
    <div class="hero-vis rv rv-s" style="--d:2">
      <div class="frame"><img src="assets/img/corgi.webp" alt="Corgi sorridente com coleira e medalha Dicanimal" width="733" height="1100" fetchpriority="high"></div>
      <div class="seal-pin seal-spin" style="position:absolute;width:clamp(104px,30%,140px);left:-9%;bottom:14%">{S('adote')}</div>
      <span class="sticker dam" style="position:absolute;right:-4%;top:6%">au au, novidade!</span>
      <div class="float-card a"><span class="tile" style="--c:{VER}">{ic('pin')}</span><div><b>Parceiro certificado</b>selo de confiança Dicanimal</div></div>
    </div>
  </div>
  {curve(CARL, 'a')}
</section>

{ribbon(RIB_MAIN)}

<section class="sec bg-carl has-cb">
  {wmark('r', 'drift')}
  {trail(6, 70, 20, 5, 10)}
  <div class="wrap">
    {sec_head('01', 'Guia Animal', 'Comece pelo que o seu pet <em>precisa hoje.</em>', 'Seis portas de entrada para o Guia. A lista final de categorias é definida com a equipe e cresce junto com a rede de parceiros.')}
    <div class="cats">{cats}</div>
    <p class="note rv" style="margin-top:1.6rem">{paw()} Categorias iniciais em validação com a equipe Dicanimal.</p>
  </div>
  {curve(MAR, 'b')}
</section>

<section class="sec bg-mar">
  <div class="wrap">
    {sec_head('02', 'Como funciona', 'Do “preciso de ajuda” ao <em>contato direto</em> em três passos.', '', center=True)}
    <div class="steps">
      <div class="step rv" style="--d:1"><div class="n">{ic('pin')}<i>1</i></div><div><h3>Busque</h3><p>Diga o que procura e onde. O Guia e o Mapa mostram quem atende perto de você.</p></div></div>
      <div class="step rv" style="--d:2"><div class="n">{ic('coracao')}<i>2</i></div><div><h3>Compare com confiança</h3><p>Perfis revisados pela equipe, com selo de parceiro. Patrocinados sempre identificados.</p></div></div>
      <div class="step rv" style="--d:3"><div class="n">{ic('celular')}<i>3</i></div><div><h3>Fale direto</h3><p>Um toque e você conversa com o parceiro pelo WhatsApp, sem intermediários.</p></div></div>
    </div>
  </div>
</section>

<section class="sec bg-pet on-dark has-cb">
  {lights(('car', '70%', '-10%', '480px'), ('dam', '-8%', '70%', '360px'))}
  {wmark('r', 'drift')}
  <div class="wrap">
    {sec_head('03', 'Uma marca, várias portas', 'Um universo inteiro <em>em volta do bicho.</em>', 'A marca-mãe assina tudo. Cada frente tem o seu selo e a sua cor. O Guia já está no ar; as outras portas estão sendo preparadas com o mesmo cuidado.')}
    <div class="fronts">{fronts}</div>
  </div>
  {curve(MAR, 'c')}
</section>

<section class="sec bg-mar">
  {trail(7, 5, 80, 13, -6)}
  <div class="wrap">
    {sec_head('04', 'Do jeito Dicanimal', 'Nascemos revista. <em>Crescemos universo.</em>', 'Mais de dez anos informando quem ama bicho. Agora a Dicanimal informa, acolhe, indica e vende, com a causa da adoção no centro.')}
    <div class="grid g3">
      <div class="quote-c qc-dam rv" style="--d:1">{paw('pw-wm')}<q>Informação, cuidado e afeto. Do jeito que todo bicho merece.</q><span class="sig">{sym_use('sym', '--dl:#0F3F66;--de:#FBF7F0;--dn:#FBF7F0;--dh:transparent')} Manifesto</span></div>
      <div class="quote-c qc-car rv" style="--d:2">{paw('pw-wm')}<q>Dicanimal. O universo pet num só lugar.</q><span class="sig">{sym_use('sym', '--dl:#0F3F66;--de:#E84393;--dn:#E84393;--dh:transparent')} Assinatura institucional</span></div>
      <div class="quote-c qc-ver rv" style="--d:3">{paw('pw-wm')}<q>Aprecie sem modera<b>CÃO</b>.</q><span class="sig">{sym_use('sym', '--dl:#FBF7F0;--de:#F7B8D4;--dn:#F7B8D4;--dh:transparent')} O clássico da marca</span></div>
    </div>
  </div>
</section>

<section class="sec bg-ver on-dark has-cb">
  {wmark('l', 'drift')}{lights(('car', '60%', '10%', '420px'))}
  {trail(6, 52, 86, 8, -4)}
  <div class="wrap" style="display:grid;grid-template-columns:1.1fr .9fr;gap:3rem;align-items:center" data-stack>
    <div>
      <p class="eyebrow rv">A causa no centro</p>
      <h2 data-split>Ele não precisa de raça. <em>Precisa de um lar.</em></h2>
      <p class="lead rv" style="--d:2">A adoção responsável é o coração da Dicanimal. Em breve, um espaço para conectar protetores, histórias e famílias, sempre com respeito e sem apelo ao sofrimento.</p>
      <div class="rv" style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.6rem;--d:3">
        <a class="btn btn-dam" href="adote.html">{ic('coracao', '', '--acc:#fff')} Conhecer a causa</a>
        <a class="btn btn-glass" data-wa="Olá! Quero apoiar a causa da adoção responsável da Dicanimal.">Quero apoiar</a>
      </div>
    </div>
    <div class="rv rv-s" style="position:relative;justify-self:center;width:min(100%,360px)">
      <div class="seal-spin">{S('adocao')}</div>
      <span class="sticker" style="position:absolute;left:-6%;bottom:6%;transform:rotate(-6deg)">não compre, adote!</span>
      <div class="beat" style="position:absolute;right:0;top:4%;width:74px;height:74px;border-radius:24px;background:#fff;display:grid;place-items:center;padding:14px;color:{PET};box-shadow:var(--sh-3)">{ic('coracao')}</div>
    </div>
  </div>
  {curve(CRE, 'a')}
</section>

<section class="sec bg-cre">
  {wmark('r', 'drift')}
  <div class="wrap">
    {sec_head('05', 'Vitrine do Guia', 'Assim os parceiros <em>aparecem</em> para o tutor.', 'Perfis completos, com selo, categoria, localização e contato direto. Os cartões abaixo são exemplos do layout; os parceiros reais entram pelo painel.')}
    <div class="grid g3" data-vitrine>
      {partner('beagle.webp', 'Clínica Vida Animal', 'Veterinária', 'saude', PET, 'Centro · Araraquara/SP', True, 0)}
      {partner('dalmata.webp', 'Amigo Fiel Pet Shop', 'Pet shop', 'sacola', DAM, 'Vila Xavier · Araraquara/SP', False, 1)}
      {partner('jack.webp', 'Espaço Banho e Tosa', 'Banho e tosa', 'focinho', CAR, 'Fonte · Araraquara/SP', False, 2)}
    </div>
    <div class="center rv" style="margin-top:2.2rem"><a class="btn btn-pet" href="guia.html">Explorar o Guia completo {ARROW}</a></div>
  </div>
</section>

<section class="sec bg-mar">
  <div class="wrap">
    <div class="cta-box bg-car rv rv-s">
      {wmark('r', 'drift')}{trail(6, 4, 90, 9, -6)}
      <div>
        <p class="eyebrow">Para empresas e profissionais</p>
        <h2 data-split>Sua empresa no Guia, <em>com selo de confiança.</em></h2>
        <p class="lead">Apareça para quem já está procurando serviços pet na sua região. Três planos, do essencial ao destaque total, com a curadoria da equipe Dicanimal.</p>
        <div style="display:flex;gap:.8rem;flex-wrap:wrap;margin-top:1.4rem"><a class="btn btn-pet" href="anuncie.html">Ver planos {ARROW}</a><a class="btn btn-white" data-wa="Olá! Quero anunciar minha empresa no Guia da Dicanimal.">{WA} Falar no WhatsApp</a></div>
      </div>
      <div class="sealwrap"><div class="medal">{ic('coleira')}</div><div class="seal-hop">{S('parceiro')}</div></div>
    </div>
  </div>
</section>
'''
    return page('Dicanimal — O Universo Pet · Guia de profissionais e serviços pet',
                'Tudo o que o seu pet ama, num só universo. Encontre veterinários, pet shops, banho e tosa e mais no Guia Animal da Dicanimal, com contato direto.',
                'home', body)


def partner(img, name, cat, icon, color, addr, ad, i, href='parceiro.html', key=None):
    flag = (f'<span class="flag ad">{paw()} Patrocinado</span>' if ad else f'<span class="flag">{paw()} Parceiro</span>')
    sl = S('parceiro', cls='seal seal-mini', label=False) if ad or i % 2 == 0 else ''
    dk = f' data-cat="{key}"' if key else ''
    return f'''<article class="partner rv" style="--c:{color};--d:{i % 3}"{dk}>
  <div class="ph"><img src="assets/img/{img}" alt="" loading="lazy">{flag}{sl}</div>
  <div class="bd">
    <span class="cat-l">{ic(icon)} {cat}</span>
    <h3>{name}</h3>
    <p class="meta">{ic('pin')} {addr}</p>
    <span class="ex-tag">perfil de exemplo</span>
    <div class="pft"><a class="btn btn-ver btn-sm" data-wa="Olá! Encontrei vocês no Guia da Dicanimal.">{WA} WhatsApp</a><a class="btn btn-ghost btn-sm" href="{href}">Perfil</a></div>
  </div><span class="bar"></span>
</article>'''


def pages():
    return [('index.html', build())]

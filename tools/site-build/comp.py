# -*- coding: utf-8 -*-
"""Componentes compartilhados do site Dicanimal (portados do guia de identidade Base 01)."""
import hashlib, json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))

D = json.load(open(os.path.join(HERE, 'icons.json'), encoding='utf-8'))
ICONS = D['icons']
SYMBOL = open(os.path.join(HERE, 'symbol.svg'), encoding='utf-8').read()          # <symbol id="ds" ...>...</symbol>
SYM_INNER = re.sub(r'^<symbol[^>]*>|</symbol>$', '', SYMBOL)
PAW_SYM = ('<symbol id="paw" viewBox="0 0 48 48"><path d="M15 33c0-6.2 4.3-11 9-11s9 4.8 9 11c0 3.5-2.4 5.5-5.2 5.5-1.6 0-2.4-.9-3.8-.9s-2.2.9-3.8.9C17.4 38.5 15 36.5 15 33z"/>'
           '<circle cx="12.5" cy="21" r="3.6"/><circle cx="19.5" cy="13.5" r="3.8"/><circle cx="28.5" cy="13.5" r="3.8"/><circle cx="35.5" cy="21" r="3.6"/></symbol>')
SPRITE = None  # montado depois de SCAL

# Cores oficiais
PET, PET2, PET3, DEEP = '#15568C', '#0F3F66', '#1E6AAB', '#0B2F4E'
CAR, CARL = '#50AEEB', '#DDF0FC'
DAM, DAM2, DCL = '#E84393', '#C9307A', '#F7B8D4'
VER, VER2 = '#2E9E6B', '#247A52'
CRE, MAR = '#F3EBDD', '#FBF7F0'


def ic(k, cls='', style=''):
    st = f' style="{style}"' if style else ''
    return f'<svg class="ic {cls}" viewBox="0 0 48 48" width="24" height="24" aria-hidden="true"{st}>{ICONS[k][1]}</svg>'


def paw(cls='paw'):
    return f'<svg class="{cls}" viewBox="0 0 48 48" width="20" height="20" fill="currentColor" aria-hidden="true"><use href="#paw"/></svg>'


def sym_use(cls='sym', style=''):
    st = f' style="{style}"' if style else ''
    return f'<svg class="{cls}" viewBox="0 0 1790 1790" width="46" height="46" aria-hidden="true"{st}><use href="#ds"/></svg>'


def sym_live(cls='sym'):
    """Símbolo inline com a orelha que balança (animação 'wag' do guia)."""
    inner = SYM_INNER.replace('<path style="fill:var(--de', '<path class="ear" style="fill:var(--de', 1)
    return f'<svg class="{cls}" viewBox="0 0 1790 1790" width="46" height="46" aria-hidden="true">{inner}</svg>'


def wmark(pos='r', extra='drift'):
    return f'<svg class="wmark {pos} {extra}" viewBox="0 0 1790 1790" aria-hidden="true"><use href="#ds"/></svg>'


# ---------- Selos (mesmo algoritmo do guia) ----------
_sid = [0]


def _scal(n=30, r=95, a=3.6):
    d = []
    for i in range(361):
        t = i / 360 * math.pi * 2
        rr = r + a * math.cos(n * t)
        d.append(('L' if i else 'M') + f'{100 + rr * math.cos(t):.1f} {100 + rr * math.sin(t):.1f}')
    return ''.join(d) + 'Z'


SCAL = _scal()
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>' + SYMBOL + PAW_SYM
          + f'<path id="scal" d="{SCAL}"/></defs></svg>')


def seal(t, i, s='c', bg=PET, fg=MAR, ac=DAM, b=None, mono=False, mc=None, cls='seal', label=True):
    _sid[0] += 1
    sid = _sid[0]
    bgc = 'transparent' if mono else bg
    fgc = (mc or MAR) if mono else fg
    acc = fgc if mono else ac
    T = t.upper()
    B = (b or 'DICANIMAL · O UNIVERSO PET').upper()
    fs = min(12, 165 / (len(T) * .82))
    fb = min(9.5, 150 / (len(B) * .8))
    stroke = f' stroke="{fgc}" stroke-width="2"' if mono else ''
    shape = (f'<use href="#scal" fill="{bgc}"{stroke}/>' if s == 'r'
             else f'<circle cx="100" cy="100" r="95" fill="{bgc}"{stroke}/>')
    aria = f' role="img" aria-label="Selo {t}"' if label else ' aria-hidden="true"'
    return (f'<svg class="{cls}" viewBox="0 0 200 200"{aria}><defs>'
            f'<path id="st{sid}" d="M37 100a63 63 0 0 1 126 0"/><path id="sb{sid}" d="M24 100a76 76 0 0 0 152 0"/></defs>{shape}'
            f'<circle cx="100" cy="100" r="85" fill="none" stroke="{fgc}" stroke-opacity=".5" stroke-width="1"/>'
            f'<circle cx="100" cy="100" r="56" fill="none" stroke="{fgc}" stroke-opacity=".35" stroke-width="1"/>'
            f'<text fill="{fgc}" style="font:600 {fs:.2f}px Jost,sans-serif;letter-spacing:{fs*.16:.2f}px" text-anchor="middle"><textPath href="#st{sid}" startOffset="50%">{T}</textPath></text>'
            f'<text fill="{fgc}" fill-opacity=".85" style="font:500 {fb:.2f}px Jost,sans-serif;letter-spacing:{fb*.22:.2f}px" text-anchor="middle"><textPath href="#sb{sid}" startOffset="50%">{B}</textPath></text>'
            f'<circle cx="23" cy="100" r="2.6" fill="{acc}"/><circle cx="177" cy="100" r="2.6" fill="{acc}"/>'
            f'<svg x="83" y="58" width="34" height="34" viewBox="0 0 1790 1790" style="--dl:{fgc};--de:{acc};--dn:{acc};--dh:{"transparent" if mono else bgc}"><use href="#ds"/></svg>'
            f'<svg x="78" y="98" width="44" height="44" viewBox="0 0 48 48" class="ic" style="color:{fgc};--acc:{acc}">{ICONS[i][1]}</svg></svg>')


# Selos oficiais do guia
SEALS = {
    'social': dict(t='Projeto social', i='social', s='r', bg=PET, fg=MAR, ac=DAM),
    'ecommerce': dict(t='E-commerce pet', i='sacola', s='c', bg=MAR, fg=PET, ac=DAM),
    'conscient': dict(t='Conscientização pet', i='desperta', s='r', bg=VER2, fg=CRE, ac=DCL),
    'descarte': dict(t='Descarte consciente', i='folha', s='c', bg=VER, fg=MAR, ac=DCL),
    'adocao': dict(t='Adoção responsável', i='casa', s='r', bg=DAM, fg=PET2, ac=MAR),
    'saude': dict(t='Saúde e bem-estar animal', i='saude', s='c', bg=PET, fg=MAR, ac=DAM),
    'revista': dict(t='Revista Dicanimal', i='revista', s='c', bg=CRE, fg=PET, ac=CAR),
    'parceiro': dict(t='Parceiro certificado', i='pin', s='r', bg=PET2, fg=CRE, ac=DAM, b='GUIA DICANIMAL · O UNIVERSO PET'),
    'kids': dict(t='Dicanimal Kids', i='estrela', s='r', bg=DCL, fg=PET2, ac=MAR),
    'adote': dict(t='Não compre, adote', i='pata', s='c', bg=CAR, fg=PET2, ac=PET),
    'digital': dict(t='Produto digital', i='celular', s='c', bg=PET3, fg=MAR, ac=DCL),
    'store': dict(t='Store Dicanimal', i='coleira', s='r', bg=MAR, fg=PET, ac=DAM),
}


def S(key, **kw):
    o = dict(SEALS[key]); o.update(kw)
    return seal(**o)


# ---------- Divisões em curva ----------
WAVES = {
    'a': 'M0 70 C 240 130 480 10 720 50 C 960 90 1200 140 1440 60 L1440 140 L0 140 Z',
    'b': 'M0 40 C 320 140 620 120 900 70 C 1120 30 1300 40 1440 90 L1440 140 L0 140 Z',
    'c': 'M0 100 Q 720 -20 1440 100 L1440 140 L0 140 Z',
}


def curve(to, kind='a', pos='b'):
    return (f'<svg class="curve {pos}" viewBox="0 0 1440 140" preserveAspectRatio="none" aria-hidden="true" style="--to:{to}">'
            f'<path d="{WAVES[kind]}"/></svg>')


def ribbon(words, cls='', rev=False):
    item = ''.join(f'<span>{w}{paw()}</span>' for w in words)
    return (f'<div class="ribbon {cls}{" rev" if rev else ""}" aria-hidden="true"><div class="trk">{item * 3}{item * 3}</div></div>')


RIB_MAIN = ['O Universo Pet', 'Não compre, adote', 'Guia Animal', 'Revista', 'Store', 'Kids', 'Adote']
RIB_GUIA = ['Guia Animal', 'Parceiro certificado', 'Contato direto', 'Mapa de especialistas', 'Perto de você']


def trail(n=7, x=6, y=70, dx=11, dy=-5, style=''):
    st = f' style="{style}"' if style else ''
    return f'<div class="trail" data-n="{n}" data-x="{x}" data-y="{y}" data-dx="{dx}" data-dy="{dy}" aria-hidden="true"{st}></div>'


def lights(*specs):
    out = ''
    for c, x, y, s in specs:
        out += f'<span class="light {c}" style="left:{x};top:{y};width:{s};height:{s}" aria-hidden="true"></span>'
    return out


def rings():
    return ('<svg class="rings" viewBox="0 0 1000 1000" aria-hidden="true">'
            '<circle class="r1" cx="500" cy="500" r="490"/><circle class="r2" cx="500" cy="500" r="400"/>'
            '<circle class="r3" cx="500" cy="500" r="300"/><circle class="r1" cx="500" cy="500" r="200"/></svg>')


def sec_head(num, eyebrow, title, lead='', center=False, extra=''):
    c = ' c' if center else ''
    n = f'<div class="sec-num" aria-hidden="true">{num}</div>' if num else ''
    ld = f'<p class="lead">{lead}</p>' if lead else ''
    return (f'<div class="sec-head{c}">{n}<div><p class="eyebrow rv">{eyebrow}</p>'
            f'<h2 data-split>{title}</h2>{ld and f"<div class=rv style=--d:2>{ld}</div>"}{extra}</div></div>')


CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 5 5 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>'

# ---------- Navegação ----------
NAV = [
    ('index.html', 'Início', 'home', 'casa', PET, 'A porta de entrada do universo'),
    ('guia.html', 'Guia Animal', 'guia', 'pin', VER, 'Profissionais e serviços pet'),
    ('mapa.html', 'Mapa', 'mapa', 'focinho', PET3, 'Quem atende na sua região'),
    ('anuncie.html', 'Anuncie', 'anuncie', 'coleira', DAM, 'Sua empresa no Guia'),
    ('minha-historia.html', 'Minha História', 'historia', 'coracao', CAR, 'De revista a universo'),
]
SOON = [
    ('revista.html', 'Revista', 'revista', 'revista', CAR, 'Dicas, notícias e histórias'),
    ('adote.html', 'Adote', 'adote', 'casa', DAM2, 'A causa no centro'),
    ('store.html', 'Store', 'store', 'sacola', DAM, 'Físicos e digitais'),
    ('kids.html', 'Kids', 'kids', 'estrela', PET, 'Histórias para os pequenos'),
]


def header(active, base=''):
    links = ''
    for href, label, key, *_ in NAV[1:]:
        cur = ' aria-current="page"' if key == active else ''
        links += f'<a href="{base}{href}"{cur}>{label}</a>'
    cur = ' aria-current="page"' if active == 'revista' else ''
    links += f'<a href="{base}revista.html"{cur}>Revista<span class="tag-soon">em breve</span></a>'
    mitems = ''
    for i, (href, label, key, icon, color, desc) in enumerate(NAV + SOON):
        cur = ' aria-current="page"' if key == active else ''
        soon = '<span class="soon">em breve</span>' if (href, label, key, icon, color, desc) in SOON else ''
        mitems += (f'<li style="--i:{i}"><a class="ml" href="{base}{href}"{cur}><span class="mi" style="background:{color};--acc:{DCL}">{ic(icon)}</span>'
                   f'<span>{label}<small>{desc}</small></span>{soon}</a></li>')
    return f'''<header class="hd">
  <div class="wrap">
    <a class="brand" href="{base}index.html" aria-label="Dicanimal — O Universo Pet, página inicial">{sym_live()}<span class="word"><b>DICANIMAL</b><small>O Universo Pet</small></span></a>
    <nav class="nav" aria-label="Principal">{links}</nav>
    <div class="hd-cta"><a class="btn btn-ghost btn-sm" href="{base}entrar.html">Entrar</a><a class="btn btn-dam btn-sm" href="{base}anuncie.html">Anunciar</a></div>
    <button class="burger" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="mnav"><span></span></button>
  </div>
</header>
<div class="mnav" id="mnav">
  {wmark('', '')}
  <ol>{mitems}</ol>
  <div class="mfoot">
    <a class="btn btn-dam btn-block" href="{base}anuncie.html">{ic('coleira', '', '--acc:#fff')} Anunciar minha empresa</a>
    <a class="btn btn-glass btn-block" href="{base}entrar.html">Entrar</a>
  </div>
</div>'''


def footer(base=''):
    nav = ''.join(f'<a href="{base}{h}">{paw()} {l}</a>' for h, l, k, *_ in NAV[1:])
    soon = ''.join(f'<a href="{base}{h}">{paw()} {l}</a>' for h, l, k, *_ in SOON)
    seals = S('parceiro', label=False) + S('adote', label=False) + S('revista', label=False)
    return f'''{ribbon(RIB_MAIN, 'car', rev=True)}
<footer class="ft on-dark">
  {wmark('', 'drift')}
  <div class="wrap">
    <div class="ft-top">
      <div>
        <a class="brand brand-light" href="{base}index.html">{sym_use('sym sym-light')}<span class="word"><b>DICANIMAL</b><small>O Universo Pet</small></span></a>
        <p style="margin-top:1.3rem;max-width:36ch">Nascemos revista. Crescemos universo. Informação, cuidado e afeto, do jeito que todo bicho merece.</p>
        <span class="ft-cause">não compre, adote!</span>
        <div class="seals">{seals}</div>
      </div>
      <div><h4>Navegar</h4>{nav}</div>
      <div><h4>Em breve</h4>{soon}</div>
      <div><h4>Fale com a gente</h4>
        <a data-wa="Olá! Vim pelo site da Dicanimal.">{paw()} WhatsApp</a>
        <a href="{base}em-breve.html?area=Instagram">{paw()} Instagram</a>
        <a href="{base}em-breve.html?area=Pol%C3%ADticas">{paw()} Políticas e privacidade</a>
        <a href="{base}admin/">{paw()} Área da equipe</a>
      </div>
    </div>
    <div class="ft-bot"><span>© <span data-year>2026</span> Dicanimal · O Universo Pet · Araraquara/SP</span><span>Desenvolvido por Unique Marketing</span></div>
  </div>
</footer>'''


def _v(rel):
    p = os.path.join(HERE, '..', '..', rel)
    return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]


def _data_scripts(base, leaflet):
    seal = S('parceiro', cls='seal seal-mini', label=False)
    lf = f'<script src="{base}assets/vendor/leaflet/leaflet.js" defer></script>\n' if leaflet else ''
    return (f'<template id="tpl-seal">{seal}</template>\n'
            f'<script src="{base}assets/js/config.js?v={_v("assets/js/config.js")}" defer></script>\n'
            f'<script src="{base}assets/vendor/supabase.js" defer></script>\n{lf}'
            f'<script src="{base}assets/js/icons.js?v={_v("assets/js/icons.js")}" defer></script>\n'
            f'<script src="{base}assets/js/dados.js?v={_v("assets/js/dados.js")}" defer></script>\n')


def page(title, desc, active, body, base='', noindex=False, extra_head='', bare=False, data=True, leaflet=False, scripts=''):
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:image" content="{base}assets/img/corgi.webp">
<meta name="theme-color" content="#15568C">
<link rel="icon" href="{base}assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{base}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
{f'<link rel="stylesheet" href="{base}assets/vendor/leaflet/leaflet.css">' if leaflet else ''}
<link rel="stylesheet" href="{base}assets/css/dicanimal.css?v={_v('assets/css/dicanimal.css')}">
{extra_head}
</head>
<body>
{SPRITE}
<a class="sr" href="#conteudo">Pular para o conteúdo</a>
{body if bare else header(active, base) + chr(10) + '<main id="conteudo">' + body + '</main>' + chr(10) + footer(base)}
<script src="{base}assets/js/main.js?v={_v('assets/js/main.js')}" defer></script>
{_data_scripts(base, leaflet) if data else ''}{scripts}
</body>
</html>'''

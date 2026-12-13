# -*- coding: utf-8 -*-
"""Componentes do site público Dicanimal (v3).
Regras: CSS próprio (assets/css/site.css), classes de estado com prefixo is-,
um recurso de marca por seção, Caveat só no rodapé, rosa só em ação."""
import re
from comp import ICONS, SYM_INNER, SYMBOL, PAW_SYM, SCAL, seal, S, _v, ic, paw
from comp import PET, PET2, PET3, DEEP, CAR, CARL, DAM, DAM2, DCL, VER, VER2, CRE, MAR

# Partes do símbolo oficial (mesmos traços do guia de identidade)
_P = re.findall(r'<path style="fill:var\(--(\w+),[^"]*" d="([^"]+)"', SYMBOL)
_D = {k: d for k, d in _P}
EAR = f'<symbol id="ear" viewBox="433 201 500 899"><path d="{_D["de"]}"/></symbol>'
NOSE = f'<symbol id="nose" viewBox="1510 724 251 259"><path d="{_D["dn"]}"/></symbol>'
SPRITE = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
          + SYMBOL + PAW_SYM + EAR + NOSE + f'<path id="scal" d="{SCAL}"/></defs></svg>')

ARROW = '<svg class="ar" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>'
WA = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a.9.9 0 0 0-.7.3 2.8 2.8 0 0 0-.9 2.1 5 5 0 0 0 1 2.6 11.2 11.2 0 0 0 4.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 0 0 1.7-1.2 2.1 2.1 0 0 0 .2-1.2c-.1-.1-.3-.2-.5-.3z"/></svg>'

CATS = [
    ('veterinaria', 'Veterinária', 'Clínicas e consultórios', 'saude', PET),
    ('pet-shop', 'Pet shop', 'Produtos e acessórios', 'sacola', DAM2),
    ('banho-e-tosa', 'Banho e tosa', 'Higiene e estética', 'focinho', PET3),
    ('adestramento', 'Adestramento', 'Comportamento e educação', 'estrela', VER2),
    ('hospedagem', 'Hospedagem', 'Hotel e creche', 'casa', PET2),
    ('passeio-e-day-care', 'Passeio e day care', 'Rotina e energia', 'pata', DAM2),
]


def ear(cls='ear-i'):
    return f'<svg class="{cls}" viewBox="0 0 500 899" aria-hidden="true"><use href="#ear"/></svg>'


def nose(cls='nose-i'):
    return f'<svg class="{cls}" viewBox="0 0 251 259" aria-hidden="true"><use href="#nose"/></svg>'


def sym(cls='sym', live=False):
    if live:
        inner = SYM_INNER.replace('<path style="fill:var(--de', '<path class="wag" style="fill:var(--de', 1)
        return f'<svg class="{cls}" viewBox="0 0 1790 1790" aria-hidden="true">{inner}</svg>'
    return f'<svg class="{cls}" viewBox="0 0 1790 1790" aria-hidden="true"><use href="#ds"/></svg>'


def kick(t, cls=''):
    return f'<p class="kick {cls}" data-r>{ear()}<span>{t}</span></p>'


def wm(pos='r'):
    """Marca d'água do símbolo, uma por seção no máximo."""
    return f'<svg class="wm wm-{pos}" viewBox="0 0 1790 1790" aria-hidden="true"><use href="#ds"/></svg>'


# Curva derivada do bojo do D (assimétrica, sobe para a direita como o desenho da letra)
CURVES = {
    'd': 'M0 120 C 260 120 520 40 860 30 C 1120 22 1310 60 1440 96 L1440 140 L0 140 Z',
    'r': 'M0 90 C 300 20 640 10 900 44 C 1140 76 1300 120 1440 120 L1440 140 L0 140 Z',
    'w': 'M0 104 C 220 70 420 62 720 82 C 1020 102 1220 92 1440 60 L1440 140 L0 140 Z',
}


def curve(to, kind='d', top=False):
    pos = 't' if top else 'b'
    return (f'<svg class="curve curve-{pos}" viewBox="0 0 1440 140" preserveAspectRatio="none" aria-hidden="true" style="--to:{to}">'
            f'<path d="{CURVES[kind]}"/></svg>')


def pic(name, alt, cls='', eager=False, sizes='(max-width: 700px) 92vw, 560px'):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img class="{cls}" src="assets/img/{name}-1100.webp" srcset="assets/img/{name}-640.webp 640w, assets/img/{name}-1100.webp 1100w" '
            f'sizes="{sizes}" alt="{alt}" width="1100" height="1400" {load}>')


def dframe(name, alt, cls='', eager=False, tag=''):
    """Foto dentro do 'D': lado reto à esquerda, bojo à direita, orelha e nariz do símbolo."""
    return (f'<figure class="dfr {cls}" data-r data-tilt><div class="dfr-back" aria-hidden="true"></div>'
            f'<div class="dfr-ph">{pic(name, alt, eager=eager)}</div>'
            f'{ear("dfr-ear")}{nose("dfr-nose")}{tag}</figure>')


def btn(label, href='#', kind='dam', icon='', attrs='', arrow=True):
    return f'<a class="btn btn-{kind}" href="{href}" {attrs}>{icon}<span>{label}</span>{ARROW if arrow else ""}</a>'


def consent(txt):
    return f'<label class="check"><input type="checkbox" name="consentimento" required><span>{txt} <a href="privacidade.html">Como usamos seus dados</a>.</span></label>'


def ok_box(title, txt):
    return (f'<div class="ok" data-ok hidden><span class="ok-ic">{CHECK}</span><div><b>{title}</b><p>{txt}</p></div></div>'
            f'<p class="err" data-err hidden>Não conseguimos registrar agora. Tente de novo em instantes.</p>')


# ---------------------------------------------------------------- navegação
NAV = [
    ('guia.html', 'Guia Animal', 'guia', 'Profissionais e serviços pet perto de você', True),
    ('adote.html', 'Adote', 'adote', 'Animais esperando um lar, protetores e ONGs', True),
    ('perdidos.html', 'Perdidos e achados', 'perdidos', 'Ajude um pet a voltar para casa', True),
    ('revista.html', 'Revista', 'revista', 'Matérias, histórias e agenda pet', True),
    ('store.html', 'Store', 'store', 'Produtos físicos e digitais', True),
    ('kids.html', 'Kids', 'kids', 'Livros e atividades para crianças', False),
    ('anuncie.html', 'Anuncie', 'anuncie', 'Sua empresa no Guia', True),
    ('minha-historia.html', 'Minha História', 'historia', 'De revista a universo pet', False),
]


def brand(light=False, small=False):
    c = ' brand-light' if light else ''
    return (f'<a class="brand{c}" href="index.html" aria-label="Dicanimal, O Universo Pet: página inicial">{sym("sym", live=not light)}'
            f'<span class="word"><b>DICANIMAL</b><small>O Universo Pet</small></span></a>')


def header(active):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if k == active else ""}>{l}</a>' for h, l, k, d, top in NAV if top)
    items = ''
    for i, (h, l, k, d, top) in enumerate(NAV):
        cur = ' aria-current="page"' if k == active else ''
        sub = {'guia': '<span class="m-sub"><a href="mapa.html">ver no mapa</a></span>', 'adote': '<span class="m-sub"><a href="protetores.html">protetores e ONGs</a></span>'}.get(k, '')
        live = '<span class="live"><i></i>em breve</span>' if k in ('store', 'kids') else ''
        items += (f'<li style="--i:{i}"><a class="m-link" href="{h}"{cur}><span class="m-t">{l}{live}</span><span class="m-d">{d}</span></a>{sub}</li>')
    return f'''<header class="hd" id="topo">
  <div class="wrap hd-in">
    {brand()}
    <nav class="nav" aria-label="Principal">{links}</nav>
    <a class="btn btn-dam btn-s hd-cta" href="guia.html"><span>Encontrar no Guia</span></a>
    <a class="hd-search" href="guia.html#busca" aria-label="Buscar no Guia">{SEARCH}</a>
    <button class="burger" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span></button>
  </div>
</header>
<div class="menu" id="menu" aria-label="Menu" hidden>
  {sym('menu-wm')}
  <nav class="wrap menu-in">
    <ol>{items}</ol>
    <div class="menu-foot">
      <a class="btn btn-dam" href="guia.html"><span>Encontrar um profissional</span>{ARROW}</a>
      <a class="btn btn-line" href="anuncie.html"><span>Anunciar minha empresa</span></a>
    </div>
  </nav>
</div>'''


def footer(prev=MAR):
    nav1 = ''.join(f'<a href="{h}">{l}</a>' for h, l in [('guia.html', 'Guia Animal'), ('mapa.html', 'Mapa'), ('anuncie.html', 'Anuncie'), ('guia.html#indicar', 'Indicar uma empresa')])
    nav2 = ''.join(f'<a href="{h}">{l}</a>' for h, l in [('adote.html', 'Adote'), ('protetores.html', 'Protetores e ONGs'), ('perdidos.html', 'Perdidos e achados'), ('revista.html', 'Revista')])
    nav3 = ''.join(f'<a href="{h}">{l}</a>' for h, l in [('store.html', 'Store'), ('kids.html', 'Kids'), ('minha-historia.html', 'Minha História'), ('universo.html', 'Universo Dicanimal')])
    return f'''<footer class="ft">
  <div class="ft-curve" style="--from:{prev}">{curve(DEEP, 'r')}</div>
  <div class="ft-body">
    {wm('r')}
    <div class="wrap">
      <div class="ft-top">
        <div class="ft-brand">{brand(light=True)}
          <p>Informação, cuidado e afeto. Do jeito que todo bicho merece.</p>
          <p class="ft-hand">não compre, adote!</p>
        </div>
        <nav class="ft-col" aria-label="Guia">{nav1}</nav>
        <nav class="ft-col" aria-label="Comunidade">{nav2}</nav>
        <nav class="ft-col" aria-label="Universo">{nav3}</nav>
        <div class="ft-col"><a href="conta.html">Conta do tutor</a><a href="privacidade.html">Privacidade</a><a data-wa="Olá! Vim pelo site da Dicanimal." hidden>{WA} WhatsApp</a><a href="anuncie.html#cadastro">Fale com a equipe</a></div>
      </div>
      <div class="ft-bot"><span>© <span data-year>2026</span> Dicanimal · O Universo Pet</span><span>Desenvolvido por Unique Marketing</span></div>
    </div>
  </div>
</footer>'''


INTRO = f'''<div class="intro" aria-hidden="true"><div class="intro-in">{sym('intro-sym', live=True)}<span class="intro-w">DICANIMAL</span><span class="intro-s">O Universo Pet</span></div></div>'''

HEAD_JS = ("<script>(function(d){d.documentElement.classList.add('js');try{var r=matchMedia('(prefers-reduced-motion: reduce)').matches;"
           "if(!r&&!sessionStorage.getItem('dica-intro')&&!/[?&]nointro/.test(location.search)){d.documentElement.classList.add('intro-on');sessionStorage.setItem('dica-intro','1')}}catch(e){}})(document)</script>")

SITE = 'https://plataforma-dicanimal.netlify.app/'


def page(path, title, desc, active, body, noindex=False, leaflet=False, data=True, prev_ft=MAR, extra_js=''):
    robots = '<meta name="robots" content="noindex">' if noindex else ''
    lf_css = '<link rel="stylesheet" href="assets/vendor/leaflet/leaflet.css">' if leaflet else ''
    lf_js = '<script src="assets/vendor/leaflet/leaflet.js" defer></script>\n' if leaflet else ''
    seal_tpl = S('parceiro', cls='seal seal-mini', label=False)
    data_js = (f'<template id="tpl-seal">{seal_tpl}</template>\n'
               f'<script src="assets/js/config.js?v={_v("assets/js/config.js")}" defer></script>\n'
               f'<script src="assets/vendor/supabase.js" defer></script>\n{lf_js}'
               f'<script src="assets/js/icons.js?v={_v("assets/js/icons.js")}" defer></script>\n'
               f'<script src="assets/js/dados.js?v={_v("assets/js/dados.js")}" defer></script>\n') if data else ''
    canon = SITE + ('' if path == 'index.html' else path)
    return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{robots}
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}assets/brand/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#FBF7F0">
<link rel="icon" href="assets/brand/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
{lf_css}
<link rel="stylesheet" href="assets/css/site.css?v={_v('assets/css/site.css')}">
{HEAD_JS}
</head>
<body data-page="{active}">
{SPRITE}
{INTRO}
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
{header(active)}
<main id="conteudo">
{body}
</main>
{footer(prev_ft)}
<div class="toast" role="status" aria-live="polite" hidden></div>
<script src="assets/js/site.js?v={_v('assets/js/site.js')}" defer></script>
{data_js}{extra_js}
</body>
</html>'''

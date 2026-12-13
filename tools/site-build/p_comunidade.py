# -*- coding: utf-8 -*-
"""Onda 2: Comunidade (Adote, protetores, perdidos e achados), Revista, Store, Kids,
conta do tutor e o mapa do universo. Tudo que o público envia vai para a
fila de Moderação do painel e só aparece depois de aprovado."""
from ui import *
from p_site import aviso_form, steps, cat_opts

UFS = 'AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO'.split()


# ---------------------------------------------------------------- campos de formulário
def fl(label, name, kind='text', req=False, ph='', attrs='', full=False):
    star = ' *' if req else ''
    r = ' required' if req else ''
    cls = 'fl fl-full' if full else 'fl'
    if kind == 'area':
        return f'<label class="{cls}"><span>{label}{star}</span><textarea name="{name}" rows="5" placeholder="{ph}"{r} {attrs}></textarea></label>'
    return f'<label class="{cls}"><span>{label}{star}</span><input name="{name}" type="{kind}" placeholder="{ph}"{r} {attrs}></label>'


def sel(label, name, opts, req=False, first=''):
    o = (f'<option value="">{first}</option>' if first else '') + ''.join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return f'<label class="fl"><span>{label}{" *" if req else ""}</span><select name="{name}"{" required" if req else ""}>{o}</select></label>'


def uf_sel():
    return '<label class="fl fl-uf"><span>UF</span><select name="uf">' + ''.join(f'<option{" selected" if u == "SP" else ""}>{u}</option>' for u in UFS) + '</select></label>'


ESPECIE = [('cao', 'Cão'), ('gato', 'Gato'), ('outro', 'Outro')]
PORTE = [('pequeno', 'Pequeno'), ('medio', 'Médio'), ('grande', 'Grande')]
SEXO = [('macho', 'Macho'), ('femea', 'Fêmea'), ('nao_sei', 'Não sei')]


def fotos(n=4, help='Fotos nítidas, de frente e de corpo inteiro. Sem imagens de ferimentos ou sofrimento.'):
    return (f'<div class="fl fl-full"><span>Fotos (até {n})</span><label class="up"><input type="file" name="fotos" accept="image/jpeg,image/png,image/webp" multiple data-max="{n}">'
            f'<span class="up-in">{ic("pata")}<b>Escolher fotos</b><small>{help}</small></span></label><div class="up-prev" data-prev></div></div>')


def quem(public_label='Pode mostrar meu contato no anúncio', public=True):
    pub = (f'<label class="check"><input type="checkbox" name="contato_publico"><span>{public_label}. Sem marcar, a equipe faz a ponte.</span></label>') if public else ''
    return (f'<div class="row2">{fl("Seu nome", "nome", req=True, attrs="autocomplete=\"name\" maxlength=\"120\"")}'
            f'{fl("WhatsApp ou e-mail", "contato", req=True, attrs="minlength=\"5\" maxlength=\"160\" autocomplete=\"email\"")}</div>{pub}')


def rules(items, title='Antes de enviar'):
    li = ''.join(f'<li>{CHECK}<span>{t}</span></li>' for t in items)
    return f'<div class="rules-box"><b>{title}</b><ul>{li}</ul></div>'


def envio_form(tipo, title, txt, body, button, ok_t, ok_p, cls='', rule=None):
    return f'''<form class="form form-envio {cls}" data-form="envio" data-tipo="{tipo}" novalidate>
  <div class="form-h"><h3>{title}</h3><p>{txt}</p></div>
  {rule or ''}
  {body}
  {consent('Autorizo a Dicanimal a usar estes dados para analisar e, se aprovado, publicar este envio.')}
  <button class="btn btn-dam" type="submit"><span>{button}</span>{ARROW}</button>
  <p class="form-note">{ic('coracao')} Nada vai ao ar sem a revisão da equipe Dicanimal.</p>
  {ok_box(ok_t, ok_p)}
</form>'''


def feed(tipo, empty_title, empty_txt, cta='', limit=12, filters='', cls='g3'):
    return f'''{filters}<div class="grid {cls} feed" data-feed="{tipo}" data-limit="{limit}" hidden></div>
<div class="feed-empty" data-feed-empty="{tipo}">{sym('fe-sym')}<div><b>{empty_title}</b><p>{empty_txt}</p>{cta}</div></div>'''


def hero(cls, crumb, k, h1, lead, img, alt, acts='', seal=''):
    return f'''<section class="phero {cls}">
  <div class="wrap hero-g">
    <div class="hero-txt">
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>{crumb}</span></nav>
      {kick(k, 'k-light' if 'band-pet' in cls or 'band-deep' in cls else '')}
      <h1 data-r>{h1}</h1>
      <p class="lead" data-r>{lead}</p>
      {f'<div class="acts" data-r>{acts}</div>' if acts else ''}
    </div>
    <div class="hero-vis">{dframe(img, alt, 'dfr-hero', eager=True)}{f'<div class="cause-seal" data-r>{seal}</div>' if seal else ''}</div>
  </div>
  {curve(MAR, 'd')}
</section>'''


def jump(items):
    return '<nav class="jump" data-r aria-label="Nesta página">' + ''.join(f'<a href="#{h}">{t}</a>' for h, t in items) + '</nav>'


# ================================================================ ADOTE
def adote():
    before = [('Tempo e rotina', 'Passeios, brincadeira, cuidado diário. Um bicho precisa de presença, não só de espaço.', 'desperta'),
              ('Espaço e segurança', 'Casa telada ou quintal seguro, lugar para dormir e para ficar quando você sai.', 'casa'),
              ('Custos reais', 'Alimentação, vacinas, vermífugo, castração e consultas fazem parte do orçamento.', 'saude'),
              ('Compromisso longo', 'Cães e gatos vivem muitos anos. Adotar é uma decisão para a vida inteira do animal.', 'coracao'),
              ('A família toda de acordo', 'Todos da casa precisam querer, inclusive quem vai dividir o espaço.', 'social')]
    bc = ''.join(f'<li class="bf" data-r style="--d:{k}"><span class="tile">{ic(i)}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for k, (t, d, i) in enumerate(before))
    filt = f'''<div class="feed-filters" data-filters="adocao">{sel('Espécie', 'especie', ESPECIE, first='Todas')}{sel('Porte', 'porte', PORTE, first='Todos')}
      <label class="fl"><span>Cidade</span><input name="cidade" placeholder="Qualquer cidade"></label></div>'''
    animal_form = envio_form('adocao', 'Cadastrar um animal para adoção', 'Para protetores, ONGs e tutores que precisam encontrar um novo lar. A equipe confere tudo antes de publicar.',
        f'''{sel('Quem está cadastrando', 'quem_cadastra', [('protetor', 'Protetor independente'), ('ong', 'ONG ou abrigo'), ('tutor', 'Tutor')], req=True, first='Escolha')}
  <div class="row2">{fl('Nome do animal', 'titulo', req=True, attrs='maxlength="60"')}{sel('Espécie', 'especie', ESPECIE, req=True, first='Escolha')}</div>
  <div class="row3">{sel('Porte', 'porte', PORTE, first='—')}{sel('Sexo', 'sexo', SEXO, first='—')}{fl('Idade aproximada', 'idade', ph='Ex.: 2 anos', attrs='maxlength="40"')}</div>
  <div class="checks3"><label class="check"><input type="checkbox" name="castrado"><span>Castrado</span></label><label class="check"><input type="checkbox" name="vacinado"><span>Vacinado</span></label><label class="check"><input type="checkbox" name="vermifugado"><span>Vermifugado</span></label></div>
  {fl('Como ele é', 'texto', 'area', req=True, ph='Temperamento, convivência com crianças e outros bichos, cuidados especiais…', attrs='maxlength="2000"', full=True)}
  <div class="row2">{fl('Cidade', 'cidade', req=True, attrs='maxlength="80"')}{uf_sel()}</div>
  {fotos()}
  {quem()}''', 'Enviar para análise', 'Recebemos o cadastro.', 'A equipe confere as informações e as fotos. Se estiver tudo certo, o animal aparece na vitrine da Adote.',
        rule=rules(['Adoção sem venda: anúncios com cobrança pelo animal são recusados (taxas de ONGs a confirmar com a equipe).', 'Fotos reais e atuais, sem imagens de sofrimento.', 'Quem cadastra responde pelo animal e pela entrevista com o adotante.']))
    historia_form = envio_form('historia', 'Conte a sua história de adoção', 'Encontros que deram certo inspiram outros. As melhores podem aparecer aqui e na Revista.',
        f'''<div class="row2">{fl('Nome do pet', 'titulo', req=True, attrs='maxlength="60"')}{fl('Cidade', 'cidade', attrs='maxlength="80"')}</div>
  {fl('A história', 'texto', 'area', req=True, ph='Como vocês se encontraram e como está a vida hoje.', attrs='maxlength="4000"', full=True)}
  {fotos(3, 'Uma foto alegre do pet hoje.')}
  {quem('Pode mostrar meu nome junto da história')}''', 'Enviar história', 'História recebida.', 'Obrigado por compartilhar. A equipe lê com carinho e avisa se ela for publicada.')
    body = f'''
{hero('band-pet adote-hero', 'Adote', 'A causa no centro', 'Ele não precisa de raça. <em>Precisa de um lar.</em>',
      'Não compre, adote. Aqui você encontra animais esperando um lar, a rede de protetores e informação para adotar com preparo, sempre com respeito.',
      'dalmata', 'Dálmata com bandana rosa e coleira azul do símbolo Dicanimal', btn('Ver quem espera um lar', '#vitrine', 'dam') + btn('Cadastrar um animal', '#cadastrar', 'line', arrow=False),
      S('adote', cls='seal seal-turn', label=False))}

<section class="sec band-mar" id="vitrine">
  <div class="wrap">
    <div class="sh">{kick('Esperando um lar')}<h2 data-r>Quem está <em>esperando por você.</em></h2>
    <p class="lead" data-r>Cada animal é cadastrado por um protetor, ONG ou tutor e revisado pela equipe antes de aparecer aqui.</p>
    {jump([('vitrine', 'Vitrine'), ('como', 'Como funciona'), ('antes', 'Antes de adotar'), ('cadastrar', 'Cadastrar animal'), ('historias', 'Histórias'), ('denuncia', 'Maus-tratos')])}</div>
    {feed('adocao', 'Os primeiros animais estão a caminho da vitrine.', 'Protetores e ONGs já podem cadastrar. Enquanto isso, conheça a rede de protetores da sua região.', btn('Ver protetores e ONGs', 'protetores.html', 'pet', arrow=False), filters=filt)}
  </div>
</section>

<section class="sec band-carl" id="como">
  {wm('l')}
  <div class="wrap g-split">
    <div class="sh">{kick('Como funciona')}<h2 data-r>Da vitrine <em>ao novo lar.</em></h2>
    <p class="lead" data-r>A Dicanimal divulga e revisa. Quem cuida do animal conduz a entrevista e decide a adoção.</p>
    <p class="note" data-r>{paw()} Se a Dicanimal vai intermediar adoções diretamente está em definição com a equipe.</p></div>
    {steps([('Escolha com calma', 'Veja o perfil, leia sobre o temperamento e os cuidados.', 'focinho'),
            ('Demonstre interesse', 'Preencha o formulário do animal. Quem cuida dele recebe o seu contato pela equipe.', 'celular'),
            ('Conversa e entrevista', 'O protetor ou a ONG conversa com você e combina a visita e o termo de adoção.', 'coracao')])}
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar" id="antes">
  <div class="wrap g-split">
    <div class="sh sticky-sh">{kick('Antes de adotar')}<h2 data-r>Cinco perguntas <em>para fazer em casa.</em></h2>
    <p class="lead" data-r>Adotar bem começa antes do encontro. Estas são as conversas que evitam devoluções e garantem um lar de verdade.</p></div>
    <ol class="before">{bc}</ol>
  </div>
  {curve(PET, 'r')}
</section>

<section class="sec band-pet" id="cadastrar">
  <div class="wrap g-split form-g">
    <div>{kick('Para protetores, ONGs e tutores', 'k-light')}<h2 data-r>Cadastre um animal <em>para adoção.</em></h2>
    <p class="lead" data-r>Um perfil bem feito aproxima o animal da família certa. A equipe revisa, ajusta o texto se precisar e publica.</p>
    <ul class="ticks" data-r><li>{CHECK}Perfil com fotos, temperamento e cuidados</li><li>{CHECK}Você escolhe se o seu contato aparece</li><li>{CHECK}Ao ser adotado, o perfil sai da vitrine</li></ul>
    <p class="note" data-r>É protetor ou ONG? <a href="protetores.html#cadastro">Entre também para a rede de protetores</a>.</p></div>
    {animal_form}
  </div>
  {curve(CRE, 'w')}
</section>

<section class="sec band-cre" id="historias">
  <div class="wrap">
    <div class="sh">{kick('Histórias de adoção')}<h2 data-r>Encontros <em>que deram certo.</em></h2></div>
    {feed('historia', 'As primeiras histórias estão sendo escolhidas.', 'Adotou? Conte como foi: a sua história pode inspirar a próxima adoção.', limit=6)}
    <div class="g-split mt">{historia_form}<div class="aside-card" data-r>{S('adocao', cls='seal seal-turn', label=False)}<p>Histórias publicadas mostram o pet feliz hoje. Nunca usamos imagens de sofrimento.</p></div></div>
  </div>
</section>

<section class="sec band-mar" id="denuncia">
  <div class="wrap">
    <div class="alert-card" data-r>
      <span class="tile" style="--c:{DAM2}">{ic('saude')}</span>
      <div><h2 class="h3">Maus-tratos: como denunciar</h2>
      <p>Maus-tratos a animais são crime no Brasil. Em situação de flagrante, ligue 190. Você também pode registrar boletim de ocorrência na delegacia ou pela delegacia eletrônica do seu estado, com fotos, vídeos e endereço.</p>
      <p class="note">A Dicanimal não recebe denúncias pelo site: os canais oficiais garantem a investigação. Contatos de órgãos locais da cidade-piloto a confirmar com a equipe.</p></div>
    </div>
  </div>
</section>
'''
    return page('adote.html', 'Adote · Dicanimal · animais para adoção responsável',
                'Não compre, adote. Animais esperando um lar, rede de protetores, histórias de adoção e informação para adotar com preparo.',
                'adote', body)


# ================================================================ DETALHE (animal, perdido, achado)
def animal():
    contact = envio_form('interesse', 'Quero adotar', 'Conte um pouco sobre você. A equipe repassa a quem cuida do animal.',
        f'''<input type="hidden" name="ref_id" data-ref>
  <input type="hidden" name="titulo" data-ref-title>
  {fl('Conte sobre a sua casa e rotina', 'texto', 'area', req=True, ph='Quem mora com você, se tem outros bichos, quintal ou apartamento…', attrs='maxlength="2000"', full=True)}
  <div class="row2">{fl('Cidade', 'cidade', req=True)}{uf_sel()}</div>
  {quem(public=False)}''', 'Enviar interesse', 'Interesse enviado.', 'A equipe repassa a quem cuida do animal. Se houver afinidade, entram em contato com você.', cls='form-interesse')
    body = f'''<div data-envio>
<section class="phero band-car pf-hero">
  <div class="wrap pf-hg">
    <div class="pf-cov" data-e="fotos"><div class="cover-brand">{ic('pata')}</div></div>
    <div class="pf-card" data-r>
      <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<a href="adote.html" data-e="crumb">Adote</a></nav>
      <div class="pf-tags" data-e="tags"></div>
      <h1 class="pf-name" data-e="titulo">Carregando…</h1>
      <p class="pf-meta" data-e="meta"></p>
      <div class="pf-act" data-e="acts"><a class="btn btn-dam" href="#contato"><span>Quero ajudar</span>{ARROW}</a></div>
    </div>
  </div>
  {curve(MAR, 'w')}
</section>
<section class="sec band-mar">
  <div class="wrap pf-grid">
    <div class="pf-main"><article class="box"><p class="box-k">Sobre</p><div class="pf-about" data-e="texto"></div><div class="kvs" data-e="kv"></div></article>
      <div class="box" data-e="gal-box" hidden><p class="box-k">Fotos</p><div class="gal" data-e="gal"></div></div></div>
    <aside class="pf-side" id="contato"><div data-e="contato"></div>{contact}
      <div class="rules-box" data-e="seguranca" hidden><b>Segurança primeiro</b><ul><li>{CHECK}<span>Nunca pague recompensa ou taxa antes de ver o animal.</span></li><li>{CHECK}<span>Peça um detalhe que só o tutor saberia.</span></li><li>{CHECK}<span>Combine encontros em lugar público e movimentado.</span></li></ul></div>
    </aside>
  </div>
</section>
<section class="sec band-cre nf" data-e="nao" hidden><div class="wrap sh-c"><h1>Este anúncio <em>não está mais no ar.</em></h1><p class="lead">Ele pode ter sido encerrado: adotado, reencontrado ou fora do prazo.</p><div class="acts acts-c">{btn('Ver a vitrine da Adote', 'adote.html#vitrine', 'dam')}{btn('Perdidos e achados', 'perdidos.html', 'pet', arrow=False)}</div></div></section>
</div>'''
    return page('animal.html', 'Anúncio · Dicanimal', 'Animal para adoção, perdido ou encontrado, publicado pela equipe Dicanimal.', 'adote', body, noindex=True)


# ================================================================ PROTETORES E ONGs
def protetores():
    form = envio_form('protetor', 'Cadastrar protetor ou ONG', 'Para quem já faz o trabalho de proteção e quer entrar na rede da Dicanimal.',
        f'''{sel('Você é', 'perfil', [('ong', 'ONG ou associação'), ('abrigo', 'Abrigo ou lar temporário'), ('protetor', 'Protetor independente')], req=True, first='Escolha')}
  {fl('Nome do projeto ou ONG', 'titulo', req=True, attrs='maxlength="120"')}
  <div class="row2">{fl('Cidade', 'cidade', req=True)}{uf_sel()}</div>
  <div class="row2">{fl('Instagram ou site', 'instagram', ph='@seuprojeto')}{fl('CNPJ (se tiver)', 'cnpj', attrs='inputmode="numeric" maxlength="20"')}</div>
  {fl('Como vocês trabalham', 'texto', 'area', req=True, ph='Quantos animais acolhem, como é a entrevista e a adoção, se aceitam voluntários e doações…', attrs='maxlength="3000"', full=True)}
  <div class="checks3"><label class="check"><input type="checkbox" name="aceita_voluntarios"><span>Aceitamos voluntários</span></label><label class="check"><input type="checkbox" name="aceita_doacoes"><span>Aceitamos doações</span></label><label class="check"><input type="checkbox" name="lar_temporario"><span>Precisamos de lar temporário</span></label></div>
  {fotos(2, 'Logo ou uma foto do projeto.')}
  {quem('Pode mostrar este contato no perfil do projeto')}''', 'Enviar cadastro', 'Cadastro recebido.', 'A equipe confere os dados e entra em contato antes de publicar o perfil do projeto.',
        rule=rules(['A equipe confere o projeto antes de publicar (redes, endereço, referências).', 'Perfis com venda de animais não entram na rede.']))
    evento = envio_form('evento', 'Divulgar uma feira ou evento', 'Feiras de adoção, mutirões de castração, campanhas de vacinação e encontros pet.',
        f'''{fl('Nome do evento', 'titulo', req=True, attrs='maxlength="120"')}
  <div class="row2">{fl('Data', 'data_ref', 'date', req=True)}{fl('Horário', 'horario', ph='Ex.: 9h às 15h')}</div>
  <div class="row2">{fl('Local', 'local', req=True, ph='Endereço ou ponto de referência')}{fl('Cidade', 'cidade', req=True)}</div>
  {fl('Sobre o evento', 'texto', 'area', ph='O que vai acontecer, quem organiza, se é gratuito.', attrs='maxlength="2000"', full=True)}
  {fotos(1, 'Cartaz ou foto do evento.')}
  {quem('Pode mostrar este contato no evento')}''', 'Enviar evento', 'Evento recebido.', 'Se estiver tudo certo, ele entra na agenda da Dicanimal.')
    body = f'''
{hero('band-carl', 'Protetores e ONGs', 'Rede de proteção', 'Quem protege <em>não protege sozinho.</em>',
      'A rede reúne ONGs, abrigos e protetores independentes. Conheça quem trabalha perto de você, seja voluntário, ofereça lar temporário ou ajude com doações.',
      'jack', 'Cão de gorro e cachecol azuis', btn('Conhecer a rede', '#rede', 'dam') + btn('Cadastrar meu projeto', '#cadastro', 'pet', arrow=False))}

<section class="sec band-mar" id="rede">
  <div class="wrap">
    <div class="sh">{kick('A rede')}<h2 data-r>Protetores e ONGs <em>da rede Dicanimal.</em></h2>
    <p class="lead" data-r>Cada projeto é conferido pela equipe antes de entrar na rede.</p>
    {jump([('rede', 'Rede'), ('ajudar', 'Como ajudar'), ('agenda', 'Agenda'), ('cadastro', 'Cadastrar projeto')])}</div>
    {feed('protetor', 'A rede está sendo formada.', 'Os primeiros projetos estão em conversa com a equipe. É protetor ou ONG? Cadastre o seu projeto.', btn('Cadastrar meu projeto', '#cadastro', 'pet', arrow=False))}
  </div>
</section>

<section class="sec band-carl" id="ajudar">
  {wm('r')}
  <div class="wrap">
    <div class="sh">{kick('Como ajudar')}<h2 data-r>Quatro jeitos <em>de fazer diferença.</em></h2></div>
    <div class="feats">{''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, i, c) in enumerate([
        ('Adotar', 'Dar um lar é a ajuda mais completa. Veja quem espera na vitrine.', 'coracao', DAM2),
        ('Lar temporário', 'Acolher por um tempo libera vaga para outro resgate.', 'casa', PET),
        ('Voluntariado', 'Feiras, transporte, fotos, redes sociais: todo talento ajuda.', 'social', VER2),
        ('Doações', 'Ração, medicamentos e castrações, direto com o projeto.', 'sacola', PET3)]))}</div>
  </div>
  {curve(MAR, 'w')}
</section>

<section class="sec band-mar" id="agenda">
  <div class="wrap">
    <div class="sh">{kick('Agenda')}<h2 data-r>Feiras de adoção <em>e eventos.</em></h2></div>
    {feed('evento', 'Nenhum evento publicado por enquanto.', 'Organiza uma feira de adoção ou um mutirão? Divulgue com a gente.', limit=6)}
    <div class="g-split mt">{evento}<div class="aside-card" data-r>{S('adote', cls='seal seal-turn', label=False)}<p>Eventos pagos com venda de animais não são divulgados.</p></div></div>
  </div>
  {curve(PET, 'r')}
</section>

<section class="sec band-pet" id="cadastro">
  <div class="wrap g-split form-g">
    <div>{kick('Entre para a rede', 'k-light')}<h2 data-r>Cadastre o seu <em>projeto de proteção.</em></h2>
    <p class="lead" data-r>Perfil do projeto, animais para adoção na vitrine e divulgação de feiras, com a curadoria da equipe.</p>
    <ul class="ticks" data-r><li>{CHECK}Perfil do projeto com cidade e redes</li><li>{CHECK}Cadastro de animais na vitrine da Adote</li><li>{CHECK}Divulgação de feiras e campanhas</li></ul></div>
    {form}
  </div>
  {curve(MAR, 'w')}
</section>
'''
    return page('protetores.html', 'Protetores e ONGs · Dicanimal · rede de proteção animal',
                'Conheça ONGs, abrigos e protetores da rede Dicanimal. Adote, seja voluntário, ofereça lar temporário, doe e acompanhe feiras de adoção.',
                'adote', body)


# ================================================================ PERDIDOS E ACHADOS
def perdidos():
    filt = f'''<div class="seg seg-feed" role="tablist" data-feed-tabs="perdido,achado"><button type="button" aria-selected="true" data-t="perdido,achado">Todos</button><button type="button" aria-selected="false" data-t="perdido">Perdidos</button><button type="button" aria-selected="false" data-t="achado">Encontrados</button></div>
    <div class="feed-filters" data-filters="perdido,achado">{sel('Espécie', 'especie', ESPECIE, first='Todas')}<label class="fl"><span>Cidade</span><input name="cidade" placeholder="Qualquer cidade"></label></div>'''
    form = envio_form('perdido', 'Publicar um aviso', 'Quanto mais detalhes, mais fácil reconhecer. A equipe revisa e publica rápido.',
        f'''<fieldset class="picks picks-2"><legend class="sr">Tipo de aviso</legend><label><input type="radio" name="tipo" value="perdido" checked><span>Perdi o meu pet</span></label><label><input type="radio" name="tipo" value="achado"><span>Encontrei um animal</span></label></fieldset>
  <div class="row2">{fl('Nome do pet ou um título', 'titulo', req=True, ph='Ex.: Thor, vira-lata caramelo', attrs='maxlength="80"')}{sel('Espécie', 'especie', ESPECIE, req=True, first='Escolha')}</div>
  <div class="row3">{sel('Porte', 'porte', PORTE, first='—')}{sel('Sexo', 'sexo', SEXO, first='—')}{fl('Data', 'data_ref', 'date', req=True)}</div>
  <div class="row3">{fl('Bairro', 'bairro', req=True, attrs='maxlength="80"')}{fl('Cidade', 'cidade', req=True, attrs='maxlength="80"')}{uf_sel()}</div>
  {fl('Sinais e onde foi visto', 'texto', 'area', req=True, ph='Cor, coleira, marcas, comportamento, último lugar onde foi visto…', attrs='maxlength="2000"', full=True)}
  {fotos(4, 'Fotos nítidas ajudam muito. Sem imagens de ferimentos.')}
  {quem('Pode mostrar meu contato no aviso')}''', 'Enviar aviso', 'Aviso recebido.', 'A equipe revisa e publica o quanto antes. Quando o pet voltar para casa, avise a gente para encerrar o anúncio.',
        rule=rules(['O aviso fica no ar por 60 dias, ou até você avisar que o pet voltou.', 'Não publique endereço completo, só bairro e cidade.', 'Quem achou: não entregue o animal sem confirmar que é o tutor.'], 'Como funciona'))
    body = f'''
{hero('band-car', 'Perdidos e achados', 'Perdidos e achados', 'Todo bicho merece <em>voltar para casa.</em>',
      'Perdeu o seu pet ou encontrou um animal na rua? Publique um aviso. A equipe revisa e a comunidade ajuda a reencontrar.',
      'basset', 'Basset de óculos de coração e suéter azul', btn('Publicar um aviso', '#publicar', 'dam') + btn('Ver avisos', '#avisos', 'pet', arrow=False))}

<section class="sec band-mar" id="avisos">
  <div class="wrap">
    <div class="sh">{kick('Avisos publicados')}<h2 data-r>Você viu <em>algum deles?</em></h2>
    <p class="lead" data-r>Avisos revisados pela equipe. Cada um sai do ar quando o pet volta para casa.</p></div>
    {feed('perdido,achado', 'Nenhum aviso publicado agora.', 'Que bom. Se você perdeu ou encontrou um animal, publique um aviso abaixo.', btn('Publicar um aviso', '#publicar', 'pet', arrow=False), filters=filt)}
  </div>
</section>

<section class="sec band-carl">
  <div class="wrap">
    <div class="sh">{kick('Primeiras horas')}<h2 data-r>O que fazer <em>agora.</em></h2></div>
    <div class="feats">{''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, i, c) in enumerate([
        ('Procure por perto', 'A maioria dos animais está a poucas quadras. Chame pelo nome em horários calmos.', 'pin', PET),
        ('Avise a vizinhança', 'Porteiros, pet shops, clínicas e grupos do bairro ajudam muito.', 'social', PET3),
        ('Publique o aviso', 'Foto nítida, bairro e sinais particulares fazem a diferença.', 'revista', DAM2),
        ('Encontrou um animal?', 'Confira se tem coleira ou plaquinha e leve a uma clínica para ler o microchip, se houver.', 'saude', VER2)]))}</div>
  </div>
  {curve(PET, 'w')}
</section>

<section class="sec band-pet" id="publicar">
  <div class="wrap g-split form-g">
    <div>{kick('Publicar um aviso', 'k-light')}<h2 data-r>Vamos ajudar <em>a encontrar.</em></h2>
    <p class="lead" data-r>O aviso passa por uma revisão rápida da equipe antes de ir ao ar.</p>
    <div class="rules-box on-dark" data-r><b>Cuidado com golpes</b><ul><li>{CHECK}<span>Nunca pague recompensa ou taxa antes de ver o animal.</span></li><li>{CHECK}<span>Peça uma foto atual ou um detalhe que só o tutor saberia.</span></li><li>{CHECK}<span>Combine encontros em lugar público e movimentado.</span></li></ul></div></div>
    {form}
  </div>
  {curve(MAR, 'w')}
</section>
'''
    return page('perdidos.html', 'Perdidos e achados · Dicanimal · ajude um pet a voltar para casa',
                'Perdeu o seu pet ou encontrou um animal? Publique um aviso revisado pela equipe Dicanimal e veja os animais perdidos e encontrados na sua região.',
                'perdidos', body)


# ================================================================ REVISTA
REV_CATS = [('saude', 'Saúde e prevenção', PET), ('comportamento', 'Comportamento', PET3), ('alimentacao', 'Alimentação', VER2),
            ('adocao', 'Adoção responsável', DAM), ('rotina', 'Rotina e bem-estar', CAR), ('historias', 'Histórias de tutores', DAM2), ('cidade', 'Agenda e cidade', PET2)]


def revista():
    chips = '<button type="button" aria-selected="true" data-rc="">Tudo</button>' + ''.join(f'<button type="button" aria-selected="false" data-rc="{k}">{n}</button>' for k, n, c in REV_CATS)
    texto = envio_form('texto', 'Escreva para a Revista', 'Tutores, veterinários, adestradores e protetores: envie o seu texto. A equipe edita e, se for publicado, assina com o seu nome.',
        f'''<div class="row2">{fl('Título do texto', 'titulo', req=True, attrs='maxlength="140"')}{sel('Editoria', 'editoria', [(k, n) for k, n, c in REV_CATS], first='Sugira uma editoria')}</div>
  <div class="row2">{fl('Sua profissão ou relação com os bichos', 'profissao', ph='Ex.: médica-veterinária, tutora, protetora')}{fl('Registro profissional (se houver)', 'registro', ph='Ex.: CRMV-SP 00000')}</div>
  {fl('Texto', 'texto', 'area', req=True, ph='Até 12 mil caracteres. Textos de saúde passam por revisão técnica antes de publicar.', attrs='rows="10" maxlength="12000"', full=True)}
  {fotos(2, 'Fotos suas ou do seu pet, com direito de uso.')}
  {quem(public=False)}''', 'Enviar texto', 'Texto recebido.', 'A equipe editorial lê todos os textos. Se ele for selecionado, entramos em contato para combinar a edição.',
        rule=rules(['O texto precisa ser seu, inédito e sem propaganda.', 'Saúde: só publica com revisão de profissional habilitado.', 'A equipe pode editar para o tom da Dicanimal; você revisa antes de publicar.']))
    pauta = envio_form('pauta', 'Sugira uma pauta', 'Qual assunto você quer ler na Revista? Uma dúvida, um tema da cidade, uma história.',
        f'''{fl('Sua sugestão', 'titulo', req=True, ph='Ex.: como apresentar um gato a um cão', attrs='maxlength="140"')}
  {fl('Conte mais (opcional)', 'texto', 'area', attrs='rows="3" maxlength="1500"', full=True)}
  {quem(public=False)}''', 'Enviar sugestão', 'Sugestão recebida.', 'Obrigado. As pautas mais pedidas entram no calendário editorial.', cls='form-sm')
    body = f'''
{hero('band-deep', 'Revista', 'Revista Dicanimal · desde a primeira edição', 'Informação de quem <em>ama bicho.</em>',
      'A revista que começou tudo agora é digital: dicas de cuidado com informação revisada, comportamento, adoção, histórias de tutores e a agenda pet da cidade.',
      'basset', 'Basset de óculos de coração e suéter azul', btn('Ler as matérias', '#materias', 'dam') + btn('Escrever para a Revista', '#escreva', 'line', arrow=False),
      S('revista', cls='seal seal-turn', label=False))}

<section class="sec band-mar" id="materias">
  <div class="wrap">
    <div class="sh">{kick('Matérias')}<h2 data-r>Para ler <em>com calma.</em></h2></div>
    <div class="tabs-wrap"><div class="tabs rev-tabs" data-rev-tabs role="tablist" aria-label="Editorias">{chips}</div></div>
    <div class="rev-feat" data-rev-destaque hidden></div>
    <div class="grid g3 rev-grid" data-materias hidden></div>
    <div class="feed-empty" data-materias-empty>{sym('fe-sym')}<div><b>As primeiras matérias estão em produção.</b><p>A equipe editorial prepara o relançamento da Revista no digital. Peça um aviso ou sugira o assunto que você quer ler.</p>{btn('Sugerir uma pauta', '#pauta', 'pet', arrow=False)}</div></div>
  </div>
</section>

<section class="sec band-carl">
  {wm('l')}
  <div class="wrap">
    <div class="sh">{kick('Editorias')}<h2 data-r>Sete assuntos, <em>um só cuidado.</em></h2>
    <p class="note" data-r>{paw()} Editorias propostas, a confirmar com a equipe.</p></div>
    <div class="ed-grid">{''.join(f'<a class="ed-it" data-r style="--c:{c};--d:{k}" href="#materias" data-rc-go="{key}"><i></i><b>{n}</b>{ARROW}</a>' for k, (key, n, c) in enumerate(REV_CATS))}</div>
  </div>
  {curve(PET, 'w')}
</section>

<section class="sec band-pet" id="escreva">
  <div class="wrap g-split form-g">
    <div>{kick('Faça parte da Revista', 'k-light')}<h2 data-r>A Revista também <em>é de quem lê.</em></h2>
    <p class="lead" data-r>Envie o seu texto ou sugira uma pauta. Tudo passa pela equipe editorial antes de ser publicado, com o seu nome na assinatura.</p>
    <div id="pauta">{pauta}</div></div>
    {texto}
  </div>
  {curve(CRE, 'w')}
</section>

<section class="sec band-cre">
  <div class="wrap g-split">
    <div class="sh">{kick('Newsletter')}<h2 data-r>A Revista <em>no seu e-mail.</em></h2><p class="lead" data-r>Um resumo com as melhores matérias e a agenda pet. Frequência a definir pela equipe.</p></div>
    {aviso_form('revista', 'Quero receber a Revista', 'Só o resumo da Revista, sem spam.', 'Quero receber')}
  </div>
</section>
'''
    return page('revista.html', 'Revista Dicanimal · saúde, comportamento, adoção e histórias de tutores',
                'A Revista Dicanimal no digital: matérias de saúde, comportamento, alimentação, adoção responsável e histórias de tutores. Envie o seu texto ou sugira uma pauta.',
                'revista', body, prev_ft=CRE)


def materia():
    body = f'''<article data-materia>
<section class="phero band-deep mat-hero">
  {wm('r')}
  <div class="wrap mat-w">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<a href="revista.html">Revista</a>{paw()}<span data-m="cat">Matéria</span></nav>
    <h1 data-m="titulo">Carregando…</h1>
    <p class="lead" data-m="linha"></p>
    <p class="mat-by" data-m="by"></p>
  </div>
  {curve(MAR, 'd')}
</section>
<section class="sec band-mar sec-t0">
  <div class="wrap mat-w">
    <figure class="mat-cover" data-m="capa" hidden></figure>
    <div class="prose mat-body" data-m="corpo"></div>
    <p class="note" data-m="revisao" hidden></p>
    <div class="mat-end">{sym('sym')}<p>Gostou? <a href="revista.html#escreva">Escreva para a Revista</a> ou <a href="revista.html#materias">leia mais matérias</a>.</p></div>
  </div>
</section>
</article>'''
    return page('materia.html', 'Matéria · Revista Dicanimal', 'Matéria da Revista Dicanimal.', 'revista', body, noindex=True)


# ================================================================ STORE
def store():
    body = f'''
{hero('band-carl', 'Store', 'Store Dicanimal', 'Uma Store, <em>dois catálogos.</em>',
      'Produtos com a identidade Dicanimal para pets e tutores, e produtos digitais como e-books e guias feitos pela equipe editorial. O pedido é fechado direto com a equipe.',
      'chihuahua', 'Chihuahua de chapéu de caubói azul e bandana do símbolo Dicanimal', btn('Ver o catálogo', '#catalogo', 'dam'),
      S('store', cls='seal seal-turn', label=False))}

<section class="sec band-mar" id="catalogo">
  <div class="wrap">
    <div class="sh">{kick('Catálogo')}<h2 data-r>Escolha <em>o catálogo.</em></h2></div>
    <div class="seg seg-feed" role="tablist" data-prod-tabs><button type="button" aria-selected="true" data-c="fisico">Produtos físicos</button><button type="button" aria-selected="false" data-c="digital">Digitais</button></div>
    <div class="grid g3 prod-grid" data-produtos="store" hidden></div>
    <div class="feed-empty" data-produtos-empty="store">{sym('fe-sym')}<div><b>O catálogo está sendo montado.</b><p>Os primeiros produtos físicos e digitais estão em definição com a equipe. Peça um aviso para saber quando a Store abrir.</p>{btn('Quero ser avisado', '#aviso', 'pet', arrow=False)}</div></div>
  </div>
</section>

<section class="sec band-carl">
  <div class="wrap g-split">
    <div class="sh">{kick('Como comprar')}<h2 data-r>Simples, <em>com atendimento de gente.</em></h2>
    <p class="lead" data-r>Nenhum pagamento acontece no site. Você escolhe, a equipe confirma disponibilidade, valores e entrega.</p></div>
    {steps([('Escolha o produto', 'Veja fotos, descrição e o catálogo físico ou digital.', 'sacola'),
            ('Fale com a equipe', 'Pelo botão do produto, você conversa com a equipe Dicanimal.', 'celular'),
            ('Receba', 'Físicos: entrega combinada na cidade. Digitais: envio do arquivo.', 'casa')])}
  </div>
  {curve(CRE, 'w')}
</section>

<section class="sec band-cre" id="aviso">
  <div class="wrap g-split">
    <div class="sh">{kick('Abertura da Store')}<h2 data-r>Seja o primeiro <em>a saber.</em></h2></div>
    {aviso_form('store', 'Avise quando a Store abrir', 'Um aviso quando os primeiros produtos estiverem disponíveis.')}
  </div>
</section>
'''
    return page('store.html', 'Store Dicanimal · produtos físicos e digitais para pets e tutores',
                'A Store Dicanimal: produtos físicos com a identidade da marca e produtos digitais como e-books e guias. Pedido direto com a equipe.',
                'store', body, prev_ft=CRE)


# ================================================================ KIDS
def kids():
    body = f'''
{hero('band-car', 'Kids', 'Dicanimal Kids', 'Histórias para quem <em>cresce com bicho.</em>',
      'Livros, histórias e atividades que ensinam, desde cedo, o cuidado e o respeito pelos animais. Para famílias e escolas.',
      'poodle', 'Poodle de chapéu de palha com flores', btn('Conhecer', '#livros', 'dam') + btn('Para escolas', '#escolas', 'pet', arrow=False),
      S('kids', cls='seal seal-turn', label=False))}

<section class="sec band-mar" id="livros">
  <div class="wrap">
    <div class="sh">{kick('Livros e atividades')}<h2 data-r>Para ler, brincar <em>e aprender junto.</em></h2>
    <p class="note" data-r>{paw()} Títulos já publicados e próximos lançamentos a confirmar com a equipe.</p></div>
    <div class="grid g3 prod-grid" data-produtos="kids" hidden></div>
    <div class="feed-empty" data-produtos-empty="kids">{sym('fe-sym')}<div><b>Os livros Kids chegam em breve.</b><p>A equipe prepara a vitrine dos livros e das atividades. Peça um aviso para saber dos lançamentos.</p>{btn('Quero ser avisado', '#aviso', 'pet', arrow=False)}</div></div>
  </div>
</section>

<section class="sec band-carl">
  {wm('r')}
  <div class="wrap">
    <div class="sh">{kick('O que a criança aprende')}<h2 data-r>Cuidado <em>se aprende cedo.</em></h2></div>
    <div class="feats">{''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p></div>' for k, (t, d, i, c) in enumerate([
        ('Respeito', 'Bicho sente, tem vontade e precisa de espaço.', 'coracao', DAM2),
        ('Responsabilidade', 'Água, comida, passeio e carinho todo dia.', 'desperta', PET),
        ('Adoção', 'Por que adotar e como receber um novo amigo.', 'casa', VER2),
        ('Natureza', 'Os bichos da cidade e do campo e como protegê-los.', 'folha', PET3)]))}</div>
  </div>
  {curve(PET, 'w')}
</section>

<section class="sec band-pet" id="escolas">
  <div class="wrap g-split form-g">
    <div>{kick('Para escolas', 'k-light')}<h2 data-r>Leve a Dicanimal <em>para a sala de aula.</em></h2>
    <p class="lead" data-r>Leituras, atividades e conversas sobre cuidado animal. O formato para escolas está em definição com a equipe.</p></div>
    {aviso_form('kids-escolas', 'Quero para a minha escola', 'Deixe o contato da escola e a equipe apresenta as possibilidades.', 'Quero saber mais', dark=True)}
  </div>
  {curve(CRE, 'w')}
</section>

<section class="sec band-cre" id="aviso">
  <div class="wrap g-split">
    <div class="sh">{kick('Lançamentos')}<h2 data-r>Avise quando <em>sair livro novo.</em></h2></div>
    {aviso_form('kids', 'Avise sobre os livros Kids', 'Um aviso a cada lançamento.')}
  </div>
</section>
'''
    return page('kids.html', 'Dicanimal Kids · livros e atividades sobre cuidado com os animais',
                'Dicanimal Kids: livros, histórias e atividades que ensinam às crianças o cuidado e o respeito pelos animais. Para famílias e escolas.',
                'kids', body, prev_ft=CRE)


# ================================================================ CONTA DO TUTOR
def conta():
    parts = [('Favoritos', 'Guarde profissionais do Guia, matérias e animais da vitrine.', 'estrela', DAM2),
             ('Meu pet', 'Nome, idade, vacinas e lembretes de cuidado num só lugar.', 'coleira', PET),
             ('Meus envios', 'Acompanhe a análise dos seus anúncios, textos e cadastros.', 'revista', PET3),
             ('Avisos', 'Escolha o que quer receber: Guia, Adote, Revista, Store.', 'desperta', VER2)]
    pc = ''.join(f'<div class="feat" data-r style="--c:{c};--d:{k}"><span class="tile">{ic(i)}</span><h3>{t}</h3><p>{d}</p><span class="soon">em breve</span></div>' for k, (t, d, i, c) in enumerate(parts))
    body = f'''
<section class="phero band-deep">
  {wm('r')}
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Conta do tutor</span></nav>
    {kick('Conta do tutor', 'k-light')}
    <h1 data-r>Uma conta, <em>o universo inteiro.</em></h1>
    <p class="lead" data-r>A conta do tutor está em preparação. Enquanto isso, tudo no site funciona sem cadastro: buscar no Guia, adotar, publicar avisos e escrever para a Revista.</p>
  </div>
  {curve(MAR, 'd')}
</section>
<section class="sec band-mar">
  <div class="wrap">
    <div class="sh">{kick('O que vai ter')}<h2 data-r>Tudo do seu pet <em>num lugar só.</em></h2></div>
    <div class="feats">{pc}</div>
  </div>
</section>
<section class="sec band-cre">
  <div class="wrap g-split">
    <div class="sh">{kick('Abertura')}<h2 data-r>Quer ser <em>dos primeiros?</em></h2><p class="lead" data-r>É da equipe Dicanimal? <a href="admin/index.html">Entre no painel</a>.</p></div>
    {aviso_form('conta', 'Avise quando a conta abrir', 'Um aviso quando a conta do tutor estiver pronta.')}
  </div>
</section>
'''
    return page('conta.html', 'Conta do tutor · Dicanimal', 'A conta do tutor Dicanimal: favoritos, perfil do pet, envios e avisos num só lugar. Em preparação.', 'conta', body, prev_ft=CRE)


# ================================================================ UNIVERSO (mapa de tudo)
FRONTS = [
    ('guia.html', 'Guia Animal', 'Profissionais e serviços pet perto de você.', 'parceiro', VER, 'no ar'),
    ('mapa.html', 'Mapa', 'Quem atende na sua região, no mapa.', 'parceiro', PET3, 'no ar'),
    ('adote.html', 'Adote', 'Animais esperando um lar e adoção responsável.', 'adocao', DAM, 'no ar'),
    ('protetores.html', 'Protetores e ONGs', 'A rede de proteção, voluntariado e feiras.', 'adote', VER2, 'no ar'),
    ('perdidos.html', 'Perdidos e achados', 'Avisos para ajudar cada pet a voltar para casa.', 'parceiro', CAR, 'no ar'),
    ('revista.html', 'Revista', 'Matérias, histórias e a agenda pet.', 'revista', PET, 'no ar'),
    ('store.html', 'Store', 'Produtos físicos e digitais.', 'store', DAM2, 'em preparação'),
    ('kids.html', 'Kids', 'Livros e atividades para crianças.', 'kids', PET, 'em preparação'),
    ('anuncie.html', 'Anuncie', 'Sua empresa no Guia e no Mapa.', 'parceiro', PET2, 'no ar'),
    ('conta.html', 'Conta do tutor', 'Favoritos, meu pet e avisos.', 'parceiro', PET3, 'em preparação'),
]


def universo():
    cards = ''.join(f'<a class="front" href="{h}" style="--c:{c}"><span class="front-s">{S(sk, cls="seal", label=False)}</span><span class="st{" st-live" if st == "no ar" else ""}"><i></i>{st}</span><h3>{t}</h3><p>{d}</p><span class="go">Abrir {ARROW}</span></a>' for h, t, d, sk, c, st in FRONTS)
    body = f'''
<section class="phero band-deep">
  {wm('r')}
  <div class="wrap">
    <nav class="crumbs" aria-label="Você está em"><a href="index.html">Início</a>{paw()}<span>Universo Dicanimal</span></nav>
    {kick('O Universo Pet', 'k-light')}
    <h1 data-r>Tudo da Dicanimal, <em>num só lugar.</em></h1>
    <p class="lead" data-r>Guia, causa, comunidade, conteúdo e loja. Cada frente com o seu selo, todas com o mesmo cuidado.</p>
  </div>
  {curve(MAR, 'd')}
</section>
<section class="sec band-mar">
  <div class="wrap"><div class="uni-grid">{cards}</div></div>
</section>
'''
    return page('universo.html', 'Universo Dicanimal · Guia, Adote, Perdidos e achados, Revista, Store e Kids',
                'Todas as frentes da Dicanimal: Guia Animal, Mapa, Adote, Protetores e ONGs, Perdidos e achados, Revista, Store, Kids e a conta do tutor.',
                'universo', body)


def pages():
    return [('adote.html', adote()), ('animal.html', animal()), ('protetores.html', protetores()), ('perdidos.html', perdidos()),
            ('revista.html', revista()), ('materia.html', materia()), ('store.html', store()), ('kids.html', kids()),
            ('conta.html', conta()), ('universo.html', universo())]

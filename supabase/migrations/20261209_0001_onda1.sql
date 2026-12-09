-- =====================================================================
-- Dicanimal · Onda 1 (Fundação + Guia + Mapa)
-- Modelo de dados do Blueprint da Onda 1, com RLS.
-- Regra de ouro: o público só enxerga o que a equipe publicou.
-- =====================================================================

create extension if not exists unaccent with schema extensions;
create extension if not exists pg_trgm with schema extensions;

-- ---------- Tipos ----------
create type public.status_publicacao as enum
  ('rascunho','pendente','aprovado','agendado','publicado','em_revisao','arquivado','recusado');
create type public.papel_equipe as enum ('admin','editor','comercial','leitura');
create type public.tipo_contato as enum ('whatsapp','telefone','email','instagram','site');
create type public.status_lead as enum ('novo','em_conversa','proposta','fechado','perdido');
create type public.status_assinatura as enum ('ativa','pausada','encerrada');
create type public.papel_midia as enum ('capa','logo','galeria');
create type public.tipo_evento as enum ('visita_perfil','clique_whatsapp','clique_rota','clique_telefone','busca');

-- ---------- Equipe e papéis ----------
create table public.equipe (
  user_id    uuid primary key references auth.users(id) on delete cascade,
  nome       text not null,
  email      text,
  papel      public.papel_equipe not null default 'leitura',
  ativo      boolean not null default true,
  criado_em  timestamptz not null default now()
);

create or replace function public.papel_atual()
returns public.papel_equipe language sql stable security definer set search_path = public as $$
  select papel from public.equipe where user_id = auth.uid() and ativo
$$;
create or replace function public.eh_equipe() returns boolean language sql stable security definer set search_path = public as $$
  select exists(select 1 from public.equipe where user_id = auth.uid() and ativo)
$$;
create or replace function public.pode_editar() returns boolean language sql stable security definer set search_path = public as $$
  select coalesce(public.papel_atual() in ('admin','editor','comercial'), false)
$$;
create or replace function public.pode_publicar() returns boolean language sql stable security definer set search_path = public as $$
  select coalesce(public.papel_atual() in ('admin','editor'), false)
$$;
create or replace function public.eh_admin() returns boolean language sql stable security definer set search_path = public as $$
  select coalesce(public.papel_atual() = 'admin', false)
$$;
create or replace function public.pode_comercial() returns boolean language sql stable security definer set search_path = public as $$
  select coalesce(public.papel_atual() in ('admin','comercial'), false)
$$;

-- ---------- Taxonomia ----------
create table public.categorias (
  id        bigint generated always as identity primary key,
  slug      text not null unique,
  nome      text not null,
  icone     text not null default 'pata',
  cor       text not null default '#15568C',
  ordem     int not null default 0,
  ativa     boolean not null default true
);
create table public.especialidades (
  id            bigint generated always as identity primary key,
  categoria_id  bigint not null references public.categorias(id) on delete cascade,
  slug          text not null,
  nome          text not null,
  ativa         boolean not null default true,
  unique (categoria_id, slug)
);

-- ---------- Parceiros (cadastro mestre) ----------
create table public.parceiros (
  id                   uuid primary key default gen_random_uuid(),
  slug                 text not null unique check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  nome                 text not null,
  resumo               text,
  descricao            text,
  categoria_id         bigint references public.categorias(id),
  servicos             text[] not null default '{}',
  horarios             jsonb not null default '[]'::jsonb,   -- [{"dia":"Segunda a sexta","horas":"08h às 18h"}]
  status               public.status_publicacao not null default 'rascunho',
  patrocinado          boolean not null default false,
  selo_verificado      boolean not null default false,
  destaque_ordem       int not null default 0,
  agendado_para        timestamptz,
  publicado_em         timestamptz,
  motivo_recusa        text,
  notas_internas       text,
  criado_por           uuid references auth.users(id),
  revisado_por         uuid references auth.users(id),
  revisado_em          timestamptz,
  criado_em            timestamptz not null default now(),
  atualizado_em        timestamptz not null default now()
);
create index parceiros_status_idx on public.parceiros(status);
create index parceiros_categoria_idx on public.parceiros(categoria_id);

create table public.parceiro_especialidades (
  parceiro_id      uuid references public.parceiros(id) on delete cascade,
  especialidade_id bigint references public.especialidades(id) on delete cascade,
  primary key (parceiro_id, especialidade_id)
);
create table public.parceiro_contatos (
  id           bigint generated always as identity primary key,
  parceiro_id  uuid not null references public.parceiros(id) on delete cascade,
  tipo         public.tipo_contato not null,
  valor        text not null,
  principal    boolean not null default false
);
create index on public.parceiro_contatos(parceiro_id);
create table public.parceiro_localizacao (
  parceiro_id  uuid primary key references public.parceiros(id) on delete cascade,
  cep          text,
  logradouro   text,
  numero       text,
  complemento  text,
  bairro       text,
  cidade       text not null,
  uf           char(2) not null default 'SP',
  lat          double precision check (lat between -90 and 90),
  lng          double precision check (lng between -180 and 180),
  atende_domicilio boolean not null default false
);
create index on public.parceiro_localizacao(cidade);

-- ---------- Planos e assinaturas ----------
create table public.planos (
  id            bigint generated always as identity primary key,
  slug          text not null unique,
  nome          text not null,
  nivel         int not null,
  descricao     text,
  preco_mensal  numeric(10,2),          -- null = a confirmar
  beneficios    text[] not null default '{}',
  ativo         boolean not null default true
);
create table public.assinaturas (
  id           bigint generated always as identity primary key,
  parceiro_id  uuid not null references public.parceiros(id) on delete cascade,
  plano_id     bigint not null references public.planos(id),
  status       public.status_assinatura not null default 'ativa',
  inicio       date not null default current_date,
  fim          date,
  valor        numeric(10,2),
  observacao   text,
  criado_em    timestamptz not null default now()
);
create index on public.assinaturas(parceiro_id);

-- ---------- Mídia ----------
create table public.midia (
  id                uuid primary key default gen_random_uuid(),
  caminho           text not null unique,         -- caminho no bucket "midia"
  alt               text,
  autorizacao_uso   boolean not null default false,
  autorizacao_nota  text,
  enviado_por       uuid references auth.users(id),
  criado_em         timestamptz not null default now()
);
create table public.parceiro_midia (
  parceiro_id  uuid references public.parceiros(id) on delete cascade,
  midia_id     uuid references public.midia(id) on delete cascade,
  papel        public.papel_midia not null default 'galeria',
  ordem        int not null default 0,
  primary key (parceiro_id, midia_id)
);

-- ---------- Métricas ----------
create table public.eventos_metricas (
  id           bigint generated always as identity primary key,
  parceiro_id  uuid references public.parceiros(id) on delete cascade,
  tipo         public.tipo_evento not null,
  termo        text,
  criado_em    timestamptz not null default now()
);
create index on public.eventos_metricas(parceiro_id, tipo);

-- ---------- Leads (CRM comercial) ----------
create table public.leads (
  id               uuid primary key default gen_random_uuid(),
  empresa          text not null check (length(empresa) between 1 and 160),
  nome             text not null check (length(nome) between 1 and 120),
  categoria        text,
  cidade           text,
  whatsapp         text not null check (length(whatsapp) between 8 and 30),
  plano_interesse  text,
  mensagem         text check (mensagem is null or length(mensagem) <= 2000),
  origem           text not null default 'anuncie',
  consentimento    boolean not null check (consentimento),
  status           public.status_lead not null default 'novo',
  responsavel      uuid references auth.users(id),
  parceiro_id      uuid references public.parceiros(id) on delete set null,
  notas            text,
  criado_em        timestamptz not null default now(),
  atualizado_em    timestamptz not null default now()
);
create index on public.leads(status);

-- Lista de espera (avisos de abertura das frentes "em breve")
create table public.avisos (
  id             bigint generated always as identity primary key,
  area           text not null check (length(area) <= 60),
  nome           text check (nome is null or length(nome) <= 120),
  contato        text not null check (length(contato) between 5 and 160),
  consentimento  boolean not null check (consentimento),
  criado_em      timestamptz not null default now()
);

-- ---------- Auditoria ----------
create table public.auditoria (
  id          bigint generated always as identity primary key,
  user_id     uuid,
  tabela      text not null,
  registro    text,
  acao        text not null,
  antes       jsonb,
  depois      jsonb,
  criado_em   timestamptz not null default now()
);
create index on public.auditoria(tabela, registro);

create or replace function public.registrar_auditoria() returns trigger
language plpgsql security definer set search_path = public as $$
declare reg text;
begin
  reg := coalesce((to_jsonb(new)->>'id'), (to_jsonb(old)->>'id'), (to_jsonb(new)->>'parceiro_id'), (to_jsonb(old)->>'parceiro_id'));
  insert into public.auditoria(user_id, tabela, registro, acao, antes, depois)
  values (auth.uid(), tg_table_name, reg, lower(tg_op),
          case when tg_op <> 'INSERT' then to_jsonb(old) end,
          case when tg_op <> 'DELETE' then to_jsonb(new) end);
  return coalesce(new, old);
end $$;

do $$ declare t text; begin
  foreach t in array array['parceiros','parceiro_contatos','parceiro_localizacao','parceiro_especialidades','parceiro_midia',
                           'categorias','especialidades','planos','assinaturas','midia','leads','equipe'] loop
    execute format('create trigger aud_%1$s after insert or update or delete on public.%1$I for each row execute function public.registrar_auditoria()', t);
  end loop;
end $$;

-- ---------- Regras de publicação ----------
create or replace function public.regras_parceiro() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  new.atualizado_em := now();
  if tg_op = 'INSERT' then
    new.criado_por := coalesce(new.criado_por, auth.uid());
  end if;
  -- só admin/editor aprova, agenda, publica ou recusa
  if new.status in ('aprovado','agendado','publicado','recusado')
     and (tg_op = 'INSERT' or new.status is distinct from old.status)
     and auth.uid() is not null and not public.pode_publicar() then
    raise exception 'Somente admin ou editor podem mudar o status do perfil para %', new.status using errcode = '42501';
  end if;
  -- comercial não mexe em selo nem patrocínio
  if auth.uid() is not null and not public.pode_publicar()
     and (tg_op = 'INSERT' and (new.selo_verificado or new.patrocinado)
          or tg_op = 'UPDATE' and (new.selo_verificado is distinct from old.selo_verificado or new.patrocinado is distinct from old.patrocinado)) then
    raise exception 'Somente admin ou editor alteram selo e patrocínio' using errcode = '42501';
  end if;
  if new.status = 'agendado' and new.agendado_para is null then
    raise exception 'Informe a data para agendar a publicação';
  end if;
  if new.status = 'recusado' and coalesce(trim(new.motivo_recusa),'') = '' then
    raise exception 'Informe o motivo da recusa';
  end if;
  if new.status = 'publicado' and (tg_op = 'INSERT' or old.status is distinct from 'publicado') then
    new.publicado_em := now();
  end if;
  if new.status in ('aprovado','agendado','publicado','recusado') and (tg_op = 'INSERT' or new.status is distinct from old.status) then
    new.revisado_por := auth.uid(); new.revisado_em := now();
  end if;
  return new;
end $$;
create trigger regras_parceiro before insert or update on public.parceiros
  for each row execute function public.regras_parceiro();

create or replace function public.toca_atualizado() returns trigger language plpgsql as $$
begin new.atualizado_em := now(); return new; end $$;
create trigger toca_leads before update on public.leads for each row execute function public.toca_atualizado();

-- Visível ao público: publicado, ou agendado cuja data já chegou
create or replace function public.parceiro_visivel(p uuid) returns boolean
language sql stable security definer set search_path = public as $$
  select exists(select 1 from public.parceiros
                where id = p and (status = 'publicado' or (status = 'agendado' and agendado_para <= now())))
$$;

-- ---------- RLS ----------
alter table public.equipe enable row level security;
alter table public.categorias enable row level security;
alter table public.especialidades enable row level security;
alter table public.parceiros enable row level security;
alter table public.parceiro_especialidades enable row level security;
alter table public.parceiro_contatos enable row level security;
alter table public.parceiro_localizacao enable row level security;
alter table public.planos enable row level security;
alter table public.assinaturas enable row level security;
alter table public.midia enable row level security;
alter table public.parceiro_midia enable row level security;
alter table public.eventos_metricas enable row level security;
alter table public.leads enable row level security;
alter table public.avisos enable row level security;
alter table public.auditoria enable row level security;

-- equipe
create policy equipe_ver on public.equipe for select to authenticated using (user_id = auth.uid() or public.eh_equipe());
create policy equipe_admin on public.equipe for all to authenticated using (public.eh_admin()) with check (public.eh_admin());

-- taxonomia e planos: leitura pública do que está ativo; escrita admin/editor
create policy cat_ler on public.categorias for select using (ativa or public.eh_equipe());
create policy cat_editar on public.categorias for all to authenticated using (public.pode_publicar()) with check (public.pode_publicar());
create policy esp_ler on public.especialidades for select using (ativa or public.eh_equipe());
create policy esp_editar on public.especialidades for all to authenticated using (public.pode_publicar()) with check (public.pode_publicar());
create policy planos_ler on public.planos for select using (ativo or public.eh_equipe());
create policy planos_editar on public.planos for all to authenticated using (public.eh_admin()) with check (public.eh_admin());

-- parceiros
create policy parc_publico on public.parceiros for select using (public.parceiro_visivel(id) or public.eh_equipe());
create policy parc_inserir on public.parceiros for insert to authenticated with check (public.pode_editar());
create policy parc_editar on public.parceiros for update to authenticated using (public.pode_editar()) with check (public.pode_editar());
create policy parc_apagar on public.parceiros for delete to authenticated using (public.eh_admin());

-- filhos do parceiro
create policy pe_ler on public.parceiro_especialidades for select using (public.parceiro_visivel(parceiro_id) or public.eh_equipe());
create policy pe_editar on public.parceiro_especialidades for all to authenticated using (public.pode_editar()) with check (public.pode_editar());
create policy pc_ler on public.parceiro_contatos for select using (public.parceiro_visivel(parceiro_id) or public.eh_equipe());
create policy pc_editar on public.parceiro_contatos for all to authenticated using (public.pode_editar()) with check (public.pode_editar());
create policy pl_ler on public.parceiro_localizacao for select using (public.parceiro_visivel(parceiro_id) or public.eh_equipe());
create policy pl_editar on public.parceiro_localizacao for all to authenticated using (public.pode_editar()) with check (public.pode_editar());
create policy pm_ler on public.parceiro_midia for select using (public.parceiro_visivel(parceiro_id) or public.eh_equipe());
create policy pm_editar on public.parceiro_midia for all to authenticated using (public.pode_editar()) with check (public.pode_editar());

-- mídia: público só vê o que está ligado a perfil visível e tem autorização de uso
create policy midia_ler on public.midia for select using (
  public.eh_equipe() or (autorizacao_uso and exists(select 1 from public.parceiro_midia pm where pm.midia_id = id and public.parceiro_visivel(pm.parceiro_id))));
create policy midia_editar on public.midia for all to authenticated using (public.pode_editar()) with check (public.pode_editar());

-- assinaturas: só equipe comercial/admin
create policy ass_ler on public.assinaturas for select to authenticated using (public.eh_equipe());
create policy ass_editar on public.assinaturas for all to authenticated using (public.pode_comercial()) with check (public.pode_comercial());

-- métricas: qualquer um registra evento de perfil visível; só equipe lê
create policy ev_registrar on public.eventos_metricas for insert to anon, authenticated
  with check (parceiro_id is null or public.parceiro_visivel(parceiro_id));
create policy ev_ler on public.eventos_metricas for select to authenticated using (public.eh_equipe());

-- leads: formulário público cria; equipe lê; comercial/admin trabalha
create policy leads_criar on public.leads for insert to anon, authenticated
  with check (consentimento and status = 'novo' and responsavel is null and parceiro_id is null and notas is null);
create policy leads_ler on public.leads for select to authenticated using (public.eh_equipe());
create policy leads_editar on public.leads for update to authenticated using (public.pode_comercial()) with check (public.pode_comercial());
create policy leads_apagar on public.leads for delete to authenticated using (public.eh_admin());

create policy avisos_criar on public.avisos for insert to anon, authenticated with check (consentimento);
create policy avisos_ler on public.avisos for select to authenticated using (public.eh_equipe());

create policy aud_ler on public.auditoria for select to authenticated using (public.eh_admin());

-- ---------- Visão pública do Guia (uma linha por parceiro visível) ----------
create or replace view public.guia_publico with (security_invoker = true) as
select p.id, p.slug, p.nome, p.resumo, p.descricao, p.servicos, p.horarios,
       p.patrocinado, p.selo_verificado, p.destaque_ordem, p.publicado_em,
       c.slug as categoria_slug, c.nome as categoria, c.icone as categoria_icone, c.cor as categoria_cor,
       l.bairro, l.cidade, l.uf, l.lat, l.lng, l.logradouro, l.numero, l.atende_domicilio,
       (select pc.valor from public.parceiro_contatos pc where pc.parceiro_id = p.id and pc.tipo = 'whatsapp' order by pc.principal desc, pc.id limit 1) as whatsapp,
       (select pc.valor from public.parceiro_contatos pc where pc.parceiro_id = p.id and pc.tipo = 'telefone' order by pc.principal desc, pc.id limit 1) as telefone,
       (select pc.valor from public.parceiro_contatos pc where pc.parceiro_id = p.id and pc.tipo = 'instagram' order by pc.principal desc, pc.id limit 1) as instagram,
       (select m.caminho from public.parceiro_midia pm join public.midia m on m.id = pm.midia_id
         where pm.parceiro_id = p.id and pm.papel = 'capa' and m.autorizacao_uso order by pm.ordem limit 1) as capa,
       (select m.caminho from public.parceiro_midia pm join public.midia m on m.id = pm.midia_id
         where pm.parceiro_id = p.id and pm.papel = 'logo' and m.autorizacao_uso order by pm.ordem limit 1) as logo,
       coalesce((select array_agg(e.nome order by e.nome) from public.parceiro_especialidades pe
         join public.especialidades e on e.id = pe.especialidade_id where pe.parceiro_id = p.id), '{}') as especialidades,
       lower(extensions.unaccent(concat_ws(' ', p.nome, p.resumo, c.nome, l.bairro, l.cidade, array_to_string(p.servicos,' '),
         (select string_agg(e.nome,' ') from public.parceiro_especialidades pe join public.especialidades e on e.id = pe.especialidade_id where pe.parceiro_id = p.id)))) as busca
from public.parceiros p
left join public.categorias c on c.id = p.categoria_id
left join public.parceiro_localizacao l on l.parceiro_id = p.id
where public.parceiro_visivel(p.id);

grant select on public.guia_publico to anon, authenticated;

-- ---------- Painel: dar papel a um usuário pelo e-mail (só admin) ----------
create or replace function public.definir_papel(p_email text, p_papel public.papel_equipe, p_nome text default null)
returns void language plpgsql security definer set search_path = public as $$
declare uid uuid;
begin
  if not public.eh_admin() then raise exception 'Somente admin' using errcode = '42501'; end if;
  select id into uid from auth.users where lower(email) = lower(trim(p_email));
  if uid is null then raise exception 'Nenhuma conta com esse e-mail. Peça para a pessoa criar a conta na tela de entrada do painel primeiro.'; end if;
  insert into public.equipe(user_id, nome, email, papel) values (uid, coalesce(nullif(trim(p_nome),''), split_part(p_email,'@',1)), lower(trim(p_email)), p_papel)
  on conflict (user_id) do update set papel = excluded.papel, ativo = true, nome = coalesce(nullif(trim(p_nome),''), public.equipe.nome);
end $$;
revoke all on function public.definir_papel(text, public.papel_equipe, text) from public, anon;
grant execute on function public.definir_papel(text, public.papel_equipe, text) to authenticated;

-- Resumo do painel (contagens) num só pedido
create or replace function public.resumo_painel() returns jsonb
language sql stable security definer set search_path = public as $$
  select case when not public.eh_equipe() then null else jsonb_build_object(
    'leads_novos', (select count(*) from leads where status = 'novo'),
    'a_revisar', (select count(*) from parceiros where status in ('pendente','em_revisao')),
    'publicados', (select count(*) from parceiros where public.parceiro_visivel(id)),
    'renovacoes', (select count(*) from assinaturas where status = 'ativa' and fim is not null and fim <= current_date + 30),
    'por_status', (select coalesce(jsonb_object_agg(status, n), '{}') from (select status, count(*) n from parceiros group by status) s),
    'funil', (select coalesce(jsonb_object_agg(status, n), '{}') from (select status, count(*) n from leads group by status) s),
    'avisos', (select count(*) from avisos)
  ) end
$$;
grant execute on function public.resumo_painel() to authenticated;

-- ---------- Storage: bucket público "midia" (escrita só da equipe) ----------
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('midia', 'midia', true, 5242880, array['image/jpeg','image/png','image/webp'])
on conflict (id) do nothing;
create policy midia_upload on storage.objects for insert to authenticated with check (bucket_id = 'midia' and public.pode_editar());
create policy midia_update on storage.objects for update to authenticated using (bucket_id = 'midia' and public.pode_editar());
create policy midia_delete on storage.objects for delete to authenticated using (bucket_id = 'midia' and public.pode_editar());

-- ---------- Dados de base (só o que já está decidido nos documentos) ----------
-- Planos: nomes e ordem definidos nos docs; preços e benefícios finais a confirmar com a Paula.
insert into public.planos (slug, nome, nivel, descricao, preco_mensal, beneficios) values
  ('gratuito', 'Cadastro básico', 0, 'Camada gratuita prevista. Regras a confirmar.', 0, array['Cadastro básico no Guia, com revisão da equipe']),
  ('presenca', 'Presença', 1, 'Para estar no Guia e ser encontrado.', null, array['Perfil completo no Guia Animal','1 categoria principal','Pin no Mapa de especialistas','Botão de WhatsApp direto']),
  ('destaque', 'Destaque', 2, 'Mais visibilidade e prova social.', null, array['Tudo do Presença','Selo de Destaque no perfil','Prioridade na busca da categoria','Galeria ampliada','Estatísticas básicas de visitas']),
  ('premium',  'Premium', 3, 'O topo da sua categoria.', null, array['Tudo do Destaque','Topo da categoria','Banner em destaque no Guia','Mais de uma unidade','Destaque na Home']);

-- Categorias iniciais usadas no site (lista final em validação com a equipe)
insert into public.categorias (slug, nome, icone, cor, ordem) values
  ('veterinaria', 'Veterinária', 'saude', '#15568C', 1),
  ('pet-shop', 'Pet shop', 'sacola', '#E84393', 2),
  ('banho-e-tosa', 'Banho e tosa', 'focinho', '#50AEEB', 3),
  ('adestramento', 'Adestramento', 'estrela', '#2E9E6B', 4),
  ('hospedagem', 'Hospedagem', 'casa', '#1E6AAB', 5),
  ('passeio-e-day-care', 'Passeio e day care', 'pata', '#C9307A', 6);

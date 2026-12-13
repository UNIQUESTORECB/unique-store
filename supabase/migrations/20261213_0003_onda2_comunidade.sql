-- =====================================================================
-- Dicanimal · Onda 2 (Comunidade, Revista, Store, Kids)
-- Tudo que o público envia entra como "pendente" e só aparece depois
-- que a equipe aprova e publica no painel. Contatos nunca ficam
-- públicos sem autorização explícita de quem enviou.
-- =====================================================================

-- ---------- Envios do público (fila única de moderação) ----------
create type public.tipo_envio as enum (
  'adocao',          -- animal para adoção (protetor, ONG ou tutor)
  'interesse',       -- pessoa interessada em adotar um animal publicado
  'protetor',        -- cadastro de protetor independente ou ONG
  'historia',        -- história de adoção para a Revista/Adote
  'perdido',         -- animal perdido
  'achado',          -- animal encontrado
  'texto',           -- texto enviado para a Revista
  'pauta',           -- sugestão de pauta
  'indicacao',       -- indicação de empresa para o Guia
  'evento'           -- feira de adoção ou evento pet
);
create type public.status_envio as enum ('pendente','em_analise','publicado','recusado','encerrado','arquivado');

create table public.envios (
  id               uuid primary key default gen_random_uuid(),
  tipo             public.tipo_envio not null,
  status           public.status_envio not null default 'pendente',
  titulo           text not null check (length(titulo) between 2 and 140),
  texto            text check (texto is null or length(texto) <= 12000),
  especie          text check (especie is null or especie in ('cao','gato','outro')),
  porte            text check (porte is null or porte in ('pequeno','medio','grande')),
  sexo             text check (sexo is null or sexo in ('macho','femea','nao_sei')),
  idade            text check (idade is null or length(idade) <= 40),
  cidade           text check (cidade is null or length(cidade) <= 80),
  uf               text check (uf is null or length(uf) = 2),
  bairro           text check (bairro is null or length(bairro) <= 80),
  data_ref         date,                       -- dia em que sumiu/foi achado, data do evento
  fotos            text[] not null default '{}' check (cardinality(fotos) <= 4),
  dados            jsonb not null default '{}'::jsonb,  -- campos próprios de cada tipo
  ref_id           uuid references public.envios(id) on delete set null, -- ex.: interesse -> animal
  nome             text not null check (length(nome) between 1 and 120),
  contato          text not null check (length(contato) between 5 and 160),
  contato_publico  boolean not null default false,
  consentimento    boolean not null check (consentimento),
  notas_equipe     text,
  motivo_recusa    text,
  revisado_por     uuid references auth.users(id),
  publicado_em     timestamptz,
  expira_em        timestamptz,
  criado_em        timestamptz not null default now(),
  atualizado_em    timestamptz not null default now()
);
create index on public.envios(tipo, status);
create index on public.envios(criado_em desc);
create trigger toca_envios before update on public.envios for each row execute function public.toca_atualizado();

-- O público só cria como pendente e nunca preenche campos da equipe
create or replace function public.regras_envio() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if not public.eh_equipe() then
    if tg_op = 'INSERT' then
      new.status := 'pendente';
      new.notas_equipe := null; new.motivo_recusa := null; new.revisado_por := null;
      new.publicado_em := null; new.expira_em := null;
    else
      raise exception 'apenas a equipe altera envios';
    end if;
  else
    if new.status = 'publicado' and (tg_op = 'INSERT' or old.status is distinct from 'publicado') then
      new.publicado_em := now(); new.revisado_por := auth.uid();
      -- perdidos/achados saem do ar sozinhos em 60 dias, se ninguém encerrar antes
      if new.tipo in ('perdido','achado') and new.expira_em is null then new.expira_em := now() + interval '60 days'; end if;
    end if;
    if new.status in ('recusado','encerrado') then new.revisado_por := auth.uid(); end if;
  end if;
  return new;
end $$;
create trigger regras_envio before insert or update on public.envios for each row execute function public.regras_envio();
create trigger aud_envios after update or delete on public.envios for each row execute function public.registrar_auditoria();

alter table public.envios enable row level security;
create policy envios_criar on public.envios for insert to anon, authenticated
  with check (consentimento and status = 'pendente');
create policy envios_ler on public.envios for select to authenticated using (public.eh_equipe());
create policy envios_editar on public.envios for update to authenticated using (public.pode_editar()) with check (public.pode_editar());
create policy envios_apagar on public.envios for delete to authenticated using (public.eh_admin());

-- Vitrine pública: só publicados, sem expirar, e só os campos seguros.
-- Contato aparece apenas se quem enviou autorizou.
create or replace view public.envios_publicos with (security_invoker = false) as
  select id, tipo, titulo, texto, especie, porte, sexo, idade, cidade, uf, bairro, data_ref, fotos,
         dados - 'privado' as dados, publicado_em,
         case when contato_publico then contato end as contato,
         case when contato_publico then nome end as nome
  from public.envios
  where status = 'publicado' and (expira_em is null or expira_em > now())
    and tipo in ('adocao','protetor','historia','perdido','achado','evento');
grant select on public.envios_publicos to anon, authenticated;

-- ---------- Revista ----------
create table public.revista_categorias (
  id     bigint generated always as identity primary key,
  slug   text not null unique,
  nome   text not null,
  cor    text not null default '#15568C',
  ordem  int not null default 0,
  ativa  boolean not null default true
);
create table public.materias (
  id             uuid primary key default gen_random_uuid(),
  slug           text not null unique check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  titulo         text not null check (length(titulo) between 3 and 160),
  linha_fina     text check (linha_fina is null or length(linha_fina) <= 280),
  corpo          text,
  capa           text,
  categoria_id   bigint references public.revista_categorias(id) on delete set null,
  autor_nome     text,
  envio_id       uuid references public.envios(id) on delete set null,  -- quando veio de um texto enviado
  revisao_tecnica text,   -- ex.: "Revisado por médica-veterinária CRMV ..." (saúde exige revisão humana)
  destaque       boolean not null default false,
  status         public.status_publicacao not null default 'rascunho',
  publicado_em   timestamptz,
  agendado_para  timestamptz,
  criado_em      timestamptz not null default now(),
  atualizado_em  timestamptz not null default now()
);
create trigger toca_materias before update on public.materias for each row execute function public.toca_atualizado();
create trigger aud_materias after insert or update or delete on public.materias for each row execute function public.registrar_auditoria();
alter table public.revista_categorias enable row level security;
alter table public.materias enable row level security;
create policy rcat_ler on public.revista_categorias for select using (ativa or public.eh_equipe());
create policy rcat_editar on public.revista_categorias for all to authenticated using (public.pode_publicar()) with check (public.pode_publicar());
create policy mat_ler on public.materias for select
  using (status = 'publicado' or (status = 'agendado' and agendado_para <= now()) or public.eh_equipe());
create policy mat_editar on public.materias for all to authenticated using (public.pode_editar()) with check (public.pode_editar());
-- só admin/editor publica
create or replace function public.regras_materia() returns trigger
language plpgsql security definer set search_path = public as $$
begin
  if new.status in ('publicado','agendado') and not public.pode_publicar() then
    raise exception 'só admin ou editor publica matérias';
  end if;
  if new.status = 'publicado' and new.publicado_em is null then new.publicado_em := now(); end if;
  return new;
end $$;
create trigger regras_materia before insert or update on public.materias for each row execute function public.regras_materia();

-- ---------- Store e Kids (catálogo; pedido fechado com a equipe) ----------
create table public.produtos (
  id             uuid primary key default gen_random_uuid(),
  slug           text not null unique check (slug ~ '^[a-z0-9]+(-[a-z0-9]+)*$'),
  linha          text not null default 'store' check (linha in ('store','kids')),
  catalogo       text not null check (catalogo in ('fisico','digital')),
  nome           text not null check (length(nome) between 2 and 140),
  descricao      text,
  preco          text,           -- texto livre até a tabela da Paula ("sob consulta")
  fotos          text[] not null default '{}',
  status         public.status_publicacao not null default 'rascunho',
  ordem          int not null default 0,
  criado_em      timestamptz not null default now(),
  atualizado_em  timestamptz not null default now()
);
create trigger toca_produtos before update on public.produtos for each row execute function public.toca_atualizado();
create trigger aud_produtos after insert or update or delete on public.produtos for each row execute function public.registrar_auditoria();
alter table public.produtos enable row level security;
create policy prod_ler on public.produtos for select using (status = 'publicado' or public.eh_equipe());
create policy prod_editar on public.produtos for all to authenticated using (public.pode_publicar()) with check (public.pode_publicar());

-- ---------- Fotos enviadas pelo público ----------
-- Bucket "envios": o público só ENVIA (imagem até 5 MB, nome aleatório);
-- ler é público pelo endereço, mas a foto só é mostrada no site depois da aprovação.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('envios', 'envios', true, 5242880, array['image/jpeg','image/png','image/webp'])
on conflict (id) do nothing;
create policy envios_upload on storage.objects for insert to anon, authenticated
  with check (bucket_id = 'envios' and (storage.foldername(name))[1] = 'pendente');
create policy envios_foto_apagar on storage.objects for delete to authenticated using (bucket_id = 'envios' and public.pode_editar());

-- ---------- Resumo do painel com a fila de moderação ----------
create or replace function public.resumo_painel() returns jsonb
language sql stable security definer set search_path = public as $$
  select case when not public.eh_equipe() then null else jsonb_build_object(
    'leads_novos', (select count(*) from leads where status = 'novo'),
    'a_revisar', (select count(*) from parceiros where status in ('pendente','em_revisao')),
    'publicados', (select count(*) from parceiros where public.parceiro_visivel(id)),
    'renovacoes', (select count(*) from assinaturas where status = 'ativa' and fim is not null and fim <= current_date + 30),
    'por_status', (select coalesce(jsonb_object_agg(status, n), '{}') from (select status, count(*) n from parceiros group by status) s),
    'funil', (select coalesce(jsonb_object_agg(status, n), '{}') from (select status, count(*) n from leads group by status) s),
    'avisos', (select count(*) from avisos),
    'envios_pendentes', (select count(*) from envios where status in ('pendente','em_analise')),
    'envios_por_tipo', (select coalesce(jsonb_object_agg(tipo, n), '{}') from (select tipo, count(*) n from envios where status in ('pendente','em_analise') group by tipo) s),
    'materias', (select count(*) from materias where status = 'publicado'),
    'produtos', (select count(*) from produtos where status = 'publicado')
  ) end
$$;

-- ---------- Base: categorias editoriais (propostas; a confirmar com a Paula) ----------
insert into public.revista_categorias (slug, nome, cor, ordem) values
  ('saude', 'Saúde e prevenção', '#15568C', 1),
  ('comportamento', 'Comportamento', '#1E6AAB', 2),
  ('alimentacao', 'Alimentação', '#2E9E6B', 3),
  ('adocao', 'Adoção responsável', '#E84393', 4),
  ('rotina', 'Rotina e bem-estar', '#50AEEB', 5),
  ('historias', 'Histórias de tutores', '#C9307A', 6),
  ('cidade', 'Agenda e cidade', '#0F3F66', 7)
on conflict (slug) do nothing;

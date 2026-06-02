-- ============================================================
-- UNIQUE STORE — Estrutura do Banco de Dados (Supabase / PostgreSQL)
-- ------------------------------------------------------------
-- Execute este arquivo no Supabase em: SQL Editor > New Query > Run
-- Ele cria as tabelas, políticas de segurança (RLS), índices
-- e o bucket de imagens. Não insere nenhum produto fictício.
-- ============================================================

-- Extensão para gerar UUIDs
create extension if not exists "uuid-ossp";

-- ------------------------------------------------------------
-- 1. CATEGORIAS
-- ------------------------------------------------------------
create table if not exists public.categories (
  id          uuid primary key default uuid_generate_v4(),
  name        text not null,
  slug        text not null unique,
  position    int  default 0,
  created_at  timestamptz default now()
);

-- Categorias padrão do segmento (apenas a estrutura, sem produtos)
insert into public.categories (name, slug, position) values
  ('Camisetas',   'camisetas',   1),
  ('Calças',      'calcas',      2),
  ('Bermudas',    'bermudas',    3),
  ('Moletons',    'moletons',    4),
  ('Tênis',       'tenis',       5),
  ('Relógios',    'relogios',    6),
  ('Acessórios',  'acessorios',  7)
on conflict (slug) do nothing;

-- ------------------------------------------------------------
-- 2. PRODUTOS
-- ------------------------------------------------------------
create table if not exists public.products (
  id            uuid primary key default uuid_generate_v4(),
  name          text not null,
  slug          text not null unique,
  description   text default '',
  price         numeric(10,2) not null default 0,
  compare_price numeric(10,2),               -- preço "de" (promoção)
  stock         int not null default 0,
  category_id   uuid references public.categories(id) on delete set null,
  images        text[] default '{}',         -- array de URLs de imagens
  sizes         text[] default '{}',         -- ex: {'P','M','G','GG'}
  size_chart    jsonb default '[]',          -- tabela de medidas
  featured      boolean default false,       -- produto em destaque
  active        boolean default true,
  created_at    timestamptz default now(),
  updated_at    timestamptz default now()
);

create index if not exists idx_products_category on public.products(category_id);
create index if not exists idx_products_featured on public.products(featured);
create index if not exists idx_products_active   on public.products(active);

-- ------------------------------------------------------------
-- 3. AVALIAÇÕES (reviews)
-- ------------------------------------------------------------
create table if not exists public.reviews (
  id          uuid primary key default uuid_generate_v4(),
  product_id  uuid references public.products(id) on delete cascade,
  author      text not null,
  rating      int  not null check (rating between 1 and 5),
  comment     text default '',
  created_at  timestamptz default now()
);

-- ------------------------------------------------------------
-- 4. CLIENTES
-- ------------------------------------------------------------
create table if not exists public.customers (
  id          uuid primary key default uuid_generate_v4(),
  name        text not null,
  email       text,
  phone       text,
  address     jsonb default '{}',
  created_at  timestamptz default now()
);

-- ------------------------------------------------------------
-- 5. PEDIDOS
-- ------------------------------------------------------------
create table if not exists public.orders (
  id            uuid primary key default uuid_generate_v4(),
  customer_name text not null,
  customer_email text,
  customer_phone text,
  address       jsonb default '{}',
  items         jsonb not null default '[]',  -- [{product_id,name,price,qty,size}]
  subtotal      numeric(10,2) not null default 0,
  shipping      numeric(10,2) not null default 0,
  total         numeric(10,2) not null default 0,
  payment_method text default 'pix',
  status        text default 'pendente',      -- pendente, pago, enviado, concluido, cancelado
  created_at    timestamptz default now()
);

create index if not exists idx_orders_status on public.orders(status);

-- ------------------------------------------------------------
-- 6. CONFIGURAÇÕES DO SITE (banners, textos editáveis)
-- ------------------------------------------------------------
create table if not exists public.settings (
  key         text primary key,
  value       jsonb not null default '{}',
  updated_at  timestamptz default now()
);

-- Valores iniciais editáveis pelo painel admin
insert into public.settings (key, value) values
  ('hero', '{
      "title": "UNIQUE STORE",
      "subtitle": "Moda masculina premium. Vista a sua essência.",
      "cta_text": "Ver Coleção",
      "cta_link": "catalog.html",
      "image": ""
   }'),
  ('promo_bar', '{"text": "FRETE GRÁTIS acima de R$ 399  •  10% OFF no PIX", "active": true}'),
  ('contact', '{
      "whatsapp": "5599999999999",
      "instagram": "https://instagram.com/uniquestore",
      "facebook": "https://facebook.com/uniquestore",
      "email": "contato@uniquestore.com.br"
   }')
on conflict (key) do nothing;

-- ============================================================
-- SEGURANÇA (Row Level Security)
-- ------------------------------------------------------------
-- Regra geral:
--   • Visitantes (anon): podem LER produtos/categorias/settings/reviews
--     e podem CRIAR pedidos (checkout) e avaliações.
--   • Administradores (usuários autenticados): controle total.
-- ============================================================

alter table public.categories enable row level security;
alter table public.products   enable row level security;
alter table public.reviews    enable row level security;
alter table public.customers  enable row level security;
alter table public.orders     enable row level security;
alter table public.settings   enable row level security;

-- LEITURA PÚBLICA -------------------------------------------------
create policy "public read categories" on public.categories
  for select using (true);

create policy "public read products" on public.products
  for select using (active = true);

create policy "public read reviews" on public.reviews
  for select using (true);

create policy "public read settings" on public.settings
  for select using (true);

-- VISITANTE PODE CRIAR PEDIDO E AVALIAÇÃO -------------------------
create policy "anon create orders" on public.orders
  for insert with check (true);

create policy "anon create reviews" on public.reviews
  for insert with check (true);

create policy "anon create customers" on public.customers
  for insert with check (true);

-- ADMIN (usuário autenticado) — CONTROLE TOTAL -------------------
create policy "admin all categories" on public.categories
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

create policy "admin all products" on public.products
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

create policy "admin all reviews" on public.reviews
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

create policy "admin all customers" on public.customers
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

create policy "admin all orders" on public.orders
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

create policy "admin all settings" on public.settings
  for all using (auth.role() = 'authenticated') with check (auth.role() = 'authenticated');

-- ============================================================
-- STORAGE (bucket público de imagens de produtos e banners)
-- ============================================================
insert into storage.buckets (id, name, public)
values ('product-images', 'product-images', true)
on conflict (id) do nothing;

-- Qualquer um pode ver as imagens
create policy "public read images" on storage.objects
  for select using (bucket_id = 'product-images');

-- Apenas admin (autenticado) pode enviar/editar/excluir imagens
create policy "admin upload images" on storage.objects
  for insert with check (bucket_id = 'product-images' and auth.role() = 'authenticated');

create policy "admin update images" on storage.objects
  for update using (bucket_id = 'product-images' and auth.role() = 'authenticated');

create policy "admin delete images" on storage.objects
  for delete using (bucket_id = 'product-images' and auth.role() = 'authenticated');

-- ============================================================
-- TRIGGER: atualizar updated_at automaticamente nos produtos
-- ============================================================
create or replace function public.set_updated_at()
returns trigger as $$
begin
  new.updated_at = now();
  return new;
end;
$$ language plpgsql;

drop trigger if exists trg_products_updated on public.products;
create trigger trg_products_updated
  before update on public.products
  for each row execute function public.set_updated_at();

-- ============================================================
-- FIM DO SCHEMA
-- ============================================================

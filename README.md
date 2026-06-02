# UNIQUE STORE — E-commerce de Moda Masculina Premium

Loja virtual completa, profissional e responsiva, construída com **HTML + CSS + JavaScript puro** (sem frameworks) e **Supabase** como banco de dados, autenticação e armazenamento de imagens.

O site já vem com **painel administrativo** para você cadastrar, editar e excluir produtos, alterar preços, estoque, banners e textos — **sem precisar mexer em código**.

> ⚠️ A loja vem **vazia de propósito**. Não há produtos fictícios. Você cadastra os seus próprios produtos, fotos, preços e descrições pelo painel administrativo.

---

## Índice

1. [Estrutura de arquivos](#1-estrutura-de-arquivos)
2. [Instalação (passo a passo)](#2-instalação-passo-a-passo)
3. [Hospedagem](#3-hospedagem)
4. [Como cadastrar e editar produtos (sem código)](#4-como-cadastrar-e-editar-produtos-sem-código)
5. [Integrações (Mercado Pago, Pix, WhatsApp, Instagram, Pixel, Analytics)](#5-integrações)
6. [SEO e performance](#6-seo-e-performance)
7. [Dúvidas comuns](#7-dúvidas-comuns)

---

## 1. Estrutura de arquivos

```
unique-store/
│
├── index.html              → Página inicial (banner, destaques, categorias, depoimentos)
├── catalog.html            → Catálogo com filtros, busca e ordenação
├── product.html            → Página do produto (galeria, zoom, avaliações, medidas)
├── cart.html               → Carrinho de compras
├── checkout.html           → Finalização do pedido (dados, endereço, pagamento)
│
├── css/
│   ├── style.css           → Estilo de toda a loja (design premium)
│   └── admin.css           → Estilo do painel administrativo
│
├── js/
│   ├── supabase-config.js  → ⭐ ÚNICO arquivo que você edita para conectar o banco
│   ├── main.js             → Funções base, carrinho e dados
│   ├── catalog.js          → Filtros / busca / ordenação
│   ├── product.js          → Galeria, zoom, avaliações
│   ├── cart.js             → Lógica do carrinho
│   ├── checkout.js         → Checkout + busca de CEP (ViaCEP)
│   ├── auth.js             → Login do painel
│   └── admin.js            → Funções do painel (CRUD de produtos, pedidos, banners)
│
├── admin/
│   ├── login.html          → Tela de login do administrador
│   └── dashboard.html      → Painel administrativo
│
├── database/
│   └── schema.sql          → Script que cria todo o banco no Supabase (rode 1x)
│
├── assets/
│   └── og-image.jpg        → Imagem de compartilhamento em redes sociais
│
├── sitemap.xml             → Mapa do site (SEO)
├── robots.txt              → Regras para buscadores (SEO)
└── README.md               → Este arquivo
```

---

## 2. Instalação (passo a passo)

Você só precisa de uma conta gratuita no **Supabase**. Leva ~10 minutos.

### Passo 1 — Criar o projeto no Supabase
1. Acesse **https://supabase.com** e crie uma conta (pode usar o login do GitHub).
2. Clique em **New project**, dê um nome (ex.: `unique-store`), defina uma senha de banco e escolha a região mais próxima (ex.: *South America (São Paulo)*).
3. Aguarde alguns minutos até o projeto ficar pronto.

### Passo 2 — Criar as tabelas do banco
1. No menu lateral do Supabase, abra **SQL Editor**.
2. Clique em **New query**.
3. Abra o arquivo **`database/schema.sql`** deste projeto, copie **todo** o conteúdo e cole no editor.
4. Clique em **Run**. Isso cria automaticamente as tabelas (produtos, categorias, clientes, pedidos, avaliações, configurações), as 7 categorias, as regras de segurança e o repositório de imagens.

### Passo 3 — Pegar as chaves de conexão
1. No Supabase, vá em **Project Settings** (engrenagem) → **API**.
2. Copie dois valores:
   - **Project URL** (algo como `https://abcdxyz.supabase.co`)
   - **anon public** (uma chave longa — é a chave **pública**, pode ficar no site)

### Passo 4 — Conectar o site ao banco
1. Abra o arquivo **`js/supabase-config.js`**.
2. Substitua os dois valores:

```js
const SUPABASE_URL = 'https://abcdxyz.supabase.co';      // sua Project URL
const SUPABASE_ANON_KEY = 'eyJhbGciOi...';                // sua chave anon public
```

3. Salve. Pronto — a loja já está conectada ao banco.

### Passo 5 — Criar seu login de administrador
1. No Supabase, vá em **Authentication** → **Users** → **Add user** → **Create new user**.
2. Informe seu **e-mail** e uma **senha**. Marque a opção de e-mail confirmado, se aparecer.
3. Esse será o login do painel. Acesse **`admin/login.html`** e entre.

### Passo 6 — Testar localmente (opcional)
Como é um site estático, abrir o `index.html` direto no navegador já funciona na maioria dos casos. Para evitar bloqueios do navegador, recomenda-se rodar um servidor local simples:

```bash
# dentro da pasta do projeto
python3 -m http.server 8000
```
Depois acesse **http://localhost:8000**.

---

## 3. Hospedagem

O site é **100% estático** (HTML/CSS/JS), então a hospedagem é simples, rápida e geralmente **gratuita**. O banco (Supabase) roda separado, na nuvem.

### Opção recomendada — Vercel ou Netlify (grátis, com domínio e HTTPS)
1. Crie uma conta em **https://vercel.com** ou **https://www.netlify.com**.
2. **Forma mais fácil:** arraste a pasta do projeto na área de deploy (Netlify “Drop” / Vercel “Deploy”).
   - **Ou** envie o projeto para um repositório no GitHub e conecte — a cada alteração o site atualiza sozinho.
3. Não há comando de build: é um site estático. Se pedirem, deixe o *build command* vazio e o *output directory* como a raiz do projeto.
4. Pronto: você recebe um endereço público (ex.: `unique-store.vercel.app`) com HTTPS.

### Domínio próprio (ex.: uniquestore.com.br)
- Registre o domínio (Registro.br, GoDaddy, Hostinger etc.).
- Na Vercel/Netlify, vá em **Domains**, adicione seu domínio e siga as instruções de DNS.
- Depois de configurar o domínio real, atualize os links em:
  - `sitemap.xml` (todas as URLs)
  - `robots.txt` (linha `Sitemap:`)
  - as meta tags `canonical` e `og:url` no `<head>` de cada página `.html`.

### Outras opções
- **GitHub Pages** (grátis) e **Hostinger / Cloudflare Pages** também funcionam, pois o site é estático.

---

## 4. Como cadastrar e editar produtos (sem código)

Tudo é feito pelo **painel administrativo** — você nunca precisa abrir o código.

### Entrar no painel
1. Acesse **`/admin/login.html`** (ex.: `https://seusite.com/admin/login.html`).
2. Faça login com o e-mail e a senha que você criou no Passo 5.

### Adicionar um produto
1. No painel, clique na aba **Produtos** → **Novo Produto**.
2. Preencha:
   - **Nome**, **Preço**, **Preço “de”** (opcional, mostra o desconto riscado)
   - **Categoria** (lista já pronta: Camisetas, Calças, Bermudas, Moletons, Tênis, Relógios, Acessórios)
   - **Estoque** e **Tamanhos** (ex.: `P, M, G, GG`)
   - **Descrição**
   - **Imagens** → clique para enviar; elas são guardadas automaticamente no Supabase Storage
   - **Tabela de medidas** (opcional) — uma linha por tamanho
   - Marque **Destaque** para aparecer na home e **Ativo** para exibir na loja
3. Clique em **Salvar**. O produto já aparece no catálogo na hora.

### Editar / excluir / alterar preço e estoque
- Na aba **Produtos**, cada item tem os botões **Editar** e **Excluir**.
- Para mudar **preço** ou **estoque**, é só editar o produto e salvar.

### Ver pedidos
- Aba **Pedidos**: lista todos os pedidos com cliente, valor e itens. Você altera o **status** (pendente, pago, enviado, concluído, cancelado) direto na lista.

### Alterar banner e textos
- Aba **Banners & Textos**: troque a imagem e o texto do banner principal, a barra de promoção do topo e os dados de contato (WhatsApp, e-mail, Instagram, Facebook). Clique em **Salvar**.

---

## 5. Integrações

O site já vem **preparado** para as integrações abaixo.

### WhatsApp ✅ (já funciona)
- No painel, aba **Banners & Textos**, preencha o número do **WhatsApp** (formato `5511999999999`).
- O botão flutuante e o checkout “Finalizar pelo WhatsApp” passam a usar esse número automaticamente.

### Instagram e Facebook ✅ (já funciona)
- Preencha os links na aba **Banners & Textos**. Eles aparecem no rodapé.

### Pix e Mercado Pago 🔧 (preparado)
O checkout já tem as opções de **Pix** (com 10% de desconto) e **Mercado Pago**, e o pedido é gravado no banco. Para receber pagamentos de verdade, conecte sua conta:

**Mercado Pago (mais simples — Checkout Pro):**
1. Crie conta em **https://www.mercadopago.com.br/developers** e gere seu **Access Token**.
2. A forma recomendada e segura é criar uma **Edge Function** no Supabase que gera a preferência de pagamento e devolve o link de checkout (assim seu token fica protegido no servidor, nunca no navegador).
3. No `js/checkout.js`, na função de finalização do pagamento, redirecione o cliente para o link retornado pela função. Os pontos exatos estão comentados no arquivo.

**Pix:**
- Para Pix automático, use o próprio Mercado Pago (gera QR Code Pix) ou o PSP do seu banco.
- Para Pix manual, você pode exibir sua chave Pix na tela de confirmação e validar o pagamento pelo painel.

### Facebook Pixel 🔧
1. Pegue seu ID do Pixel em **https://business.facebook.com**.
2. Cole o script do Pixel **antes do `</head>`** em cada página `.html` (index, catalog, product, cart, checkout). Modelo:

```html
<!-- Meta Pixel -->
<script>
  !function(f,b,e,v,n,t,s){/* código do pixel fornecido pelo Facebook */}
  (window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
  fbq('init', 'SEU_PIXEL_ID');
  fbq('track', 'PageView');
</script>
```

### Google Analytics 🔧
1. Crie uma propriedade no **https://analytics.google.com** e pegue o ID `G-XXXXXXX`.
2. Cole no `<head>` de cada página `.html`:

```html
<!-- Google Analytics -->
<script async src="https://www.googletagmanager.com/gtag/js?id=G-XXXXXXX"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-XXXXXXX');
</script>
```

> Dica: para não repetir em cada página, você pode colar esses scripts uma vez e manter o mesmo `<head>` padronizado em todos os arquivos.

---

## 6. SEO e performance

Já incluído no projeto:
- **Meta tags** (title, description, keywords, canonical) em todas as páginas.
- **Open Graph + Twitter Card** com imagem de compartilhamento (`assets/og-image.jpg`).
- **Dados estruturados** (Schema.org `Store`) na home.
- **`sitemap.xml`** e **`robots.txt`** prontos (lembre de trocar o domínio).
- **URLs amigáveis** por categoria (`catalog.html?cat=tenis`).
- **Performance:** carregamento de fontes otimizado, CSS/JS enxutos, animações leves, imagens servidas pelo CDN do Supabase. Para imagens, prefira enviar fotos já comprimidas (largura ~1200px, formato `.jpg` ou `.webp`).
- **Responsivo** para celular, tablet e desktop.

---

## 7. Dúvidas comuns

**A loja aparece vazia. É normal?**
Sim. Ela começa sem produtos. Cadastre pelo painel (seção 4) e eles aparecem na hora.

**Aparece um aviso “Conecte o Supabase”.**
Você ainda não preencheu o `js/supabase-config.js` (Passo 4) ou o `schema.sql` não foi executado (Passo 2).

**As imagens não salvam no painel.**
Confirme que o `schema.sql` foi rodado por completo — ele cria o repositório de imagens (`product-images`) e as permissões.

**Esqueci a senha do admin.**
No Supabase, vá em **Authentication → Users**, selecione seu usuário e redefina a senha.

**Posso mudar as cores e o nome?**
Sim. As cores ficam no topo do `css/style.css` (variáveis `--gold`, `--black` etc.). O nome aparece no cabeçalho/rodapé das páginas `.html`.

---

Feito com cuidado para a **UNIQUE STORE**. Bom faturamento! ✦

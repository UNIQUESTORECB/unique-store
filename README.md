# Dicanimal · O Universo Pet — Plataforma

Esqueleto navegável do ecossistema digital da **Dicanimal**, marca pet com mais de 10 anos (Araraquara/SP), por **Unique Marketing**. Site estático (HTML + CSS + JS, sem frameworks) pronto para evoluir para Next.js + Supabase conforme as ondas de construção.

> Este repositório substituiu o projeto anterior (loja de moda masculina), que permanece no histórico do Git.

## Onda 1 — o que já existe

Esqueleto navegável fiel ao design system (azul e rosa, Fraunces/Jost/Caveat, símbolo "D que vira cachorro"), com todas as áreas futuras em estado **"em breve"** bem acabado.

| Página | Arquivo | Estado |
| --- | --- | --- |
| Home | `index.html` | esqueleto |
| Guia Animal | `guia.html` | esqueleto (exemplos ilustrativos) |
| Perfil do parceiro | `parceiro.html` | esqueleto (exemplo) |
| Mapa de Especialistas | `mapa.html` | esqueleto (prévia do mapa) |
| Anuncie (planos + form) | `anuncie.html` | esqueleto (preços a confirmar) |
| Minha História | `minha-historia.html` | esqueleto (textos a preencher) |
| Entrar | `entrar.html` | shell |
| Em breve | `em-breve.html?area=Nome` | template |
| Painel | `admin/index.html` | shell (estados vazios) |

## Estrutura

```
/
├── index.html, guia.html, ...   → páginas públicas
├── admin/index.html             → shell do painel
├── assets/
│   ├── css/dicanimal.css         → design system (tokens + componentes)
│   ├── js/main.js                → nav, reveal, links de WhatsApp, busca
│   ├── fonts/                    → Fraunces, Jost, Caveat (.woff2 oficiais)
│   ├── img/                      → fotos da marca
│   └── brand/sprite.svg          → símbolo "D" + patinha (<use>)
├── robots.txt, sitemap.xml, 404.html, netlify.toml
```

## Pendências (dependem da equipe / Paula)

- Número de **WhatsApp oficial** — hoje é um placeholder em `assets/js/main.js` (`DICANIMAL.whatsapp`).
- **Praça-piloto**, lista de **categorias/especialidades** e **tabela de planos** (preços e benefícios).
- Textos de **Minha História** e institucionais da Home.
- Domínio final (ajustar URLs em `sitemap.xml` e `robots.txt`).

## Rodar localmente

Site estático. Sirva a pasta (o `<use>` do SVG externo pede HTTP, não `file://`):

```
python3 -m http.server 8080
```

E abra `http://localhost:8080`.

## Próximos passos

Montar a mecânica real (busca, cadastro de parceiros, estados de publicação, painel, Supabase) conforme o **Blueprint da Onda 1**.

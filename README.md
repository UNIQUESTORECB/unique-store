# Dicanimal · O Universo Pet — Plataforma

Esqueleto navegável do ecossistema digital da **Dicanimal**, marca pet com mais de 10 anos (Araraquara/SP), por **Unique Marketing**. Site estático (HTML + CSS + JS, sem frameworks) pronto para evoluir para Next.js + Supabase conforme as ondas de construção.

> Este repositório substituiu o projeto anterior (loja de moda masculina), que permanece no histórico do Git.

## Onda 1 — o que já existe

Site navegável com o **Design System v2**, construído a partir do guia de identidade Base 01: paleta azul e rosa com o azul claro em destaque, nome na direção A ("DICANIMAL" em caixa-alta espaçada), símbolo "D que vira cachorro" com a orelha que balança, selos oficiais, divisões em curva, faixas em movimento, trilhas de patinha, marca d'água, títulos que surgem palavra a palavra e escrita em movimento. Tudo que ainda não existe aparece como **"em breve"** acabado, e todo dado ilustrativo é rotulado como **exemplo**.

| Página | Arquivo | Estado |
| --- | --- | --- |
| Home | `index.html` | pronta (textos institucionais a validar) |
| Guia Animal | `guia.html` | busca e abas funcionando sobre perfis de exemplo |
| Perfil do parceiro | `parceiro.html` | modelo completo (exemplo) |
| Mapa de especialistas | `mapa.html` | mapa ilustrativo + lista ligada aos pinos |
| Anuncie | `anuncie.html` | planos (preços a confirmar) + formulário → WhatsApp |
| Minha História | `minha-historia.html` | linha do tempo (textos e datas a preencher com a Paula) |
| Entrar | `entrar.html` | lista de espera do login |
| Revista, Adote, Store, Kids | `revista.html`, `adote.html`, `store.html`, `kids.html` | "em breve" com aviso de abertura |
| Em breve genérico | `em-breve.html?area=Nome` | modelo |
| Painel | `admin/index.html` | shell com estados vazios |

## Como editar

As páginas são **geradas** por Python a partir de `tools/site-build/` (componentes em `comp.py`, Home em `p_home.py`, demais páginas em `p_pages.py`). Edite lá e rode, na raiz:

```
python3 tools/site-build/build.py
```

Estilos em `assets/css/dicanimal.css` e interações em `assets/js/main.js` são editados direto.


## Banco de dados e painel (Supabase)

- Estrutura do banco em `supabase/migrations/` (modelo do Blueprint da Onda 1, com regras de segurança RLS: o público só lê perfis publicados; só admin/editor publicam; formulários públicos só gravam leads e lista de espera).
- Conexão em `assets/js/config.js` (URL do projeto + chave pública). Vazio = site mostra os exemplos e o painel fica em modo prévia.
- Site público: `assets/js/dados.js` (Guia, Mapa com OpenStreetMap, perfil `parceiro.html?p=slug`, formulários).
- Painel: `admin/` + `assets/js/admin.js` (login, parceiros com fluxo rascunho → revisão → publicado/agendado, fotos com autorização de uso, leads, categorias, planos, equipe, lista de espera, auditoria).
- Primeiro acesso: crie a conta no painel e peça para tornar o seu usuário admin (uma linha em `public.equipe`). Depois disso, novos acessos são liberados pelo próprio painel em Equipe.

## Pendências (dependem da equipe / Paula)

- Número de **WhatsApp oficial** — hoje é um placeholder em `assets/js/main.js` (`DICANIMAL.whatsapp`).
- **Praça-piloto**, lista de **categorias/especialidades** e **tabela de planos** (preços e benefícios).
- Textos de **Minha História** e institucionais da Home.
- Domínio final (ajustar URLs em `sitemap.xml` e `robots.txt`).

## Publicação

O site é publicado no Netlify (projeto plataforma-dicanimal). Com o repositório ligado, cada push na branch main publica sozinho.

## Rodar localmente

Site estático. Sirva a pasta:

```
python3 -m http.server 8080
```

E abra `http://localhost:8080`.

## Próximos passos

Montar a mecânica real (busca, cadastro de parceiros, estados de publicação, painel, Supabase) conforme o **Blueprint da Onda 1**.

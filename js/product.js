/* ============================================================
   UNIQUE STORE — Página do Produto
   ============================================================ */
(function () {
  const U = window.UStore;
  const slug = U.qs('p');
  const root = document.querySelector('[data-product]');
  let product = null;
  let selectedSize = null;
  let qty = 1;
  let pickedStars = 5;

  function stars(n) { return '★★★★★'.slice(0, Math.round(n)) + '☆☆☆☆☆'.slice(0, 5 - Math.round(n)); }

  async function init() {
    if (!U.ready) { root.innerHTML = notice('Conecte o Supabase para visualizar o produto.'); return; }
    if (!slug) { root.innerHTML = notice('Produto não especificado.'); return; }

    product = await U.getProductBySlug(slug);
    if (!product) { root.innerHTML = notice('Produto não encontrado.'); return; }

    document.title = `${product.name} — UNIQUE STORE`;
    document.querySelector('[data-crumb]').textContent = product.name;

    const imgs = product.images && product.images.length ? product.images : [''];
    const promo = product.compare_price && product.compare_price > product.price;
    const inStock = product.stock > 0;
    const sizes = product.sizes || [];
    const chart = product.size_chart || [];

    root.innerHTML = `
      <div class="gallery">
        <div class="main-img" data-mainimg>
          ${imgs[0] ? `<img src="${imgs[0]}" alt="${product.name}" data-zoom>` : '<div class="skeleton" style="position:absolute;inset:0"></div>'}
        </div>
        ${imgs.length > 1 ? `<div class="thumbs">${imgs.map((s, i) =>
          `<img src="${s}" class="${i === 0 ? 'active' : ''}" data-thumb="${i}" alt="">`).join('')}</div>` : ''}
      </div>
      <div class="info">
        <div class="p-cat">${product.categories ? product.categories.name : ''}</div>
        <h1 class="p-title">${product.name}</h1>
        <div class="p-rating"><span class="stars" data-avg>★★★★★</span> <span data-avgtext>Novo</span></div>
        <div class="p-price">
          ${promo ? `<span class="old">${U.money(product.compare_price)}</span>` : ''}
          ${U.money(product.price)}
        </div>
        <div class="p-installment">ou 12x de ${U.money(product.price / 12)} • <strong>10% OFF no Pix</strong> = ${U.money(product.price * 0.9)}</div>
        <p class="p-desc">${product.description ? product.description.replace(/\n/g, '<br>') : 'Sem descrição.'}</p>

        ${sizes.length ? `<div class="sizes">
          <div class="lbl"><span>Tamanho</span>${chart.length ? '<a href="#" data-opensize>Tabela de medidas</a>' : ''}</div>
          <div class="size-opts" data-sizes>${sizes.map((s) => `<button data-size="${s}">${s}</button>`).join('')}</div>
        </div>` : ''}

        <div class="stock-info">
          <span class="stock-dot ${inStock ? '' : 'out'}"></span>
          ${inStock ? `${product.stock} em estoque` : 'Esgotado'}
        </div>

        <div class="buy-row">
          <div class="qty">
            <button data-qminus>−</button><span data-qval>1</span><button data-qplus>+</button>
          </div>
          <button class="btn btn-block" data-buy ${inStock ? '' : 'disabled style="opacity:.4;pointer-events:none"'}>
            ${inStock ? 'Adicionar ao Carrinho' : 'Indisponível'}
          </button>
        </div>
        <a class="btn btn-ghost btn-block" data-buynow ${inStock ? '' : 'style="display:none"'}>Comprar Agora</a>

        <div class="accordion" style="margin-top:2.4rem">
          <div class="acc-item open"><button class="acc-head">Descrição <span class="ic">+</span></button>
            <div class="acc-body"><div class="acc-body-inner">${product.description ? product.description.replace(/\n/g, '<br>') : '—'}</div></div></div>
          ${chart.length ? `<div class="acc-item" id="sizechart"><button class="acc-head">Tabela de Medidas <span class="ic">+</span></button>
            <div class="acc-body"><div class="acc-body-inner">${renderChart(chart)}</div></div></div>` : ''}
          <div class="acc-item"><button class="acc-head">Entrega e Trocas <span class="ic">+</span></button>
            <div class="acc-body"><div class="acc-body-inner">Frete grátis acima de R$ 399. Trocas em até 30 dias. Envio para todo o Brasil.</div></div></div>
        </div>
      </div>`;

    bind();
    loadReviews();
  }

  function renderChart(chart) {
    if (!Array.isArray(chart) || !chart.length) return '—';
    const cols = Object.keys(chart[0]);
    return `<table class="size-table"><thead><tr>${cols.map((c) => `<th>${c}</th>`).join('')}</tr></thead>
      <tbody>${chart.map((r) => `<tr>${cols.map((c) => `<td>${r[c] ?? ''}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  }

  function bind() {
    // Galeria
    const mainImg = root.querySelector('[data-mainimg] img');
    root.querySelectorAll('[data-thumb]').forEach((t) => {
      t.addEventListener('click', () => {
        root.querySelectorAll('[data-thumb]').forEach((x) => x.classList.remove('active'));
        t.classList.add('active');
        if (mainImg) mainImg.src = t.src;
      });
    });

    // Zoom hover (efeito lupa)
    const box = root.querySelector('[data-mainimg]');
    if (box && mainImg) {
      box.addEventListener('mousemove', (e) => {
        const r = box.getBoundingClientRect();
        const x = ((e.clientX - r.left) / r.width) * 100;
        const y = ((e.clientY - r.top) / r.height) * 100;
        mainImg.style.transformOrigin = `${x}% ${y}%`;
        mainImg.style.transform = 'scale(1.8)';
      });
      box.addEventListener('mouseleave', () => { mainImg.style.transform = 'scale(1)'; });
      // Lightbox ao clicar
      box.addEventListener('click', () => {
        const lb = document.querySelector('[data-lightbox]');
        lb.querySelector('img').src = mainImg.src;
        lb.classList.add('open');
      });
    }
    document.querySelector('[data-lightbox]').addEventListener('click', (e) => e.currentTarget.classList.remove('open'));

    // Tamanhos
    root.querySelectorAll('[data-size]').forEach((b) => {
      b.addEventListener('click', () => {
        root.querySelectorAll('[data-size]').forEach((x) => x.classList.remove('active'));
        b.classList.add('active');
        selectedSize = b.dataset.size;
      });
    });

    // Quantidade
    const qv = root.querySelector('[data-qval]');
    root.querySelector('[data-qminus]')?.addEventListener('click', () => { qty = Math.max(1, qty - 1); qv.textContent = qty; });
    root.querySelector('[data-qplus]')?.addEventListener('click', () => { qty = Math.min(product.stock, qty + 1); qv.textContent = qty; });

    // Acordeão
    root.querySelectorAll('.acc-head').forEach((h) => {
      h.addEventListener('click', () => h.parentElement.classList.toggle('open'));
    });
    root.querySelector('[data-opensize]')?.addEventListener('click', (e) => {
      e.preventDefault();
      const sc = document.getElementById('sizechart');
      if (sc) { sc.classList.add('open'); sc.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    });

    // Adicionar ao carrinho
    function add() {
      if ((product.sizes || []).length && !selectedSize) { U.toast('Selecione um tamanho'); return false; }
      U.cart.add(product, qty, selectedSize);
      return true;
    }
    root.querySelector('[data-buy]')?.addEventListener('click', () => { if (add()) U.toast('Adicionado ao carrinho ✓'); });
   root.querySelector('[data-buynow]')?.addEventListener('click', () => {

  const numero = '5515981394961';

  const mensagem =
    `Olá! Tenho interesse no produto:\n\n` +
    `${product.name}\n` +
    `Preço: R$ ${product.price}\n\n` +
    `Pode me enviar mais informações?`;

  window.open(
    `https://wa.me/${numero}?text=${encodeURIComponent(mensagem)}`,
    '_blank'
  );

});;
  }

  async function loadReviews() {
    const reviews = await U.getReviews(product.id);
    const sec = document.querySelector('[data-reviews-section]');
    sec.style.display = 'block';
    const box = document.querySelector('[data-reviews]');

    if (reviews.length) {
      const avg = reviews.reduce((s, r) => s + r.rating, 0) / reviews.length;
      root.querySelector('[data-avg]').textContent = stars(avg);
      root.querySelector('[data-avgtext]').textContent = `${avg.toFixed(1)} · ${reviews.length} avaliações`;
      box.innerHTML = reviews.map((r) => `
        <div class="review">
          <div class="head"><span class="author">${r.author}</span><span class="stars">${stars(r.rating)}</span></div>
          <p class="muted">${r.comment || ''}</p>
        </div>`).join('');
    } else {
      box.innerHTML = '<p class="muted" style="padding:1rem 0">Seja o primeiro a avaliar este produto.</p>';
    }

    // Seletor de estrelas
    const pick = document.querySelector('[data-starpick]');
    function paint() { pick.querySelectorAll('span').forEach((s) => s.classList.toggle('on', +s.dataset.v <= pickedStars)); }
    pick.querySelectorAll('span').forEach((s) => {
      s.addEventListener('click', () => { pickedStars = +s.dataset.v; paint(); });
    });
    paint();

    document.querySelector('[data-review-form]').addEventListener('submit', async (e) => {
      e.preventDefault();
      const f = e.target;
      const res = await U.addReview({
        product_id: product.id,
        author: f.author.value.trim(),
        rating: pickedStars,
        comment: f.comment.value.trim(),
      });
      if (res && res.error) U.toast('Erro ao enviar. Tente novamente.');
      else { U.toast('Avaliação enviada ✓'); f.reset(); loadReviews(); }
    });
  }

  function notice(t) {
    return `<div class="empty-state" style="grid-column:1/-1">
      <h3>${t}</h3><a class="btn btn-ghost" href="catalog.html">Voltar ao catálogo</a></div>`;
  }

  init();
})();

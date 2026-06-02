/* ============================================================
   UNIQUE STORE — Lógica do Catálogo
   ============================================================ */
(function () {
  const U = window.UStore;
  const grid = document.querySelector('[data-grid]');
  const filtersBox = document.querySelector('[data-filters]');
  const countEl = document.querySelector('[data-count]');
  const titleEl = document.querySelector('[data-title]');
  const searchInput = document.getElementById('search');
  const sortSelect = document.getElementById('sort');

  const state = {
    category: U.qs('cat') || '',
    search: U.qs('q') || '',
    sort: 'new',
  };
  if (state.search) searchInput.value = state.search;

  function card(p) {
    const img = (p.images && p.images[0]) || '';
    const alt = (p.images && p.images[1]) || img;
    const promo = p.compare_price && p.compare_price > p.price;
    return `<a class="product-card" href="product.html?p=${p.slug}">
      <div class="thumb">
        ${promo ? '<span class="badge">Oferta</span>' : ''}
        ${img ? `<img class="main" src="${img}" alt="${p.name}" loading="lazy">`
              : '<div class="skeleton" style="position:absolute;inset:0"></div>'}
        ${alt && alt !== img ? `<img class="alt" src="${alt}" alt="${p.name}" loading="lazy">` : ''}
        <div class="quick"><span class="btn btn-light btn-block">Ver produto</span></div>
      </div>
      <div class="cat-tag">${p.categories ? p.categories.name : ''}</div>
      <div class="name">${p.name}</div>
      <div class="price">
        ${promo ? `<span class="old">${U.money(p.compare_price)}</span>` : ''}
        <span class="now">${U.money(p.price)}</span>
      </div>
    </a>`;
  }

  async function loadFilters() {
    const cats = await U.getCategories();
    cats.forEach((c) => {
      const b = document.createElement('button');
      b.className = 'chip' + (state.category === c.slug ? ' active' : '');
      b.dataset.cat = c.slug;
      b.textContent = c.name;
      filtersBox.appendChild(b);
    });
    filtersBox.querySelector('.chip[data-cat=""]').classList.toggle('active', !state.category);

    filtersBox.addEventListener('click', (e) => {
      const btn = e.target.closest('.chip');
      if (!btn) return;
      state.category = btn.dataset.cat;
      filtersBox.querySelectorAll('.chip').forEach((c) => c.classList.remove('active'));
      btn.classList.add('active');
      const url = new URL(location);
      state.category ? url.searchParams.set('cat', state.category) : url.searchParams.delete('cat');
      history.replaceState({}, '', url);
      render();
    });
  }

  async function render() {
    grid.innerHTML = '<div class="sk-card skeleton"></div>'.repeat(6);

    if (titleEl) {
      if (state.search) titleEl.textContent = `Resultados: "${state.search}"`;
      else if (state.category) {
        const cats = await U.getCategories();
        const c = cats.find((x) => x.slug === state.category);
        titleEl.textContent = c ? c.name : 'Catálogo';
      } else titleEl.textContent = 'Catálogo';
    }

    if (!U.ready) {
      grid.innerHTML = empty('Conecte o Supabase (js/supabase-config.js) para exibir produtos.');
      countEl.textContent = '';
      return;
    }

    const products = await U.getProducts({
      category: state.category,
      search: state.search,
      sort: state.sort,
    });

    countEl.textContent = `${products.length} produto${products.length !== 1 ? 's' : ''}`;

    if (!products.length) {
      grid.innerHTML = empty('Nenhum produto encontrado. Cadastre produtos no painel administrativo.');
      return;
    }
    grid.innerHTML = products.map(card).join('');
  }

  function empty(t) {
    return `<div class="empty-state" style="grid-column:1/-1">
      <svg viewBox="0 0 24 24" fill="none" stroke-width="1.3"><path d="M3 7h18l-2 13H5z"/><path d="M8 7V5a4 4 0 0 1 8 0v2"/></svg>
      <h3>Catálogo vazio</h3><p>${t}</p>
      <a class="btn btn-ghost" href="admin/login.html">Ir para o painel admin</a>
    </div>`;
  }

  // Busca com debounce
  let t;
  searchInput.addEventListener('input', (e) => {
    clearTimeout(t);
    t = setTimeout(() => {
      state.search = e.target.value.trim();
      render();
    }, 350);
  });
  sortSelect.addEventListener('change', (e) => {
    state.sort = e.target.value;
    render();
  });

  loadFilters();
  render();
})();

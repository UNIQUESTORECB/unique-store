/* ============================================================
   UNIQUE STORE — Camada de Dados + Carrinho (compartilhada)
   ------------------------------------------------------------
   Funções reutilizadas por todas as páginas da loja.
   ============================================================ */

(function () {
  const U = (window.UStore = window.UStore || {});
  const sb = () => U.supabase;

  /* ---------- Utilitários ---------- */
  U.money = (n) =>
    Number(n || 0).toLocaleString('pt-BR', { style: 'currency', currency: 'BRL' });

  U.slugify = (s) =>
    (s || '')
      .toString()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '')
      .toLowerCase()
      .trim()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-+|-+$/g, '');

  U.qs = (k) => new URLSearchParams(location.search).get(k);

  /* ---------- Dados: Categorias ---------- */
  U.getCategories = async function () {
    if (!U.ready) return [];
    const { data, error } = await sb()
      .from('categories')
      .select('*')
      .order('position');
    if (error) { console.warn(error); return []; }
    return data || [];
  };

  /* ---------- Dados: Produtos ---------- */
  U.getProducts = async function (opts = {}) {
    if (!U.ready) return [];
    let q = sb().from('products').select('*, categories(name,slug)').eq('active', true);

    if (opts.featured) q = q.eq('featured', true);
    if (opts.category) {
      const cats = await U.getCategories();
      const c = cats.find((x) => x.slug === opts.category);
      if (c) q = q.eq('category_id', c.id);
    }
    if (opts.search) q = q.ilike('name', `%${opts.search}%`);

    if (opts.sort === 'price-asc') q = q.order('price', { ascending: true });
    else if (opts.sort === 'price-desc') q = q.order('price', { ascending: false });
    else q = q.order('created_at', { ascending: false });

    if (opts.limit) q = q.limit(opts.limit);

    const { data, error } = await q;
    if (error) { console.warn(error); return []; }
    return data || [];
  };

  U.getProductBySlug = async function (slug) {
    if (!U.ready) return null;
    const { data, error } = await sb()
      .from('products')
      .select('*, categories(name,slug)')
      .eq('slug', slug)
      .single();
    if (error) { console.warn(error); return null; }
    return data;
  };

  U.getReviews = async function (productId) {
    if (!U.ready) return [];
    const { data } = await sb()
      .from('reviews')
      .select('*')
      .eq('product_id', productId)
      .order('created_at', { ascending: false });
    return data || [];
  };

  U.addReview = async function (review) {
    if (!U.ready) return { error: 'offline' };
    return await sb().from('reviews').insert(review);
  };

  /* ---------- Dados: Configurações do site ---------- */
  U.getSetting = async function (key) {
    if (!U.ready) return null;
    const { data } = await sb().from('settings').select('value').eq('key', key).single();
    return data ? data.value : null;
  };

  /* ---------- Pedidos ---------- */
  U.createOrder = async function (order) {
    if (!U.ready) return { error: 'offline' };
    return await sb().from('orders').insert(order).select().single();
  };

  /* ============================================================
     CARRINHO (armazenado localmente no navegador)
     ============================================================ */
  const CART_KEY = 'unique_cart';

  U.cart = {
    get() {
      try { return JSON.parse(localStorage.getItem(CART_KEY)) || []; }
      catch { return []; }
    },
    save(items) {
      localStorage.setItem(CART_KEY, JSON.stringify(items));
      U.cart.updateBadge();
      document.dispatchEvent(new CustomEvent('cart:change'));
    },
    add(product, qty = 1, size = null) {
      const items = U.cart.get();
      const key = product.id + (size || '');
      const found = items.find((i) => i.key === key);
      if (found) found.qty += qty;
      else
        items.push({
          key,
          id: product.id,
          name: product.name,
          price: product.price,
          image: (product.images && product.images[0]) || '',
          slug: product.slug,
          size,
          qty,
        });
      U.cart.save(items);
    },
    remove(key) {
      U.cart.save(U.cart.get().filter((i) => i.key !== key));
    },
    setQty(key, qty) {
      const items = U.cart.get();
      const it = items.find((i) => i.key === key);
      if (it) it.qty = Math.max(1, qty);
      U.cart.save(items);
    },
    clear() { U.cart.save([]); },
    count() { return U.cart.get().reduce((s, i) => s + i.qty, 0); },
    subtotal() { return U.cart.get().reduce((s, i) => s + i.price * i.qty, 0); },
    updateBadge() {
      document.querySelectorAll('[data-cart-count]').forEach((el) => {
        const c = U.cart.count();
        el.textContent = c;
        el.style.display = c > 0 ? 'flex' : 'none';
      });
    },
  };

  /* ---------- Toast (notificação suave) ---------- */
  U.toast = function (msg) {
    let t = document.querySelector('.toast');
    if (!t) {
      t = document.createElement('div');
      t.className = 'toast';
      document.body.appendChild(t);
    }
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(U._toastTimer);
    U._toastTimer = setTimeout(() => t.classList.remove('show'), 2600);
  };

  /* ---------- Inicialização comum (header/footer) ---------- */
  document.addEventListener('DOMContentLoaded', async () => {
    U.cart.updateBadge();

    // Barra de promoção e contatos editáveis
    const promo = await U.getSetting('promo_bar');
    const bar = document.querySelector('[data-promo-bar]');
    if (bar && promo && promo.active) bar.textContent = promo.text;
    else if (bar && promo && !promo.active) bar.style.display = 'none';

    const contact = await U.getSetting('contact');
    if (contact) {
      document.querySelectorAll('[data-link-whatsapp]').forEach(
        (a) => (a.href = `https://wa.me/${contact.whatsapp}`)
      );
      document.querySelectorAll('[data-link-instagram]').forEach((a) => (a.href = contact.instagram));
      document.querySelectorAll('[data-link-facebook]').forEach((a) => (a.href = contact.facebook));
    }

    // Menu mobile
    const burger = document.querySelector('.nav-toggle');
    const nav = document.querySelector('.nav-links');
    if (burger && nav) burger.addEventListener('click', () => nav.classList.toggle('open'));

    // Reveal on scroll
    const io = new IntersectionObserver(
      (entries) => entries.forEach((e) => e.isIntersecting && e.target.classList.add('in')),
      { threshold: 0.12 }
    );
    document.querySelectorAll('.reveal').forEach((el) => io.observe(el));
  });
})();

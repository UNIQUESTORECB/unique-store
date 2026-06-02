/* ============================================================
   UNIQUE STORE — Painel Administrativo (lógica)
   ============================================================ */
(function () {
  const U = window.UStore;
  const sb = U.supabase;
  const money = U.money;
  let uploadedImages = []; // URLs das imagens do produto em edição

  /* ---------- Inicialização + guarda de sessão ---------- */
  document.addEventListener('DOMContentLoaded', async () => {
    if (!U.ready) {
      document.getElementById('config-warn').style.display = 'block';
      return;
    }
    const user = await U.requireAuth();
    if (!user) return;
    document.querySelector('[data-user]').textContent = user.email;

    setupTabs();
    setupLogout();
    setupProductModal();
    setupSettings();

    loadDashboard();
    loadProducts();
    loadOrders();
    loadSettingsValues();
    fillCategorySelect();
  });

  /* ---------- Navegação por abas ---------- */
  function setupTabs() {
    const titles = { dashboard: 'Dashboard', products: 'Produtos', orders: 'Pedidos', settings: 'Banners & Textos' };
    function go(tab) {
      document.querySelectorAll('.side-nav a').forEach((a) => a.classList.toggle('active', a.dataset.tab === tab));
      document.querySelectorAll('.panel').forEach((p) => p.classList.toggle('active', p.dataset.panel === tab));
      document.querySelector('[data-page-title]').textContent = titles[tab];
    }
    document.querySelectorAll('[data-tab]').forEach((a) =>
      a.addEventListener('click', (e) => { e.preventDefault(); go(a.dataset.tab); }));
    document.querySelectorAll('[data-goto]').forEach((b) =>
      b.addEventListener('click', () => go(b.dataset.goto)));
  }

  function setupLogout() {
    document.querySelector('[data-logout]').addEventListener('click', (e) => { e.preventDefault(); U.logout(); });
  }

  /* ============================================================
     DASHBOARD — métricas
     ============================================================ */
  async function loadDashboard() {
    const [{ data: products }, { data: orders }] = await Promise.all([
      sb.from('products').select('*, categories(name)'),
      sb.from('orders').select('*').order('created_at', { ascending: false }),
    ]);

    const revenue = (orders || []).filter((o) => o.status !== 'cancelado').reduce((s, o) => s + Number(o.total), 0);
    const pending = (orders || []).filter((o) => o.status === 'pendente').length;

    document.querySelector('[data-m-products]').textContent = (products || []).length;
    document.querySelector('[data-m-orders]').textContent = (orders || []).length;
    document.querySelector('[data-m-revenue]').textContent = money(revenue);
    document.querySelector('[data-m-pending]').textContent = pending;

    // Pedidos recentes
    const recent = (orders || []).slice(0, 5);
    document.querySelector('[data-recent-orders]').innerHTML = recent.length
      ? recent.map((o) => `<tr>
          <td>#${o.id.slice(0, 8).toUpperCase()}</td>
          <td>${o.customer_name}</td>
          <td>${money(o.total)}</td>
          <td><span class="pill ${o.status}">${o.status}</span></td>
          <td>${fmtDate(o.created_at)}</td></tr>`).join('')
      : '<tr><td colspan="5" class="empty">Nenhum pedido ainda.</td></tr>';

    // Estoque baixo (< 5)
    const low = (products || []).filter((p) => p.stock < 5).slice(0, 8);
    document.querySelector('[data-low-stock]').innerHTML = low.length
      ? low.map((p) => `<tr><td>${p.name}</td><td>${p.categories ? p.categories.name : '—'}</td>
          <td><span class="pill ${p.stock === 0 ? 'off' : 'pendente'}">${p.stock} un.</span></td></tr>`).join('')
      : '<tr><td colspan="3" class="empty">Todos os produtos com estoque saudável.</td></tr>';
  }

  /* ============================================================
     PRODUTOS — listagem + CRUD
     ============================================================ */
  async function loadProducts() {
    const { data: products } = await sb.from('products').select('*, categories(name)').order('created_at', { ascending: false });
    const tbody = document.querySelector('[data-products-table]');

    if (!products || !products.length) {
      tbody.innerHTML = '<tr><td colspan="7" class="empty">Nenhum produto cadastrado. Clique em “+ Novo Produto”.</td></tr>';
      return;
    }
    tbody.innerHTML = products.map((p) => `
      <tr>
        <td>${(p.images && p.images[0]) ? `<img class="t-img" src="${p.images[0]}">` : '<div class="t-img"></div>'}</td>
        <td>${p.name}${p.featured ? ' ★' : ''}</td>
        <td>${p.categories ? p.categories.name : '—'}</td>
        <td>${money(p.price)}</td>
        <td>${p.stock}</td>
        <td><span class="pill ${p.active ? 'on' : 'off'}">${p.active ? 'Ativo' : 'Oculto'}</span></td>
        <td><div class="t-actions">
          <button class="btn-ghost btn btn-sm" data-edit="${p.id}">Editar</button>
          <button class="btn-danger btn btn-sm" data-del="${p.id}">Excluir</button>
        </div></td>
      </tr>`).join('');

    // Bind editar/excluir
    tbody.querySelectorAll('[data-edit]').forEach((b) =>
      b.addEventListener('click', () => openProductModal(products.find((p) => p.id === b.dataset.edit))));
    tbody.querySelectorAll('[data-del]').forEach((b) =>
      b.addEventListener('click', () => deleteProduct(b.dataset.del)));
  }

  async function fillCategorySelect() {
    const cats = await U.getCategories();
    const sel = document.querySelector('[data-cat-select]');
    sel.innerHTML = '<option value="">Selecione...</option>' +
      cats.map((c) => `<option value="${c.id}">${c.name}</option>`).join('');
  }

  function setupProductModal() {
    const modal = document.querySelector('[data-product-modal]');
    document.querySelector('[data-new-product]').addEventListener('click', () => openProductModal(null));
    document.querySelectorAll('[data-close-modal]').forEach((b) =>
      b.addEventListener('click', () => modal.classList.remove('open')));
    modal.addEventListener('click', (e) => { if (e.target === modal) modal.classList.remove('open'); });

    // Upload de imagens
    const uploader = document.querySelector('[data-uploader]');
    const fileInput = document.querySelector('[data-file-input]');
    uploader.addEventListener('click', () => fileInput.click());
    fileInput.addEventListener('change', handleUpload);

    // Submit
    document.querySelector('[data-product-form]').addEventListener('submit', saveProduct);
  }

  function openProductModal(product) {
    const modal = document.querySelector('[data-product-modal]');
    const form = document.querySelector('[data-product-form]');
    form.reset();
    uploadedImages = [];

    document.querySelector('[data-modal-title]').textContent = product ? 'Editar Produto' : 'Novo Produto';

    if (product) {
      form.id.value = product.id;
      form.name.value = product.name;
      form.price.value = product.price;
      form.compare_price.value = product.compare_price || '';
      form.category_id.value = product.category_id || '';
      form.stock.value = product.stock;
      form.sizes.value = (product.sizes || []).join(', ');
      form.featured.checked = !!product.featured;
      form.active.checked = !!product.active;
      form.description.value = product.description || '';
      uploadedImages = [...(product.images || [])];
      // Tabela de medidas -> texto
      if (Array.isArray(product.size_chart) && product.size_chart.length) {
        form.size_chart.value = product.size_chart
          .map((r) => Object.values(r).join(';')).join('\n');
      }
    } else {
      form.active.checked = true;
    }
    renderImgPreview();
    modal.classList.add('open');
  }

  async function handleUpload(e) {
    const files = [...e.target.files];
    if (!files.length) return;
    U.toast('Enviando imagem(ns)...');

    for (const file of files) {
      const ext = file.name.split('.').pop();
      const path = `products/${Date.now()}-${Math.random().toString(36).slice(2)}.${ext}`;
      const { error } = await sb.storage.from('product-images').upload(path, file, { upsert: false });
      if (error) { U.toast('Erro no upload: ' + error.message); continue; }
      const { data } = sb.storage.from('product-images').getPublicUrl(path);
      uploadedImages.push(data.publicUrl);
    }
    renderImgPreview();
    e.target.value = '';
  }

  function renderImgPreview() {
    const box = document.querySelector('[data-img-preview]');
    box.innerHTML = uploadedImages.map((url, i) => `
      <div class="thumb">
        <img src="${url}">
        <button type="button" data-rm-img="${i}">×</button>
      </div>`).join('');
    box.querySelectorAll('[data-rm-img]').forEach((b) =>
      b.addEventListener('click', () => { uploadedImages.splice(+b.dataset.rmImg, 1); renderImgPreview(); }));
  }

  async function saveProduct(e) {
    e.preventDefault();
    const form = e.target;
    const btn = document.querySelector('[data-save-product]');
    btn.textContent = 'Salvando...';
    btn.style.pointerEvents = 'none';

    // Parse tabela de medidas
    let chart = [];
    const raw = form.size_chart.value.trim();
    if (raw) {
      chart = raw.split('\n').map((line) => {
        const [t, busto, cintura, comp] = line.split(';').map((s) => (s || '').trim());
        return { Tamanho: t, Busto: busto, Cintura: cintura, Comprimento: comp };
      });
    }

    const name = form.name.value.trim();
    const payload = {
      name,
      slug: U.slugify(name) + '-' + Math.random().toString(36).slice(2, 6),
      price: parseFloat(form.price.value) || 0,
      compare_price: form.compare_price.value ? parseFloat(form.compare_price.value) : null,
      category_id: form.category_id.value || null,
      stock: parseInt(form.stock.value) || 0,
      sizes: form.sizes.value.split(',').map((s) => s.trim()).filter(Boolean),
      featured: form.featured.checked,
      active: form.active.checked,
      description: form.description.value.trim(),
      images: uploadedImages,
      size_chart: chart,
    };

    let res;
    if (form.id.value) {
      delete payload.slug; // mantém o slug original ao editar
      res = await sb.from('products').update(payload).eq('id', form.id.value);
    } else {
      res = await sb.from('products').insert(payload);
    }

    btn.textContent = 'Salvar Produto';
    btn.style.pointerEvents = '';

    if (res.error) { U.toast('Erro: ' + res.error.message); return; }
    document.querySelector('[data-product-modal]').classList.remove('open');
    U.toast('Produto salvo ✓');
    loadProducts();
    loadDashboard();
  }

  async function deleteProduct(id) {
    if (!confirm('Excluir este produto permanentemente?')) return;
    const { error } = await sb.from('products').delete().eq('id', id);
    if (error) { U.toast('Erro ao excluir.'); return; }
    U.toast('Produto excluído');
    loadProducts();
    loadDashboard();
  }

  /* ============================================================
     PEDIDOS
     ============================================================ */
  const STATUSES = ['pendente', 'pago', 'enviado', 'concluido', 'cancelado'];

  async function loadOrders() {
    const { data: orders } = await sb.from('orders').select('*').order('created_at', { ascending: false });
    const tbody = document.querySelector('[data-orders-table]');

    if (!orders || !orders.length) {
      tbody.innerHTML = '<tr><td colspan="7" class="empty">Nenhum pedido recebido ainda.</td></tr>';
      return;
    }
    tbody.innerHTML = orders.map((o) => `
      <tr>
        <td>#${o.id.slice(0, 8).toUpperCase()}</td>
        <td>${o.customer_name}<br><span class="hint">${o.customer_phone || ''}</span></td>
        <td>${(o.items || []).reduce((s, i) => s + i.qty, 0)} itens</td>
        <td>${money(o.total)}</td>
        <td>${(o.payment_method || '').toUpperCase()}</td>
        <td>
          <select data-status="${o.id}" class="pill ${o.status}" style="border:none;padding:.3rem;cursor:pointer">
            ${STATUSES.map((s) => `<option value="${s}" ${s === o.status ? 'selected' : ''}>${s}</option>`).join('')}
          </select>
        </td>
        <td>${fmtDate(o.created_at)}</td>
      </tr>`).join('');

    tbody.querySelectorAll('[data-status]').forEach((sel) =>
      sel.addEventListener('change', async () => {
        const { error } = await sb.from('orders').update({ status: sel.value }).eq('id', sel.dataset.status);
        if (error) U.toast('Erro ao atualizar.');
        else { U.toast('Status atualizado'); sel.className = 'pill ' + sel.value; loadDashboard(); }
      }));
  }

  /* ============================================================
     CONFIGURAÇÕES (banners / textos / contatos)
     ============================================================ */
  let settingsCache = {};

  async function loadSettingsValues() {
    const keys = ['hero', 'promo_bar', 'contact'];
    for (const k of keys) {
      const v = await U.getSetting(k);
      settingsCache[k] = v || {};
    }
    document.querySelectorAll('[data-set]').forEach((el) => {
      const [key, field] = el.dataset.set.split('.');
      const val = (settingsCache[key] || {})[field];
      if (el.type === 'checkbox') el.checked = !!val;
      else el.value = val != null ? val : '';
    });
  }

  function setupSettings() {
    document.querySelector('[data-save-settings]').addEventListener('click', saveSettings);
  }

  async function saveSettings() {
    const updates = {};
    document.querySelectorAll('[data-set]').forEach((el) => {
      const [key, field] = el.dataset.set.split('.');
      updates[key] = updates[key] || { ...(settingsCache[key] || {}) };
      updates[key][field] = el.type === 'checkbox' ? el.checked : el.value;
    });

    for (const key in updates) {
      const { error } = await sb.from('settings').upsert({ key, value: updates[key] });
      if (error) { U.toast('Erro ao salvar ' + key); return; }
    }
    settingsCache = updates;
    U.toast('Configurações salvas ✓');
  }

  /* ---------- Utilitário ---------- */
  function fmtDate(d) {
    return new Date(d).toLocaleDateString('pt-BR', { day: '2-digit', month: '2-digit', year: '2-digit' });
  }
})();

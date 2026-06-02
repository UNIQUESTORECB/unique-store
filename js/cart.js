/* ============================================================
   UNIQUE STORE — Carrinho
   ============================================================ */
(function () {
  const U = window.UStore;
  const FREE_SHIPPING = 399;
  const SHIPPING_FLAT = 29.9;

  const layout = document.querySelector('[data-cart-layout]');
  const emptyEl = document.querySelector('[data-empty]');
  const itemsEl = document.querySelector('[data-items]');

  function render() {
    const items = U.cart.get();

    if (!items.length) {
      layout.style.display = 'none';
      emptyEl.style.display = 'block';
      return;
    }
    layout.style.display = 'grid';
    emptyEl.style.display = 'none';

    itemsEl.innerHTML = items.map((i) => `
      <div class="cart-item" data-key="${i.key}">
        <a href="product.html?p=${i.slug}">
          ${i.image ? `<img src="${i.image}" alt="${i.name}">` : '<div class="skeleton" style="width:96px;height:120px"></div>'}
        </a>
        <div>
          <a href="product.html?p=${i.slug}"><div class="ci-name">${i.name}</div></a>
          <div class="ci-meta">${i.size ? 'Tamanho: ' + i.size : 'Tamanho único'}</div>
          <div class="ci-price">${U.money(i.price)}</div>
          <div class="ci-qty">
            <button data-minus>−</button><span>${i.qty}</span><button data-plus>+</button>
          </div>
        </div>
        <div class="ci-right">
          <div class="ci-total">${U.money(i.price * i.qty)}</div>
          <button class="ci-remove" data-remove>Remover</button>
        </div>
      </div>`).join('');

    bindRows();
    updateTotals();
  }

  function bindRows() {
    itemsEl.querySelectorAll('.cart-item').forEach((row) => {
      const key = row.dataset.key;
      const item = U.cart.get().find((i) => i.key === key);
      row.querySelector('[data-minus]').addEventListener('click', () => { U.cart.setQty(key, item.qty - 1); });
      row.querySelector('[data-plus]').addEventListener('click', () => { U.cart.setQty(key, item.qty + 1); });
      row.querySelector('[data-remove]').addEventListener('click', () => { U.cart.remove(key); U.toast('Item removido'); });
    });
  }

  function updateTotals() {
    const subtotal = U.cart.subtotal();
    const freeShip = subtotal >= FREE_SHIPPING;
    const shipping = subtotal > 0 && !freeShip ? SHIPPING_FLAT : 0;
    const total = subtotal + shipping;

    document.querySelector('[data-subtotal]').textContent = U.money(subtotal);
    document.querySelector('[data-shipping]').textContent = freeShip ? 'Grátis' : (subtotal ? U.money(shipping) : '—');
    document.querySelector('[data-total]').textContent = U.money(total);
  }

  document.addEventListener('cart:change', render);
  render();
})();

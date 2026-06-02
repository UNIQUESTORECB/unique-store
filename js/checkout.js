/* ============================================================
   UNIQUE STORE — Checkout
   ============================================================ */
(function () {
  const U = window.UStore;
  const FREE_SHIPPING = 399;
  const SHIPPING_FLAT = 29.9;
  const form = document.querySelector('[data-checkout-form]');

  function payMethod() {
    return (document.querySelector('input[name="pay"]:checked') || {}).value || 'pix';
  }

  function totals() {
    const subtotal = U.cart.subtotal();
    const shipping = subtotal >= FREE_SHIPPING || subtotal === 0 ? 0 : SHIPPING_FLAT;
    const discount = payMethod() === 'pix' ? subtotal * 0.1 : 0;
    return { subtotal, shipping, discount, total: subtotal + shipping - discount };
  }

  function renderSummary() {
    const items = U.cart.get();
    if (!items.length) { location.href = 'cart.html'; return; }

    document.querySelector('[data-summary-items]').innerHTML = items.map((i) => `
      <div class="sum-item">
        ${i.image ? `<img src="${i.image}" alt="">` : '<div class="skeleton" style="width:48px;height:60px"></div>'}
        <div style="flex:1">
          <div>${i.name}</div>
          <div class="q">${i.qty}× ${i.size ? '· ' + i.size : ''}</div>
        </div>
        <div>${U.money(i.price * i.qty)}</div>
      </div>`).join('');

    const t = totals();
    document.querySelector('[data-subtotal]').textContent = U.money(t.subtotal);
    document.querySelector('[data-shipping]').textContent = t.shipping ? U.money(t.shipping) : 'Grátis';
    const dRow = document.querySelector('[data-discount-row]');
    if (t.discount > 0) { dRow.style.display = 'flex'; document.querySelector('[data-discount]').textContent = '- ' + U.money(t.discount); }
    else dRow.style.display = 'none';
    document.querySelector('[data-total]').textContent = U.money(t.total);
  }

  // Seleção visual de pagamento
  document.querySelectorAll('.pay-opt').forEach((opt) => {
    opt.addEventListener('click', () => {
      document.querySelectorAll('.pay-opt').forEach((o) => o.classList.remove('active'));
      opt.classList.add('active');
      opt.querySelector('input').checked = true;
      renderSummary();
    });
  });

  // Preenchimento automático de endereço pelo CEP (ViaCEP)
  const cep = document.getElementById('cep');
  cep.addEventListener('blur', async () => {
    const v = cep.value.replace(/\D/g, '');
    if (v.length !== 8) return;
    try {
      const r = await fetch(`https://viacep.com.br/ws/${v}/json/`);
      const d = await r.json();
      if (!d.erro) {
        form.street.value = d.logradouro || '';
        form.district.value = d.bairro || '';
        form.city.value = d.localidade || '';
        form.state.value = d.uf || '';
        form.number.focus();
      }
    } catch (_) {}
  });

  // Envio do pedido
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const items = U.cart.get();
    if (!items.length) return;

    const t = totals();
    const f = form;
    const order = {
      customer_name: f.name.value.trim(),
      customer_email: f.email.value.trim(),
      customer_phone: f.phone.value.trim(),
      address: {
        cep: f.cep.value, street: f.street.value, number: f.number.value,
        district: f.district.value, complement: f.complement.value,
        city: f.city.value, state: f.state.value, cpf: f.cpf.value,
      },
      items: items.map((i) => ({ product_id: i.id, name: i.name, price: i.price, qty: i.qty, size: i.size })),
      subtotal: t.subtotal,
      shipping: t.shipping,
      total: t.total,
      payment_method: payMethod(),
      status: 'pendente',
    };

    const btn = document.querySelector('[data-submit]');
    btn.textContent = 'Processando...';
    btn.style.pointerEvents = 'none';

    let orderId = 'OFFLINE';
    if (U.ready) {
      const res = await U.createOrder(order);
      if (res && res.error) { U.toast('Erro ao registrar pedido.'); btn.textContent = 'Confirmar Pedido'; btn.style.pointerEvents = ''; return; }
      if (res && res.data) orderId = res.data.id.slice(0, 8).toUpperCase();
    }

    finalize(order, orderId);
  });

  function finalize(order, orderId) {
    const method = order.payment_method;

    // Monta mensagem do pedido
    const lines = order.items.map((i) => `• ${i.qty}x ${i.name}${i.size ? ' (' + i.size + ')' : ''} — ${U.money(i.price * i.qty)}`).join('\n');
    const msg =
`*NOVO PEDIDO — UNIQUE STORE*
Pedido: #${orderId}

${lines}

Total: *${U.money(order.total)}*
Pagamento: ${method.toUpperCase()}

Cliente: ${order.customer_name}
Endereço: ${order.address.street}, ${order.address.number} - ${order.address.city}/${order.address.state}`;

    if (method === 'whatsapp') {
      U.getSetting('contact').then((c) => {
        const num = (c && c.whatsapp) || '5599999999999';
        U.cart.clear();
        window.location.href = `https://wa.me/${num}?text=${encodeURIComponent(msg)}`;
      });
      return;
    }

    // Pix / Cartão / Mercado Pago — placeholder pronto para integração
    U.cart.clear();
    showSuccess(order, orderId, method);
  }

  function showSuccess(order, orderId, method) {
    const body = document.body;
   const next = method === 'pix'
  ? `
  <strong>Pagamento via PIX</strong><br><br>
  Chave PIX:<br>
  <strong>15997467695</strong><br><br>

  Recebedor:<br>
  <strong>gabriela_rodolfo_da_mata_monteiro</strong><br><br>

  Após realizar o pagamento envie o comprovante pelo WhatsApp para agilizar a confirmação do pedido.
  `
      : method === 'mercadopago'
      ? 'Você será redirecionado ao Mercado Pago para concluir o pagamento. <em>(Configure suas credenciais — ver README)</em>'
      : 'Recebemos seu pedido. Em breve entraremos em contato para o pagamento. <em>(Integração de cartão: ver README)</em>';

    body.innerHTML = `
      <div style="min-height:100vh;display:grid;place-items:center;text-align:center;padding:2rem;background:var(--grey-100)">
        <div style="max-width:520px">
          <div style="width:72px;height:72px;border-radius:50%;border:1px solid var(--gold);display:grid;place-items:center;margin:0 auto 1.6rem;color:var(--gold);font-size:2rem">✓</div>
          <span class="eyebrow">Pedido Confirmado</span>
          <h1 style="font-family:var(--font-display);font-size:2.8rem;margin:.8rem 0">Obrigado, ${order.customer_name.split(' ')[0]}!</h1>
          <p class="muted" style="margin-bottom:.6rem">Seu pedido <strong>#${orderId}</strong> foi registrado.</p>
          <<div class="muted" style="margin-bottom:2rem">
  ${next}
</div>
          <div style="background:#fff;padding:1.4rem;text-align:left;margin-bottom:2rem;border:1px solid var(--grey-200)">
            <div style="display:flex;justify-content:space-between;padding:.3rem 0"><span class="muted">Total</span><strong>${U.money(order.total)}</strong></div>
            <div style="display:flex;justify-content:space-between;padding:.3rem 0"><span class="muted">Pagamento</span><span>${method.toUpperCase()}</span></div>
          </div>
          <a class="btn" href="index.html">Voltar à loja</a>
        </div>
      </div>`;
  }

  renderSummary();
})();

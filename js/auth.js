/* ============================================================
   UNIQUE STORE — Autenticação do Admin (Supabase Auth)
   ============================================================ */
(function () {
  const U = window.UStore;
  const sb = U.supabase;

  /* ---------- Página de LOGIN ---------- */
  const loginForm = document.querySelector('[data-login]');
  if (loginForm) {
    const err = loginForm.querySelector('[data-err]');
    const btn = loginForm.querySelector('[data-submit]');

    // Já logado? Vai direto pro dashboard
    if (U.ready) {
      sb.auth.getSession().then(({ data }) => {
        if (data.session) location.href = 'dashboard.html';
      });
    }

    loginForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      err.textContent = '';

      if (!U.ready) {
        err.textContent = 'Supabase não configurado (edite js/supabase-config.js).';
        return;
      }
      btn.textContent = 'Entrando...';
      btn.style.pointerEvents = 'none';

      const { error } = await sb.auth.signInWithPassword({
        email: loginForm.email.value.trim(),
        password: loginForm.password.value,
      });

      if (error) {
        err.textContent = 'E-mail ou senha inválidos.';
        btn.textContent = 'Entrar';
        btn.style.pointerEvents = '';
      } else {
        location.href = 'dashboard.html';
      }
    });
  }

  /* ---------- Guarda de sessão (dashboard) ---------- */
  U.requireAuth = async function () {
    if (!U.ready) return null;
    const { data } = await sb.auth.getSession();
    if (!data.session) { location.href = 'login.html'; return null; }
    return data.session.user;
  };

  U.logout = async function () {
    if (U.ready) await sb.auth.signOut();
    location.href = 'login.html';
  };
})();

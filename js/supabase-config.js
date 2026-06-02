/* ============================================================
   CONFIGURAÇÃO DO SUPABASE
   ------------------------------------------------------------
   ÚNICO arquivo que você precisa editar para conectar o banco.
   1. Crie um projeto em https://supabase.com
   2. Vá em Project Settings > API
   3. Cole abaixo a URL e a chave "anon public"
   ============================================================ */

const SUPABASE_URL = 'https://abnqhscziylfichwfyzd.supabase.co';
const SUPABASE_ANON_KEY = 'sb_publishable_SfthRDkksRQXuZpTcVExug_ru7HFsFd';

/* Não edite abaixo desta linha ------------------------------ */

// Carrega o cliente Supabase via CDN (incluído no <head> das páginas)
const supabaseClient = window.supabase
  ? window.supabase.createClient(SUPABASE_URL, SUPABASE_ANON_KEY)
  : null;

// Indica se a conexão foi configurada (evita erros antes de configurar)
const SUPABASE_READY =
  SUPABASE_URL.includes('supabase.co') &&
  !SUPABASE_URL.includes('SEU-PROJETO') &&
  !SUPABASE_ANON_KEY.includes('SUA-CHAVE');

window.UStore = window.UStore || {};
window.UStore.supabase = supabaseClient;
window.UStore.ready = SUPABASE_READY;

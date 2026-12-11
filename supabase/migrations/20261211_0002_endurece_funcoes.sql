-- Aplicada no projeto Guianimal em 11/12/2026, depois do aviso de segurança do Supabase.
alter function public.toca_atualizado() set search_path = public;
revoke all on function public.registrar_auditoria() from public, anon, authenticated;
revoke all on function public.regras_parceiro() from public, anon, authenticated;
revoke all on function public.toca_atualizado() from public, anon, authenticated;
revoke all on function public.papel_atual() from public, anon;
revoke all on function public.pode_editar() from public, anon;
revoke all on function public.pode_publicar() from public, anon;
revoke all on function public.eh_admin() from public, anon;
revoke all on function public.pode_comercial() from public, anon;
revoke all on function public.resumo_painel() from public, anon;
grant execute on function public.papel_atual(), public.pode_editar(), public.pode_publicar(), public.eh_admin(), public.pode_comercial(), public.resumo_painel() to authenticated;
-- eh_equipe e parceiro_visivel ficam liberadas: as regras de leitura pública dependem delas.

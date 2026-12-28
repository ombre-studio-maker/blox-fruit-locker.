drop function if exists public.bfl_admin_prepare_user_deletion(uuid);

create or replace function public.bfl_admin_prepare_user_deletion(
  p_user_id uuid,
  p_preserve_archive boolean default false
)
returns jsonb
language plpgsql
security definer
set search_path = public, auth
as $$
begin
  if p_user_id is null then
    raise exception 'Identifiant de compte manquant.';
  end if;

  if exists (select 1 from public.user_roles where user_id = p_user_id and role = 'owner')
     or exists (select 1 from public.bfl_owner_principal where user_id = p_user_id) then
    raise exception 'Le compte Owner permanent est protégé.';
  end if;

  update public.bfl_user_reports set handled_by = null where handled_by = p_user_id;
  delete from public.bfl_change_queue where owner_decided_by = p_user_id;
  delete from public.bfl_release_requests where requested_by = p_user_id or reviewed_by = p_user_id;
  delete from public.bfl_staff_missions where created_by = p_user_id;
  delete from public.bfl_temporary_panel_access where granted_by = p_user_id;
  delete from public.bfl_creator_missions where created_by = p_user_id;

  if not p_preserve_archive then
    delete from public.bfl_account_archives where user_id = p_user_id;
  end if;

  update public.bfl_internal_work_backlog
     set actor_id = null, actor_username = 'Compte supprimé'
   where actor_id = p_user_id;

  return jsonb_build_object('ok', true, 'user_id', p_user_id, 'archive_preserved', p_preserve_archive);
end;
$$;

revoke all on function public.bfl_admin_prepare_user_deletion(uuid,boolean) from public, anon, authenticated;
grant execute on function public.bfl_admin_prepare_user_deletion(uuid,boolean) to service_role;
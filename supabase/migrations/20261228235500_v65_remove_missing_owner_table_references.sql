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

  if exists (select 1 from public.user_roles where user_id = p_user_id and role = 'owner') then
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

create or replace function public.bfl_owner_reset_non_owner_roles()
returns jsonb
language plpgsql
security definer
set search_path = public, auth
as $$
declare
  caller_id uuid := auth.uid();
  affected integer := 0;
begin
  if caller_id is null
     or not exists (
       select 1 from public.user_roles
       where user_id = caller_id and role = 'owner'
     ) then
    raise exception 'Action réservée à l’Owner permanent.';
  end if;

  update public.user_roles
     set role = 'player'
   where role <> 'owner'
     and role <> 'player';

  get diagnostics affected = row_count;

  insert into public.locker_audit_log(actor_id, actor_role, action, entity_type, details)
  values (
    caller_id, 'owner', 'non_owner_roles_reset_to_player', 'user_roles',
    jsonb_build_object('updated_accounts', affected, 'release', 'V6.5')
  );

  return jsonb_build_object('ok', true, 'updated_accounts', affected);
end;
$$;

revoke all on function public.bfl_owner_reset_non_owner_roles() from public, anon, authenticated;
grant execute on function public.bfl_owner_reset_non_owner_roles() to service_role;
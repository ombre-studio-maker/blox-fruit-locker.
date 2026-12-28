-- V6.5 private preparation: secure account deletion and Owner-only role reset at release.
-- Applied to the Supabase project on 2026-12-28. Functions are dormant until explicitly called.

create or replace function public.bfl_admin_prepare_user_deletion(p_user_id uuid)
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

  -- Clear restrictive references before the Auth Admin API permanently deletes the user.
  update public.bfl_user_reports
     set handled_by = null
   where handled_by = p_user_id;

  delete from public.bfl_change_queue
   where owner_decided_by = p_user_id;

  delete from public.bfl_release_requests
   where requested_by = p_user_id or reviewed_by = p_user_id;

  delete from public.bfl_staff_missions
   where created_by = p_user_id;

  delete from public.bfl_temporary_panel_access
   where granted_by = p_user_id;

  delete from public.bfl_creator_missions
   where created_by = p_user_id;

  delete from public.bfl_account_archives
   where user_id = p_user_id;

  update public.bfl_internal_work_backlog
     set actor_id = null,
         actor_username = 'Compte supprimé'
   where actor_id = p_user_id;

  return jsonb_build_object('ok', true, 'user_id', p_user_id);
end;
$$;

revoke all on function public.bfl_admin_prepare_user_deletion(uuid) from public, anon, authenticated;
grant execute on function public.bfl_admin_prepare_user_deletion(uuid) to service_role;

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
     or not (
       exists (select 1 from public.user_roles where user_id = caller_id and role = 'owner')
       or exists (select 1 from public.bfl_owner_principal where user_id = caller_id)
     ) then
    raise exception 'Action réservée à l’Owner permanent.';
  end if;

  update public.user_roles
     set role = 'player'
   where role <> 'owner'
     and role <> 'player'
     and user_id not in (select user_id from public.bfl_owner_principal);

  get diagnostics affected = row_count;

  insert into public.locker_audit_log(actor_id, actor_role, action, entity_type, details)
  values (
    caller_id,
    'owner',
    'non_owner_roles_reset_to_player',
    'user_roles',
    jsonb_build_object('updated_accounts', affected, 'release', 'V6.5')
  );

  return jsonb_build_object('ok', true, 'updated_accounts', affected);
end;
$$;

revoke all on function public.bfl_owner_reset_non_owner_roles() from public, anon;
grant execute on function public.bfl_owner_reset_non_owner_roles() to authenticated;

create or replace function public.bfl_owner_publish_v65(p_settings jsonb)
returns jsonb
language plpgsql
security definer
set search_path = public, auth
as $$
begin
  if not public.bfl_is_owner() then
    raise exception 'Owner uniquement';
  end if;
  if jsonb_typeof(p_settings) <> 'object'
     or coalesce(p_settings->>'site_version','') <> 'V6.5'
     or coalesce(p_settings->>'public_version','') <> 'V6.5'
     or coalesce((p_settings->>'v6_public_enabled')::boolean,false) is not true then
    raise exception 'Paramètres de publication V6.5 invalides.';
  end if;

  if exists (
    select 1 from public.bfl_internal_work_backlog
    where coalesce(work_status,'todo') <> 'completed'
  ) then
    raise exception 'La préparation interne V6.5 contient encore des tâches non terminées.';
  end if;

  if exists (
    select 1 from public.bfl_change_queue
    where scope = 'owner'
      and status = 'pending'
      and coalesce(owner_decision,'pending') <> 'completed'
      and action <> 'publish_v6'
      and (expires_at is null or expires_at > now())
  ) then
    raise exception 'La file privée Owner contient encore des tâches non terminées.';
  end if;

  perform public.bfl_owner_reset_non_owner_roles();
  perform public.bfl_owner_set_settings(p_settings);

  return jsonb_build_object('ok',true,'site_version','V6.5','roles_reset',true);
end;
$$;

revoke all on function public.bfl_owner_publish_v65(jsonb) from public, anon;
grant execute on function public.bfl_owner_publish_v65(jsonb) to authenticated;

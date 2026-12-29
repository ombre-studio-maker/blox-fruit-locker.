-- V7: notify only Owner accounts when a publication/release request is submitted.
create or replace function public.bfl_notify_release_request()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
  if new.status <> 'pending' then
    return new;
  end if;

  insert into public.bfl_notifications(user_id, kind, title, body, target_id)
  select ur.user_id,
         'creator_publication_request',
         'Nouvelle demande de publication',
         coalesce(new.title, 'Demande sans titre') || ' · ' ||
           case new.request_type
             when 'scheduled_update' then 'Mise à jour programmée'
             when 'journal' then 'Journal des versions'
             when 'countdown' then 'Compte à rebours'
             else new.request_type
           end || ' · ' || coalesce(new.requested_username, 'Owner'),
         new.id
    from public.user_roles ur
   where lower(ur.role) = 'owner'
     and not exists (
       select 1
         from public.bfl_notifications n
        where n.user_id = ur.user_id
          and n.kind = 'creator_publication_request'
          and n.target_id = new.id
     );
  return new;
end;
$$;

drop trigger if exists bfl_notify_release_request_after_insert on public.bfl_release_requests;
create trigger bfl_notify_release_request_after_insert
after insert on public.bfl_release_requests
for each row execute function public.bfl_notify_release_request();

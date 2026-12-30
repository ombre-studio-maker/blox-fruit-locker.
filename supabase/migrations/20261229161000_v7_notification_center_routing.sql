-- V7: route creator publications, events and scheduled releases into the existing notification center.
create or replace function public.bfl_notify_creator_post()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_username text;
  v_networks text;
  v_body text;
begin
  select coalesce(nullif(pp.username, ''), 'Un influenceur')
    into v_username
    from public.bfl_player_profiles pp
   where pp.user_id = new.user_id;

  select string_agg(value, ', ' order by value)
    into v_networks
    from jsonb_array_elements_text(coalesce(new.social_networks, '[]'::jsonb)) as n(value);

  v_body := coalesce(v_username, 'Un influenceur') || ' a publié sur ' ||
            coalesce(nullif(v_networks, ''), 'un réseau social') || ' : ' ||
            coalesce(nullif(new.title, ''), 'Publication sans titre');

  if tg_op = 'INSERT' then
    if new.post_type = 'suggestion' and new.status = 'pending' then
      -- A publication request is private to the Owner.
      insert into public.bfl_notifications(user_id, kind, title, body, target_id)
      select ur.user_id, 'creator_publication_request', 'Nouvelle demande de publication',
             coalesce(v_username, 'Un influenceur') || ' a envoyé une demande : ' || coalesce(new.title, ''),
             new.id
        from public.user_roles ur
       where lower(ur.role) = 'owner'
         and not exists (
           select 1 from public.bfl_notifications n
            where n.user_id = ur.user_id
              and n.kind = 'creator_publication_request'
              and n.target_id = new.id
         );
    elsif new.status = 'published' and new.post_type in ('video', 'announcement') then
      -- Published creator posts notify staff, not ordinary players.
      insert into public.bfl_notifications(user_id, kind, title, body, target_id)
      select ur.user_id, 'creator_post', 'Nouvelle publication Influenceur', v_body, new.id
        from public.user_roles ur
       where lower(ur.role) in ('owner', 'admin', 'testeur', 'influenceur')
         and ur.user_id <> new.user_id
         and not exists (
           select 1 from public.bfl_notifications n
            where n.user_id = ur.user_id
              and n.kind = 'creator_post'
              and n.target_id = new.id
         );
    end if;
  elsif tg_op = 'UPDATE' then
    if old.status is distinct from new.status then
      insert into public.bfl_notifications(user_id, kind, title, body, target_id)
      values(new.user_id, 'system', 'Publication examinée',
             'Le statut de ta publication a été mis à jour.', new.id);

      if new.status = 'published' and new.post_type in ('video', 'announcement') then
        insert into public.bfl_notifications(user_id, kind, title, body, target_id)
        select ur.user_id, 'creator_post', 'Nouvelle publication Influenceur', v_body, new.id
          from public.user_roles ur
         where lower(ur.role) in ('owner', 'admin', 'testeur', 'influenceur')
           and ur.user_id <> new.user_id
           and not exists (
             select 1 from public.bfl_notifications n
              where n.user_id = ur.user_id
                and n.kind = 'creator_post'
                and n.target_id = new.id
           );
      end if;
    end if;
  end if;
  return new;
end;
$$;

create or replace function public.bfl_notify_event()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_public_enabled boolean := false;
  v_body text;
begin
  if not new.is_public then return new; end if;
  if tg_op = 'UPDATE'
     and old.is_public is not distinct from new.is_public
     and old.title is not distinct from new.title
     and old.description is not distinct from new.description
     and old.starts_at is not distinct from new.starts_at
     and old.ends_at is not distinct from new.ends_at then
    return new;
  end if;

  begin
    v_public_enabled := coalesce((public.bfl_get_public_settings() ->> 'v6_public_enabled')::boolean, false);
  exception when others then
    v_public_enabled := false;
  end;

  v_body := coalesce(new.title, 'Nouvel événement') || ' · ' ||
            to_char(new.starts_at at time zone 'UTC', 'DD/MM/YYYY HH24:MI') || ' UTC';

  insert into public.bfl_notifications(user_id, kind, title, body, target_id)
  select ur.user_id,
         'event_announcement',
         'Nouvel événement Blox Fruits Locker',
         v_body,
         new.id
    from public.user_roles ur
   where (
     (v_public_enabled and lower(ur.role) in ('owner','admin','testeur','influenceur','player','visiteur'))
     or
     (not v_public_enabled and lower(ur.role) in ('owner','admin','testeur','influenceur'))
   )
     and not exists (
       select 1 from public.bfl_notifications n
        where n.user_id = ur.user_id
          and n.kind = 'event_announcement'
          and n.target_id = new.id
          and n.body = v_body
     );
  return new;
end;
$$;

drop trigger if exists bfl_notify_event_after_insert on public.bfl_events;
create trigger bfl_notify_event_after_insert
after insert on public.bfl_events
for each row execute function public.bfl_notify_event();

drop trigger if exists bfl_notify_event_after_update on public.bfl_events;
create trigger bfl_notify_event_after_update
after update on public.bfl_events
for each row execute function public.bfl_notify_event();

create or replace function public.bfl_notify_published_release()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_public_enabled boolean := false;
  v_title text;
  v_version text;
begin
  if old.published_at is not null or new.published_at is null
     or new.request_type <> 'scheduled_update' then
    return new;
  end if;

  begin
    v_public_enabled := coalesce((public.bfl_get_public_settings() ->> 'v6_public_enabled')::boolean, false);
  exception when others then
    v_public_enabled := false;
  end;

  v_title := coalesce(new.payload ->> 'title', new.title, 'Nouvelle mise à jour');
  v_version := coalesce(new.payload ->> 'version', 'Version à venir');

  insert into public.bfl_notifications(user_id, kind, title, body, target_id)
  select ur.user_id,
         'release_announcement',
         'Nouvelle mise à jour Blox Fruits Locker',
         v_title || ' · ' || v_version,
         new.id
    from public.user_roles ur
   where (
     (v_public_enabled and lower(ur.role) in ('owner','admin','testeur','influenceur','player','visiteur'))
     or
     (not v_public_enabled and lower(ur.role) in ('owner','admin','testeur','influenceur'))
   )
     and not exists (
       select 1 from public.bfl_notifications n
        where n.user_id = ur.user_id
          and n.kind = 'release_announcement'
          and n.target_id = new.id
     );
  return new;
end;
$$;

drop trigger if exists bfl_notify_published_release_after_update on public.bfl_release_requests;
create trigger bfl_notify_published_release_after_update
after update of published_at on public.bfl_release_requests
for each row execute function public.bfl_notify_published_release();

-- Keep the existing notification center wired to creator publication inserts and approvals.
drop trigger if exists bfl_notify_creator_post_after_insert on public.bfl_creator_posts;
create trigger bfl_notify_creator_post_after_insert
after insert on public.bfl_creator_posts
for each row execute function public.bfl_notify_creator_post();

drop trigger if exists bfl_notify_creator_post_after_update on public.bfl_creator_posts;
create trigger bfl_notify_creator_post_after_update
after update of status on public.bfl_creator_posts
for each row execute function public.bfl_notify_creator_post();

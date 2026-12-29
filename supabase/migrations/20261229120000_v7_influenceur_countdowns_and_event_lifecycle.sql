-- Blox Fruits Locker V7 foundations: Influenceur compatibility, named countdowns and event lifecycle.
alter table public.user_roles drop constraint if exists user_roles_role_v15_check;
alter table public.user_roles add constraint user_roles_role_v16_check check (role = any (array['visiteur','player','youtubeur','influenceur','testeur','admin','owner']::text[]));
update public.user_roles set role='influenceur' where role='youtubeur';
alter table public.bfl_staff_missions drop constraint if exists bfl_staff_missions_target_role_check;
alter table public.bfl_staff_missions add constraint bfl_staff_missions_target_role_v2_check check (target_role = any (array['testeur','youtubeur','influenceur']::text[]));
update public.bfl_staff_missions set target_role='influenceur' where target_role='youtubeur';
alter table public.bfl_creator_posts add column if not exists social_networks jsonb not null default '[]'::jsonb;
alter table public.bfl_creator_posts drop constraint if exists bfl_creator_posts_social_networks_check;
alter table public.bfl_creator_posts add constraint bfl_creator_posts_social_networks_check check (jsonb_typeof(social_networks)='array' and jsonb_array_length(social_networks)<=12);
create table if not exists public.bfl_countdowns (
 id uuid primary key default gen_random_uuid(),
 title text not null check (char_length(btrim(title)) between 2 and 100),
 target_at timestamptz not null,
 description text not null default '' check (char_length(description)<=1000),
 is_public boolean not null default false,
 created_by uuid references auth.users(id) on delete set null,
 updated_by uuid references auth.users(id) on delete set null,
 created_at timestamptz not null default now(),
 updated_at timestamptz not null default now()
);
create index if not exists bfl_countdowns_target_at_idx on public.bfl_countdowns(target_at);
alter table public.bfl_countdowns enable row level security;
drop policy if exists bfl_countdowns_read on public.bfl_countdowns;
create policy bfl_countdowns_read on public.bfl_countdowns for select to authenticated using (is_public or exists(select 1 from public.user_roles ur where ur.user_id=(select auth.uid()) and ur.role in ('owner','admin','testeur','influenceur','youtubeur')));
drop policy if exists bfl_countdowns_owner_manage on public.bfl_countdowns;
create policy bfl_countdowns_owner_manage on public.bfl_countdowns for all to authenticated using (exists(select 1 from public.user_roles ur where ur.user_id=(select auth.uid()) and ur.role='owner')) with check (exists(select 1 from public.user_roles ur where ur.user_id=(select auth.uid()) and ur.role='owner'));
grant select,insert,update,delete on public.bfl_countdowns to authenticated;
create or replace function public.bfl_enforce_event_limit() returns trigger language plpgsql set search_path=public as $$
declare active_count integer;
begin
 perform pg_advisory_xact_lock(hashtext('bfl_events_max_30'));
 select count(*) into active_count from public.bfl_events where starts_at > now() and id is distinct from new.id;
 if new.starts_at > now() and active_count >= 30 then raise exception 'La limite de 30 événements futurs est atteinte.'; end if;
 return new;
end; $$;
drop trigger if exists bfl_events_limit_30 on public.bfl_events;
create trigger bfl_events_limit_30 before insert or update of starts_at on public.bfl_events for each row execute function public.bfl_enforce_event_limit();
create or replace function public.bfl_cleanup_expired_events() returns integer language plpgsql security invoker set search_path=public as $$
declare removed_count integer;
begin
 delete from public.bfl_events where ends_at is not null and ends_at <= now()-interval '48 hours';
 get diagnostics removed_count = row_count;
 return removed_count;
end; $$;
revoke all on function public.bfl_cleanup_expired_events() from public, anon, authenticated;
do $$
begin
 if exists(select 1 from cron.job where jobname='bfl-delete-events-48h') then perform cron.unschedule('bfl-delete-events-48h'); end if;
 perform cron.schedule('bfl-delete-events-48h','15 * * * *',$job$select public.bfl_cleanup_expired_events();$job$);
end $$;

create table if not exists public.bfl_staff_rewards (
 id uuid primary key default gen_random_uuid(),
 user_id uuid not null references auth.users(id) on delete cascade,
 target_role text not null check (target_role in ('testeur','influenceur')),
 title text not null check (char_length(btrim(title)) between 2 and 120),
 description text not null default '' check (char_length(description)<=2000),
 created_by uuid references auth.users(id) on delete set null,
 created_at timestamptz not null default now()
);
create index if not exists bfl_staff_rewards_user_created_idx on public.bfl_staff_rewards(user_id,created_at desc);
alter table public.bfl_staff_rewards enable row level security;
drop policy if exists bfl_staff_rewards_read_own on public.bfl_staff_rewards;
create policy bfl_staff_rewards_read_own on public.bfl_staff_rewards for select to authenticated
 using (user_id=(select auth.uid()) or public.bfl_is_permanent_owner());
drop policy if exists bfl_staff_rewards_owner_manage on public.bfl_staff_rewards;
create policy bfl_staff_rewards_owner_manage on public.bfl_staff_rewards for all to authenticated
 using (public.bfl_is_permanent_owner()) with check (public.bfl_is_permanent_owner());
grant select,insert,update,delete on public.bfl_staff_rewards to authenticated;
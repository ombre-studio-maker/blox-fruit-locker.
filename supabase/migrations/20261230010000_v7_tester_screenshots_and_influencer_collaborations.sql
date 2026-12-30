alter table public.bfl_early_access_feedback
  add column if not exists screenshot_path text;

insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('bfl-test-feedback', 'bfl-test-feedback', false, 5242880, array['image/png','image/jpeg','image/webp'])
on conflict (id) do update
set public = false,
    file_size_limit = 5242880,
    allowed_mime_types = array['image/png','image/jpeg','image/webp'];

drop policy if exists "bfl early feedback read" on public.bfl_early_access_feedback;
create policy "bfl early feedback read" on public.bfl_early_access_feedback
for select to authenticated
using (user_id = auth.uid() or public.bfl_is_staff_manager() or public.bfl_is_owner());

drop policy if exists "bfl early feedback staff update" on public.bfl_early_access_feedback;
create policy "bfl early feedback staff update" on public.bfl_early_access_feedback
for update to authenticated
using (public.bfl_is_staff_manager() or public.bfl_is_owner())
with check (public.bfl_is_staff_manager() or public.bfl_is_owner());

create table if not exists public.bfl_creator_collaboration_requests (
  id uuid primary key default gen_random_uuid(),
  creator_id uuid not null references auth.users(id) on delete cascade,
  subject text not null check (char_length(btrim(subject)) between 3 and 120),
  description text not null default '' check (char_length(description) <= 3000),
  preferred_networks jsonb not null default '[]'::jsonb check (jsonb_typeof(preferred_networks) = 'array'),
  status text not null default 'pending' check (status in ('pending','in_review','approved','rejected')),
  staff_note text not null default '' check (char_length(staff_note) <= 2000),
  reviewed_by uuid references auth.users(id) on delete set null,
  reviewed_at timestamptz,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
alter table public.bfl_creator_collaboration_requests enable row level security;

drop policy if exists "bfl collaboration creator read" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration creator read" on public.bfl_creator_collaboration_requests
for select to authenticated
using (creator_id = auth.uid() or public.bfl_is_staff_manager() or public.bfl_is_owner());

drop policy if exists "bfl collaboration creator insert" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration creator insert" on public.bfl_creator_collaboration_requests
for insert to authenticated
with check (creator_id = auth.uid() and (public.bfl_is_influenceur() or public.bfl_is_owner()) and status = 'pending');

drop policy if exists "bfl collaboration staff update" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration staff update" on public.bfl_creator_collaboration_requests
for update to authenticated
using (public.bfl_is_staff_manager() or public.bfl_is_owner())
with check (public.bfl_is_staff_manager() or public.bfl_is_owner());

grant select, insert, update on public.bfl_creator_collaboration_requests to authenticated;

drop policy if exists "bfl tester feedback screenshot upload" on storage.objects;
create policy "bfl tester feedback screenshot upload" on storage.objects
for insert to authenticated
with check (
  bucket_id = 'bfl-test-feedback'
  and (storage.foldername(name))[1] = auth.uid()::text
  and exists (
    select 1 from public.user_roles ur
    where ur.user_id = auth.uid()
      and lower(ur.role) in ('testeur','premium_tester')
  )
  and public.bfl_is_account_active()
);

drop policy if exists "bfl staff read tester feedback screenshots" on storage.objects;
create policy "bfl staff read tester feedback screenshots" on storage.objects
for select to authenticated
using (bucket_id = 'bfl-test-feedback' and (public.bfl_is_staff_manager() or public.bfl_is_owner()));

drop policy if exists "bfl tester delete own feedback screenshot" on storage.objects;
create policy "bfl tester delete own feedback screenshot" on storage.objects
for delete to authenticated
using (
  bucket_id = 'bfl-test-feedback'
  and (storage.foldername(name))[1] = auth.uid()::text
  and public.bfl_is_account_active()
);

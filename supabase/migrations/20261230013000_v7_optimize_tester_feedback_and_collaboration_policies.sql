drop policy if exists "bfl early feedback owner update" on public.bfl_early_access_feedback;
drop policy if exists "bfl early feedback staff update" on public.bfl_early_access_feedback;
create policy "bfl early feedback staff update" on public.bfl_early_access_feedback
for update to authenticated
using ((select public.bfl_is_staff_manager()))
with check ((select public.bfl_is_staff_manager()));

drop policy if exists "bfl early feedback read" on public.bfl_early_access_feedback;
create policy "bfl early feedback read" on public.bfl_early_access_feedback
for select to authenticated
using (user_id = (select auth.uid()) or (select public.bfl_is_staff_manager()));

drop policy if exists "bfl collaboration creator read" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration creator read" on public.bfl_creator_collaboration_requests
for select to authenticated
using (creator_id = (select auth.uid()) or (select public.bfl_is_staff_manager()));

drop policy if exists "bfl collaboration creator insert" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration creator insert" on public.bfl_creator_collaboration_requests
for insert to authenticated
with check (
  creator_id = (select auth.uid())
  and ((select public.bfl_is_influenceur()) or (select public.bfl_is_owner()))
  and status = 'pending'
);

drop policy if exists "bfl collaboration staff update" on public.bfl_creator_collaboration_requests;
create policy "bfl collaboration staff update" on public.bfl_creator_collaboration_requests
for update to authenticated
using ((select public.bfl_is_staff_manager()))
with check ((select public.bfl_is_staff_manager()));

drop policy if exists "bfl tester feedback screenshot upload" on storage.objects;
create policy "bfl tester feedback screenshot upload" on storage.objects
for insert to authenticated
with check (
  bucket_id = 'bfl-test-feedback'
  and (storage.foldername(name))[1] = (select auth.uid())::text
  and exists (
    select 1 from public.user_roles ur
    where ur.user_id = (select auth.uid())
      and lower(ur.role) in ('testeur','premium_tester')
  )
  and (select public.bfl_is_account_active())
);

drop policy if exists "bfl staff read tester feedback screenshots" on storage.objects;
create policy "bfl staff read tester feedback screenshots" on storage.objects
for select to authenticated
using (bucket_id = 'bfl-test-feedback' and (select public.bfl_is_staff_manager()));

drop policy if exists "bfl tester delete own feedback screenshot" on storage.objects;
create policy "bfl tester delete own feedback screenshot" on storage.objects
for delete to authenticated
using (
  bucket_id = 'bfl-test-feedback'
  and (storage.foldername(name))[1] = (select auth.uid())::text
  and (select public.bfl_is_account_active())
);

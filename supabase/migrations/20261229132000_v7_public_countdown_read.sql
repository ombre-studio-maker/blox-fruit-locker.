drop policy if exists bfl_countdowns_public_read on public.bfl_countdowns;
create policy bfl_countdowns_public_read on public.bfl_countdowns for select to anon using (is_public);
grant select on public.bfl_countdowns to anon;
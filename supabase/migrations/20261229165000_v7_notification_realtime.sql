-- Enable secure per-user realtime updates for the existing notification center.
do $$
begin
  if not exists (
    select 1 from pg_publication_tables
    where pubname='supabase_realtime'
      and schemaname='public'
      and tablename='bfl_notifications'
  ) then
    alter publication supabase_realtime add table public.bfl_notifications;
  end if;
end;
$$;

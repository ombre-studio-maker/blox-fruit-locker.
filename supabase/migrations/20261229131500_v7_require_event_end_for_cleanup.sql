alter table public.bfl_events alter column ends_at set not null;
alter table public.bfl_events drop constraint if exists bfl_events_end_after_start;
alter table public.bfl_events add constraint bfl_events_end_after_start check (ends_at > starts_at);
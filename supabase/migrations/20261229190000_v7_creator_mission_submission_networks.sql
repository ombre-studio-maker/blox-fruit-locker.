alter table public.bfl_creator_mission_submissions
  add column if not exists social_networks jsonb not null default '[]'::jsonb;

alter table public.bfl_creator_mission_submissions
  drop constraint if exists bfl_creator_mission_submissions_social_networks_array_check;

alter table public.bfl_creator_mission_submissions
  add constraint bfl_creator_mission_submissions_social_networks_array_check
  check (jsonb_typeof(social_networks) = 'array');

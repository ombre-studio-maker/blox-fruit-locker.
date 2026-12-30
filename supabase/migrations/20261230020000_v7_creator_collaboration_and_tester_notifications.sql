create or replace function public.bfl_notify_creator_collaboration()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_username text;
begin
  select coalesce(nullif(pp.username,''),'Un influenceur')
    into v_username
    from public.bfl_player_profiles pp
   where pp.user_id = new.creator_id;

  insert into public.bfl_notifications(user_id,kind,title,body,target_id)
  select ur.user_id,
         'creator_collaboration',
         'Nouvelle proposition de collaboration',
         coalesce(v_username,'Un influenceur') || ' propose une collaboration : ' || new.subject,
         new.id
    from public.user_roles ur
   where lower(ur.role) in ('owner','admin')
     and ur.user_id <> new.creator_id
     and not exists (
       select 1 from public.bfl_notifications n
        where n.user_id=ur.user_id
          and n.kind='creator_collaboration'
          and n.target_id=new.id
     );

  return new;
end;
$$;

revoke all on function public.bfl_notify_creator_collaboration() from public, anon, authenticated;

drop trigger if exists bfl_notify_creator_collaboration_after_insert on public.bfl_creator_collaboration_requests;
create trigger bfl_notify_creator_collaboration_after_insert
after insert on public.bfl_creator_collaboration_requests
for each row execute function public.bfl_notify_creator_collaboration();

create or replace function public.bfl_notify_tester_feedback()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
declare
  v_version text;
begin
  select r.version into v_version
    from public.bfl_early_access_releases r
   where r.id = new.release_id;

  insert into public.bfl_notifications(user_id,kind,title,body,target_id)
  select ur.user_id,
         'tester_feedback',
         'Nouveau retour de test',
         'Un testeur a envoyé un ' || coalesce(new.feedback_type,'retour') ||
           ' sur ' || coalesce(v_version,'un aperçu') || '.',
         new.id
    from public.user_roles ur
   where lower(ur.role) in ('owner','admin')
     and ur.user_id <> new.user_id
     and not exists (
       select 1 from public.bfl_notifications n
        where n.user_id=ur.user_id
          and n.kind='tester_feedback'
          and n.target_id=new.id
     );

  return new;
end;
$$;

revoke all on function public.bfl_notify_tester_feedback() from public, anon, authenticated;

drop trigger if exists bfl_notify_tester_feedback_after_insert on public.bfl_early_access_feedback;
create trigger bfl_notify_tester_feedback_after_insert
after insert on public.bfl_early_access_feedback
for each row execute function public.bfl_notify_tester_feedback();

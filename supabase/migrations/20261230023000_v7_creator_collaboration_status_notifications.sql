create or replace function public.bfl_notify_creator_collaboration_update()
returns trigger
language plpgsql
security definer
set search_path = public, pg_temp
as $$
begin
  if old.status is distinct from new.status then
    insert into public.bfl_notifications(user_id,kind,title,body,target_id)
    values (
      new.creator_id,
      'creator_collaboration_status',
      'Réponse à ta proposition de collaboration',
      case new.status
        when 'in_review' then 'Ta proposition est en cours d’examen.'
        when 'approved' then 'Ta proposition de collaboration a été acceptée.'
        when 'rejected' then 'Ta proposition de collaboration a été refusée.'
        else 'Le statut de ta proposition a été mis à jour.'
      end || case when coalesce(new.staff_note,'')<>'' then ' Message de l’équipe : '||new.staff_note else '' end,
      new.id
    );
  end if;
  return new;
end;
$$;

revoke all on function public.bfl_notify_creator_collaboration_update() from public, anon, authenticated;

drop trigger if exists bfl_notify_creator_collaboration_after_update on public.bfl_creator_collaboration_requests;
create trigger bfl_notify_creator_collaboration_after_update
after update of status, staff_note on public.bfl_creator_collaboration_requests
for each row execute function public.bfl_notify_creator_collaboration_update();

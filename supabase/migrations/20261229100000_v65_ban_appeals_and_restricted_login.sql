create table if not exists public.bfl_ban_appeals (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references auth.users(id) on delete cascade,
  archive_id uuid not null references public.bfl_account_archives(id) on delete cascade,
  message text not null check (char_length(message) between 10 and 3000),
  status text not null default 'new' check (status in ('new','in_review','approved','rejected')),
  owner_notes text not null default '',
  created_at timestamptz not null default now(),
  handled_by uuid null,
  handled_at timestamptz null
);
create index if not exists bfl_ban_appeals_created_idx on public.bfl_ban_appeals(created_at desc);
create index if not exists bfl_ban_appeals_user_idx on public.bfl_ban_appeals(user_id, created_at desc);
alter table public.bfl_ban_appeals enable row level security;
revoke all on table public.bfl_ban_appeals from anon, authenticated;

create or replace function public.bfl_get_my_ban_status()
returns jsonb language plpgsql stable security definer set search_path = public, auth as $$
declare v_uid uuid := auth.uid(); v_archive public.bfl_account_archives%rowtype; v_appeal jsonb;
begin
  if v_uid is null or exists (select 1 from public.user_roles where user_id=v_uid and role='owner') then return jsonb_build_object('banned',false); end if;
  select * into v_archive from public.bfl_account_archives where user_id=v_uid and status='archived' order by deleted_at desc limit 1;
  if not found then return jsonb_build_object('banned',false); end if;
  select jsonb_build_object('id',id,'status',status,'message',message,'owner_notes',owner_notes,'created_at',created_at) into v_appeal
  from public.bfl_ban_appeals where archive_id=v_archive.id order by created_at desc limit 1;
  return jsonb_build_object('banned',true,'reason',coalesce(v_archive.deletion_reason,''),'deleted_at',v_archive.deleted_at,'expires_at',v_archive.expires_at,'appeal',coalesce(v_appeal,'null'::jsonb));
end; $$;

create or replace function public.bfl_submit_ban_appeal(p_message text)
returns uuid language plpgsql security definer set search_path = public, auth as $$
declare v_uid uuid:=auth.uid(); v_archive public.bfl_account_archives%rowtype; v_id uuid; v_message text:=btrim(coalesce(p_message,''));
begin
  if v_uid is null then raise exception 'Connexion requise.'; end if;
  if exists(select 1 from public.user_roles where user_id=v_uid and role='owner') then raise exception 'Le compte Owner ne peut pas déposer une demande de débanissement.'; end if;
  if char_length(v_message)<10 or char_length(v_message)>3000 then raise exception 'La demande doit contenir entre 10 et 3000 caractères.'; end if;
  select * into v_archive from public.bfl_account_archives where user_id=v_uid and status='archived' order by deleted_at desc limit 1;
  if not found then raise exception 'Aucun bannissement actif trouvé pour ce compte.'; end if;
  if v_archive.expires_at<=now() then raise exception 'Le délai de demande de débanissement de 60 jours est dépassé.'; end if;
  if exists(select 1 from public.bfl_ban_appeals where archive_id=v_archive.id and status in ('new','in_review')) then raise exception 'Une demande est déjà en attente de traitement.'; end if;
  insert into public.bfl_ban_appeals(user_id,archive_id,message) values(v_uid,v_archive.id,v_message) returning id into v_id;
  return v_id;
end; $$;

create or replace function public.bfl_owner_list_ban_appeals()
returns table(id uuid,user_id uuid,archive_id uuid,username text,email text,reason text,expires_at timestamptz,message text,status text,owner_notes text,created_at timestamptz)
language plpgsql stable security definer set search_path = public, auth as $$
begin
  if not public.bfl_is_owner() then raise exception 'Owner uniquement'; end if;
  return query select a.id,a.user_id,a.archive_id,coalesce(ar.username,'Joueur'),coalesce(ar.email,''),coalesce(ar.deletion_reason,''),ar.expires_at,a.message,a.status,a.owner_notes,a.created_at
  from public.bfl_ban_appeals a left join public.bfl_account_archives ar on ar.id=a.archive_id order by a.created_at desc limit 500;
end; $$;

create or replace function public.bfl_owner_set_ban_appeal_status(p_appeal_id uuid,p_status text,p_notes text default '')
returns void language plpgsql security definer set search_path = public, auth as $$
declare v_archive_status text;
begin
  if not public.bfl_is_owner() then raise exception 'Owner uniquement'; end if;
  if lower(coalesce(p_status,'')) not in ('in_review','approved','rejected') then raise exception 'Statut invalide'; end if;
  if lower(p_status)='approved' then
    select ar.status into v_archive_status from public.bfl_ban_appeals a join public.bfl_account_archives ar on ar.id=a.archive_id where a.id=p_appeal_id;
    if v_archive_status is distinct from 'restored' then raise exception 'Le compte doit être restauré avant de valider le débanissement.'; end if;
  end if;
  update public.bfl_ban_appeals set status=lower(p_status),owner_notes=left(coalesce(p_notes,''),2000),handled_by=auth.uid(),handled_at=now() where id=p_appeal_id;
  if not found then raise exception 'Demande introuvable'; end if;
end; $$;

revoke all on function public.bfl_get_my_ban_status() from public,anon;
revoke all on function public.bfl_submit_ban_appeal(text) from public,anon;
revoke all on function public.bfl_owner_list_ban_appeals() from public,anon;
revoke all on function public.bfl_owner_set_ban_appeal_status(uuid,text,text) from public,anon;
grant execute on function public.bfl_get_my_ban_status() to authenticated;
grant execute on function public.bfl_submit_ban_appeal(text) to authenticated;
grant execute on function public.bfl_owner_list_ban_appeals() to authenticated;
grant execute on function public.bfl_owner_set_ban_appeal_status(uuid,text,text) to authenticated;

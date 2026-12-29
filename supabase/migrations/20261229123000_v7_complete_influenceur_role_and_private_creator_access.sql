-- V7: finish replacing the YouTubeur role with Influenceur and permit private staff workflows.
alter table public.user_roles drop constraint if exists user_roles_role_v16_check;
alter table public.user_roles add constraint user_roles_role_v17_check check (role = any (array['visiteur','player','influenceur','testeur','admin','owner']::text[]));
update public.user_roles set role='influenceur' where role='youtubeur';
alter table public.bfl_staff_missions drop constraint if exists bfl_staff_missions_target_role_v2_check;
alter table public.bfl_staff_missions add constraint bfl_staff_missions_target_role_v3_check check (target_role = any (array['testeur','influenceur']::text[]));
update public.bfl_staff_missions set target_role='influenceur' where target_role='youtubeur';
create or replace function public.bfl_is_influenceur() returns boolean language sql stable security definer set search_path='' as $$
 select auth.uid() is not null and public.bfl_is_account_active() and exists(select 1 from public.user_roles where user_id=auth.uid() and lower(role)='influenceur');
$$;
create or replace function public.bfl_is_youtubeur() returns boolean language sql stable security definer set search_path='' as $$ select public.bfl_is_influenceur(); $$;
create or replace function public.bfl_notify_creator_mission() returns trigger language plpgsql security definer set search_path=public,pg_temp as $$
begin
 if new.is_active and (tg_op='INSERT' or old.is_active is distinct from new.is_active) then
  insert into public.bfl_notifications(user_id,kind,title,body,target_id)
  select ur.user_id,'system','Nouvelle mission Influenceur','Une nouvelle mission de présentation est disponible.',new.id
  from public.user_roles ur where lower(ur.role)='influenceur';
 end if;
 return new;
end; $$;
create or replace function public.bfl_owner_set_user_role(p_user_id uuid,p_role text) returns void language plpgsql security definer set search_path=public,auth as $$
declare v_role text:=lower(coalesce(p_role,''));
begin
 if not public.bfl_is_permanent_owner() then raise exception 'Seul l’Owner permanent peut attribuer les rangs'; end if;
 if p_user_id is null then raise exception 'UID manquant'; end if;
 if p_user_id=auth.uid() then raise exception 'Le rôle de l’Owner actuel ne peut pas être modifié ici'; end if;
 if v_role not in ('visiteur','player','influenceur','testeur','admin','owner') then raise exception 'Rang autorisé : visiteur, player, influenceur, testeur, admin ou owner'; end if;
 if not exists(select 1 from auth.users where id=p_user_id) then raise exception 'Utilisateur introuvable'; end if;
 insert into public.user_roles(user_id,role) values(p_user_id,v_role) on conflict(user_id) do update set role=excluded.role;
 insert into public.locker_audit_log(actor_id,actor_role,action,entity_type,entity_id,details) values(auth.uid(),'owner','role_change','user',p_user_id::text,jsonb_build_object('new_role',v_role));
end; $$;
drop policy if exists bfl_creator_posts_youtubeur_insert on public.bfl_creator_posts;
create policy bfl_creator_posts_influenceur_insert on public.bfl_creator_posts for insert to authenticated with check (user_id=(select auth.uid()) and (public.bfl_is_owner() or (public.bfl_is_influenceur() and (((post_type=any(array['video','announcement'])) and status='published') or (post_type='suggestion' and status='pending')))));
drop policy if exists bfl_creator_posts_youtubeur_update on public.bfl_creator_posts;
create policy bfl_creator_posts_influenceur_update on public.bfl_creator_posts for update to authenticated using (user_id=(select auth.uid()) and (public.bfl_is_owner() or public.bfl_is_influenceur())) with check (user_id=(select auth.uid()) and (public.bfl_is_owner() or public.bfl_is_influenceur()));
drop policy if exists bfl_creator_posts_youtubeur_delete on public.bfl_creator_posts;
create policy bfl_creator_posts_influenceur_delete on public.bfl_creator_posts for delete to authenticated using (user_id=(select auth.uid()) and (public.bfl_is_owner() or public.bfl_is_influenceur()));
drop policy if exists bfl_creator_missions_creator_read on public.bfl_creator_missions;
create policy bfl_creator_missions_influenceur_read on public.bfl_creator_missions for select to authenticated using (public.bfl_is_owner() or (is_active and public.bfl_is_influenceur()));
drop policy if exists bfl_creator_profiles_owner_insert on public.bfl_creator_profiles;
create policy bfl_creator_profiles_influenceur_insert on public.bfl_creator_profiles for insert to authenticated with check (user_id=(select auth.uid()) and (public.bfl_is_influenceur() or public.bfl_is_owner()));
drop policy if exists bfl_creator_profiles_owner_update on public.bfl_creator_profiles;
create policy bfl_creator_profiles_influenceur_update on public.bfl_creator_profiles for update to authenticated using (user_id=(select auth.uid()) and (public.bfl_is_influenceur() or public.bfl_is_owner())) with check (user_id=(select auth.uid()) and (public.bfl_is_influenceur() or public.bfl_is_owner()));
drop policy if exists bfl_countdowns_read on public.bfl_countdowns;
create policy bfl_countdowns_read on public.bfl_countdowns for select to authenticated using (is_public or exists(select 1 from public.user_roles ur where ur.user_id=(select auth.uid()) and ur.role in ('owner','admin','testeur','influenceur')));

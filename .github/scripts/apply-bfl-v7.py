from pathlib import Path
import re
p=Path("index.html")
s=p.read_text(encoding="utf-8")
def once(old,new,label):
 global s
 if new in s:return
 if old not in s:raise SystemExit("Missing pattern: "+label)
 s=s.replace(old,new,1)
 print("APPLIED",label)

# Complete the new role throughout app authorization, missions, presence, labels and panel routing.
s=s.replace("'youtubeur'","'influenceur'").replace('"youtubeur"','"influenceur"')
s=s.replace("youtubeur:'Youtubeur'","influenceur:'Influenceur'").replace("youtubeur:'YouTubeur'","influenceur:'Influenceur'")
s=s.replace("YOUTUBEUR","INFLUENCEUR").replace("Panel YouTubeur","Panel Influenceur").replace("panel YouTubeur","panel Influenceur")
s=s.replace("YouTubeurs','","Influenceurs','")
s=s.replace("Rôle YouTubeur","Rôle Influenceur").replace("role YouTubeur","role Influenceur")
s=s.replace("Espace YouTubeur","Espace Influenceur")
# Keep the requested partner-program section labels mentioning YouTubeur as programme branding.
s=s.replace("Programme partenaire Influenceur","Programme partenaire YouTubeur")
s=s.replace("Missions Influenceur</h3>","Missions YouTubeur</h3>")
s=s.replace("Missions Testeur et Influenceur","Missions Testeur et Influenceur")
# Rename visible nav label without changing stable DOM ids.
s=re.sub(r'(<button[^>]*id="bflNavYouTubeur"[^>]*>)[^<]*(</button>)',r'\1🎬 Panel Influenceur\2',s,flags=re.I)

# Calendar status filter is corrected by the later idempotent replacement below.

# Creator publications: allow several social networks and save the selected set.
once('<label>Lien YouTube (obligatoire pour une vidéo)</label><input id="bflCreatorPostUrl" type="url" maxlength="500" placeholder="https://youtu.be/…">',
     '<label>Lien de la publication (obligatoire pour une vidéo)</label><input id="bflCreatorPostUrl" type="url" maxlength="500" placeholder="https://…"><label>Réseaux sociaux (sélection multiple)</label><div id="bflCreatorNetworks" class="bfl-v7-network-grid"><label><input type="checkbox" value="youtube"> YouTube</label><label><input type="checkbox" value="tiktok"> TikTok</label><label><input type="checkbox" value="instagram"> Instagram</label><label><input type="checkbox" value="x"> X</label><label><input type="checkbox" value="facebook"> Facebook</label><label><input type="checkbox" value="twitch"> Twitch</label><label><input type="checkbox" value="discord"> Discord</label><label><input type="checkbox" value="reddit"> Reddit</label></div>',
     "multi-network publication selector")
once("const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue});",
     "const social_networks=[...$('bflCreatorNetworks').querySelectorAll('input:checked')].map(x=>x.value);const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue,social_networks});",
     "save multi-network publication")
s=s.replace("select('id,post_type,title,body,url,status,created_at')","select('id,post_type,title,body,url,status,social_networks,created_at')")
s=s.replace("postLabels[post.post_type]+' · '+(post.status==='published'?'Publié':post.status==='pending'?'En attente':'Refusé')+' · '+new Date(post.created_at).toLocaleString('fr-FR')",
"postLabels[post.post_type]+' · '+(post.status==='published'?'Publié':post.status==='pending'?'En attente':'Refusé')+' · '+(Array.isArray(post.social_networks)?post.social_networks.join(', '):'')+' · '+new Date(post.created_at).toLocaleString('fr-FR')")

# Expand achievements while retaining the existing progress calculation and unlock behavior.
once("{name:'Architecte',desc:'Enregistre 3 builds sur cet appareil.',value:builds,target:3}];",
"{name:'Architecte',desc:'Enregistre 3 builds sur cet appareil.',value:builds,target:3},{name:'Collection complète',desc:'Suis 100 éléments dans ta collection.',value:total,target:100},{name:'Passion fruits',desc:'Suis 50 fruits.',value:fruitCount,target:50},{name:'Spécialiste des skins',desc:'Suis 25 skins.',value:skinCount,target:25},{name:'Équipementier',desc:'Suis 25 équipements.',value:equipment,target:25},{name:'Créateur de builds',desc:'Enregistre 10 builds.',value:builds,target:10}];",
"additional achievements")
once("c.innerHTML='<h3>🎖️ Mes succès</h3><p>",
"c.innerHTML='<details class=\"bfl-owner-block\" open><summary style=\"cursor:pointer;font-weight:800\">🎖️ Mes succès</summary><h3>🎖️ Mes succès</h3><p>",
"collapsible achievements start")
once("}).join('')+'</div>';\n}\nfunction bflAssistantView",
"}).join('')+'</div></details>';\n}\nfunction bflAssistantView",
"collapsible achievements end")

# Independent collapsibles for every Creator/Influenceur section.
const_helper=r"""
 function bflV7MakeSectionsCollapsible(host,openFirst=false){
  if(!host)return;
  [...host.children].forEach((node,index)=>{
   if(node.tagName==='DETAILS'||node.dataset.v7Collapsible==='1')return;
   const heading=node.querySelector(':scope > h4,:scope > h3');
   if(!heading&&node.tagName!=='SECTION')return;
   const label=heading?.textContent?.trim()||'Section';
   if(heading)heading.remove();
   const details=document.createElement('details');details.className='bfl-owner-block bfl-v7-collapsible';details.open=openFirst&&index===0;
   const summary=document.createElement('summary');summary.textContent=label;summary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';
   details.append(summary,...node.childNodes);node.replaceWith(details);
  });
 }
 function bflV7MakeNamedPanels(host){
  if(!host)return;
  const labels=['Mon profil partenaire','Mes missions','Mes récompenses','Historique de mes présentations','Mes publications','Missions YouTubeur'];
  host.querySelectorAll('.bfl-owner-block').forEach(node=>{
   if(node.closest('details'))return;
   const h=node.querySelector(':scope > h4,:scope > h3');if(!h)return;
   const d=document.createElement('details');d.className='bfl-owner-block bfl-v7-collapsible';
   const summary=document.createElement('summary');summary.textContent=h.textContent;summary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';h.remove();
   d.append(summary,...node.childNodes);node.replaceWith(d);
  });
  labels.forEach(label=>{const node=[...host.querySelectorAll('details')].find(x=>x.querySelector(':scope > summary')?.textContent===label);if(node)node.open=false;});
 }
"""
once("async function openPanel(which){",const_helper+"\n async function openPanel(which){","collapsible panel helpers")
# Hook collapsibles into actual successful panel render, after all sections have been appended.
once("   target.hidden=false;\n  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);",
     "   if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');\n   if(which==='influenceur')bflV7MakeNamedPanels(target);\n   target.hidden=false;\n  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);",
     "apply collapsibles to staff panels")

# Named countdown manager is Owner-only and uses the V7 table.
countdown=r"""
 async function bflV7CountdownManager(target){
  if(!target||role!=='owner'||target.querySelector('#bflV7CountdownManager'))return;
  const section=document.createElement('details');section.id='bflV7CountdownManager';section.className='bfl-owner-block bfl-v7-collapsible';section.open=true;
  section.innerHTML='<summary style="cursor:pointer;font-weight:800;color:#f3bd55">⏳ Gestion des comptes à rebours</summary><p>Plusieurs comptes à rebours nommés, indépendants du compte à rebours principal.</p><label>Nom</label><input id="bflV7CountdownTitle" maxlength="100"><label>Description</label><textarea id="bflV7CountdownDescription" maxlength="1000" rows="2"></textarea><label>Date et heure cible</label><input id="bflV7CountdownTarget" type="datetime-local"><label><input id="bflV7CountdownPublic" type="checkbox"> Visible par tous les joueurs</label><button type="button" class="primary" id="bflV7CountdownSave">Ajouter</button><p id="bflV7CountdownFeedback" aria-live="polite"></p><div id="bflV7CountdownList">Chargement…</div>';
  target.append(section);const q=id=>section.querySelector('#'+id);let editing=null;
  const load=async()=>{const h=q('bflV7CountdownList');h.textContent='Chargement…';const {data,error}=await sb.from('bfl_countdowns').select('id,title,description,target_at,is_public').order('target_at');if(error){h.textContent='Erreur : '+error.message;return;}h.replaceChildren();if(!data?.length){h.textContent='Aucun compte à rebours.';return;}for(const row of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=row.title;const date=document.createElement('p');date.textContent=new Date(row.target_at).toLocaleString('fr-FR')+' · '+(row.is_public?'Public':'Staff');const edit=document.createElement('button');edit.textContent='Modifier';edit.onclick=()=>{editing=row.id;q('bflV7CountdownTitle').value=row.title;q('bflV7CountdownDescription').value=row.description||'';const d=new Date(row.target_at);q('bflV7CountdownTarget').value=new Date(d-d.getTimezoneOffset()*60000).toISOString().slice(0,16);q('bflV7CountdownPublic').checked=row.is_public;q('bflV7CountdownSave').textContent='Enregistrer';};const del=document.createElement('button');del.textContent='Supprimer';del.onclick=async()=>{if(!confirm('Supprimer ce compte à rebours ?'))return;const {error}=await sb.from('bfl_countdowns').delete().eq('id',row.id);if(error){q('bflV7CountdownFeedback').textContent=error.message;return;}await load();};card.append(title,date,edit,del);h.append(card);}};
  q('bflV7CountdownSave').onclick=async()=>{const title=q('bflV7CountdownTitle').value.trim(),v=q('bflV7CountdownTarget').value;if(title.length<2||!v){q('bflV7CountdownFeedback').textContent='Nom et date obligatoires.';return;}const payload={title,description:q('bflV7CountdownDescription').value.trim(),target_at:new Date(v).toISOString(),is_public:q('bflV7CountdownPublic').checked,updated_by:uid()};const res=editing?await sb.from('bfl_countdowns').update(payload).eq('id',editing):await sb.from('bfl_countdowns').insert({...payload,created_by:uid()});if(res.error){q('bflV7CountdownFeedback').textContent=res.error.message;return;}q('bflV7CountdownFeedback').textContent='Enregistré.';editing=null;q('bflV7CountdownTitle').value='';q('bflV7CountdownDescription').value='';q('bflV7CountdownTarget').value='';q('bflV7CountdownPublic').checked=false;q('bflV7CountdownSave').textContent='Ajouter';await load();};await load();
 }
 async function bflV7DisplayCountdowns(host){
  if(!host||host.querySelector('#bflV7CountdownDisplay'))return;
  const {data,error}=await sb.from('bfl_countdowns').select('id,title,description,target_at').order('target_at').limit(100);
  if(error||!data?.length)return;const d=document.createElement('details');d.id='bflV7CountdownDisplay';d.className='bfl-owner-block';d.open=true;const sum=document.createElement('summary');sum.textContent='⏳ Comptes à rebours';sum.style.cursor='pointer';d.append(sum);const list=document.createElement('div');list.style.display='grid';list.style.gap='8px';d.append(list);
  data.forEach(row=>{const card=document.createElement('article');card.className='bfl-social-row';const name=document.createElement('strong');name.textContent=row.title;const desc=document.createElement('p');desc.textContent=row.description||'';const timer=document.createElement('strong');timer.dataset.target=row.target_at;card.append(name,desc,timer);list.append(card);});
  const tick=()=>list.querySelectorAll('[data-target]').forEach(el=>{const ms=new Date(el.dataset.target)-Date.now();if(ms<=0){el.textContent='Terminé';return;}el.textContent=Math.floor(ms/86400000)+' j '+Math.floor(ms/3600000)%24+' h '+Math.floor(ms/60000)%60+' min '+Math.floor(ms/1000)%60+' s';});tick();const id=setInterval(tick,1000);d._timerId=id;host.append(d);
 }
"""
once("async function openPanel(which){",countdown+"\n async function openPanel(which){","countdown functions")
once("   if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');",
     "   if(which==='owner')await bflV7CountdownManager(target);\n   if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');",
     "add countdown manager to Owner")
once(" const host=c.querySelector('#bflEventsPublicList');const {data,error}=await sb.from('bfl_events')",
     " const host=c.querySelector('#bflEventsPublicList');await bflV7DisplayCountdowns(c);const {data,error}=await sb.from('bfl_events')",
     "display public named countdowns")
# Correct the owner event editor so events are shown and enforce a clear count in the UI.
once("const rows=(data||[]).filter(r=>['new','in_review'].includes(String(r.status||'').toLowerCase()));",
     "const rows=data||[];",
     "remove erroneous event status filter")

# More achievements and social network styling.
once("</style>","</style>\n<style>.bfl-v7-collapsible{padding:14px!important}.bfl-v7-collapsible>summary{list-style:none}.bfl-v7-collapsible>summary::-webkit-details-marker{display:none}.bfl-v7-network-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:7px;margin:8px 0 14px}.bfl-v7-network-grid label{display:flex!important;align-items:center;gap:7px;padding:8px;border:1px solid #34465d;border-radius:9px}.bfl-v7-network-grid input{width:auto!important}</style>","V7 styling")

# Final V7 account layout, rewards and private staff access.
# Re-run on the latest main commit so all validated changes are applied after migration commits.
s=s.replace("youtubeur:'🎬 Panel Influenceur'","influenceur:'🎬 Panel Influenceur'")
s=s.replace("(released&&role==='testeur')","role==='testeur'")
s=s.replace("(released&&role==='influenceur')","role==='influenceur'")
s=s.replace("V6.5 — VERSION PRIVÉE","Version privée — V6.5")
s=s.replace("Profil joueur et confidentialité","Profil joueur et fonctionnalités")
s=s.replace("v6Access=released||owner;","v6Access=released||owner||role==='testeur'||role==='influenceur';")
# The account's sign-in, identity, password and cloud-save blocks share one collapsible group.
once("const area=$id('bflAuthArea');if(!area)return;",
     "const area=$id('bflAuthArea');if(!area)return;let bflV7AccountDetails=null;",
     "declare common account details wrapper")
once("$id('bflChangePassword').onclick=async()=>",
     "bflV7AccountDetails=document.createElement('details');bflV7AccountDetails.className='bflCloudSection bfl-v7-collapsible';bflV7AccountDetails.open=true;const accountSummary=document.createElement('summary');accountSummary.textContent='Mon compte';accountSummary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';bflV7AccountDetails.append(accountSummary);[...area.children].forEach(node=>bflV7AccountDetails.append(node));area.append(bflV7AccountDetails);\n   $id('bflChangePassword').onclick=async()=>",
     "group account identity password and cloud save")
once("area.append(accountProfileBlock);",
     "const profileDetails=document.createElement('details');profileDetails.className='bflCloudSection bfl-v7-collapsible';const profileSummary=document.createElement('summary');profileSummary.textContent='Profil joueur et fonctionnalités';profileSummary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';profileDetails.append(profileSummary,accountProfileBlock);area.append(profileDetails);",
     "make player profile its own category")
once("area.append(accountDeleteBlock);",
     "if(bflV7AccountDetails)bflV7AccountDetails.append(accountDeleteBlock);else area.append(accountDeleteBlock);",
     "place account deletion in Mon compte")
# Remove the duplicate top-level version category while leaving the journal source/settings untouched.
s=s.replace("  area.append(accountVersionBlock);","  // Version journal data remains preserved in settings; the old category is no longer displayed.")
once("area.append(accountFeedbackBlock);",
     "const feedbackDetails=document.createElement('details');feedbackDetails.className='bflCloudSection bfl-v7-collapsible';const feedbackSummary=document.createElement('summary');feedbackSummary.textContent='Retours et signalements';feedbackSummary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';feedbackDetails.append(feedbackSummary,accountFeedbackBlock);area.append(feedbackDetails);",
     "keep feedback and reports in their own category")

rewards = r'''
 async function bflV7OwnerRewards(target){
  if(!target||role!=='owner'||target.querySelector('#bflV7OwnerRewards'))return;
  const section=document.createElement('details');section.id='bflV7OwnerRewards';section.className='bfl-owner-block bfl-v7-collapsible';section.open=false;
  section.innerHTML='<summary style="cursor:pointer;font-weight:800;color:#f3bd55">🏅 Récompenses testeurs</summary><p>Attribue une récompense à un compte Testeur.</p><label>Compte testeur</label><select id="bflV7RewardUser"><option value="">Chargement…</option></select><label>Récompense</label><input id="bflV7RewardTitle" maxlength="120" placeholder="Nom de la récompense"><label>Description</label><textarea id="bflV7RewardDescription" maxlength="2000" rows="3"></textarea><button type="button" class="primary" id="bflV7RewardSave">Attribuer la récompense</button><p id="bflV7RewardFeedback" aria-live="polite"></p><div id="bflV7RewardHistory">Chargement…</div>';
  target.append(section);const q=id=>section.querySelector('#'+id);
  const {data:users,error}=await sb.from('user_roles').select('user_id').eq('role','testeur');
  if(error){q('bflV7RewardUser').innerHTML='<option value="">Liste indisponible</option>';q('bflV7RewardFeedback').textContent=error.message;return;}
  const ids=(users||[]).map(x=>x.user_id);const profiles=ids.length?await sb.from('bfl_player_profiles').select('user_id,username').in('user_id',ids):{data:[],error:null};
  q('bflV7RewardUser').replaceChildren();(profiles.data||[]).forEach(p=>{const option=document.createElement('option');option.value=p.user_id;option.textContent=p.username||p.user_id;q('bflV7RewardUser').append(option);});
  if(!ids.length)q('bflV7RewardUser').innerHTML='<option value="">Aucun compte Testeur</option>';
  const load=async()=>{const h=q('bflV7RewardHistory');const {data,error}=await sb.from('bfl_staff_rewards').select('id,user_id,title,description,created_at').eq('target_role','testeur').order('created_at',{ascending:false}).limit(100);if(error){h.textContent='Historique indisponible : '+error.message;return;}h.replaceChildren();if(!data?.length){h.textContent='Aucune récompense attribuée.';return;}for(const row of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=row.title;const desc=document.createElement('p');desc.textContent=row.description||'';const meta=document.createElement('small');meta.textContent='Compte : '+row.user_id+' · '+new Date(row.created_at).toLocaleString('fr-FR');card.append(title,desc,meta);h.append(card);}};
  q('bflV7RewardSave').onclick=async()=>{const user_id=q('bflV7RewardUser').value,title=q('bflV7RewardTitle').value.trim(),description=q('bflV7RewardDescription').value.trim();if(!user_id||title.length<2){q('bflV7RewardFeedback').textContent='Choisis un compte et saisis un nom de récompense.';return;}const button=q('bflV7RewardSave');button.disabled=true;const {error}=await sb.from('bfl_staff_rewards').insert({user_id,target_role:'testeur',title,description,created_by:uid()});button.disabled=false;if(error){q('bflV7RewardFeedback').textContent='Attribution impossible : '+error.message;return;}q('bflV7RewardFeedback').textContent='Récompense attribuée.';q('bflV7RewardTitle').value='';q('bflV7RewardDescription').value='';await load();};await load();
 }
 async function bflV7TesterRewards(target){
  if(!target||role!=='testeur'||target.querySelector('#bflV7TesterRewards'))return;
  const section=document.createElement('details');section.id='bflV7TesterRewards';section.className='bfl-owner-block bfl-v7-collapsible';section.open=false;
  section.innerHTML='<summary style="cursor:pointer;font-weight:800;color:#f3bd55">🏅 Mes récompenses</summary><div id="bflV7TesterRewardList">Chargement…</div>';target.append(section);
  const host=section.querySelector('#bflV7TesterRewardList');const {data,error}=await sb.from('bfl_staff_rewards').select('title,description,created_at').eq('user_id',uid()).eq('target_role','testeur').order('created_at',{ascending:false});
  if(error){host.textContent='Récompenses indisponibles : '+error.message;return;}if(!data?.length){host.textContent='Aucune récompense attribuée pour le moment.';return;}
  for(const row of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=row.title;const desc=document.createElement('p');desc.textContent=row.description||'';const date=document.createElement('small');date.textContent=new Date(row.created_at).toLocaleString('fr-FR');card.append(title,desc,date);host.append(card);}
 }
 function bflV7WrapCatalog(catalog){
  if(!catalog||catalog.querySelector('#bflV7CatalogShared'))return;
  const children=[...catalog.children];if(!children.length)return;
  const wrapper=document.createElement('details');wrapper.id='bflV7CatalogShared';wrapper.className='bfl-owner-block bfl-v7-collapsible';wrapper.open=false;
  const summary=document.createElement('summary');summary.textContent='Catalogue partagé';summary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';wrapper.append(summary);
  children.forEach((node,index)=>{const title=node.querySelector('h3,h4,strong')?.textContent?.trim()||'Catégorie '+(index+1);const d=document.createElement('details');d.className='bfl-owner-block';const h=document.createElement('summary');h.textContent=title;h.style.cursor='pointer';d.append(h,node);wrapper.append(d);});
  catalog.append(wrapper);
 }
'''
once("async function openPanel(which){", rewards+"\n async function openPanel(which){", "add Owner tester rewards and shared catalog panels")
once("   if(which==='owner')await bflV7CountdownManager(target);",
     "   if(which==='owner'){await bflV7CountdownManager(target);await bflV7OwnerRewards(target);}\n   if(which==='tester')await bflV7TesterRewards(target);",
     "wire Owner and Tester rewards")
once("if(catalog){catalog.hidden=false;if(typeof window.BFL_RENDER_CATALOG==='function')await window.BFL_RENDER_CATALOG();}",
     "if(catalog){catalog.hidden=false;if(typeof window.BFL_RENDER_CATALOG==='function')await window.BFL_RENDER_CATALOG();bflV7WrapCatalog(catalog);}",
     "wrap shared catalog and each category")
s=s.replace("titles={owner:'👑 Owner Panel',admin:'🛡️ Admin Panel',tester:'🧪 Panel Testeur',youtubeur:'🎬 Panel Influenceur'}",
            "titles={owner:'👑 Owner Panel',admin:'🛡️ Admin Panel',tester:'🧪 Panel Testeur',influenceur:'🎬 Panel Influenceur'}")
s=s.replace("(released&&role==='testeur')","role==='testeur'").replace("(released&&role==='influenceur')","role==='influenceur'")
s=s.replace("V6.5 — VERSION PRIVÉE","Version privée — V6.5")
s=s.replace("Profil joueur et confidentialité","Profil joueur et fonctionnalités")
# For signed-out accounts, wrap the login card in the same first category.
once("  const accountProfileBlock=document.createElement('section');",
     "  if(!currentSession&&area.firstElementChild&&!area.querySelector(':scope > details[data-bfl-account]')){const d=document.createElement('details');d.dataset.bflAccount='1';d.className='bflCloudSection bfl-v7-collapsible';const h=document.createElement('summary');h.textContent='Mon compte';h.style.cursor='pointer';d.append(h);area.insertBefore(d,area.firstElementChild);d.append(area.children[1]);}\n  const accountProfileBlock=document.createElement('section');",
     "wrap signed-out login under Mon compte")

# Make the Influenceur programme heading independently collapsible.
once("  c.innerHTML=html;\n  if(isCreator){",
     "  c.innerHTML=html;\n  const programmeTitle=c.querySelector(':scope > h3');if(programmeTitle&&programmeTitle.textContent.includes('Programme partenaire')){const programme=document.createElement('details');programme.className='bfl-owner-block bfl-v7-collapsible';programme.open=true;const summary=document.createElement('summary');summary.textContent='Programme partenaire YouTubeur';summary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';programme.append(summary);const description=programmeTitle.nextElementSibling,stats=description?.nextElementSibling;if(description)programme.append(description);if(stats)programme.append(stats);programmeTitle.replaceWith(programme);}\n  if(isCreator){",
     "make Programme partenaire YouTubeur collapsible")

# Individual event cards can be expanded without opening every event.
s.replace(r"""return '<article class="bfl-social-row"><div class="bfl-social-muted">'+esc(labels[e.event_type]||'Événement')+' · '+status+'</div><strong>'+esc(e.title)+'</strong><p>'+esc(e.description||'')+'</p><div>'+start.toLocaleString('fr-FR')""",
          r"""return '<details class="bfl-social-row"><summary><strong>'+esc(e.title)+'</strong></summary><div class="bfl-social-muted">'+esc(labels[e.event_type]||'Événement')+' · '+status+'</div><p>'+esc(e.description||'')+'</p><div>'+start.toLocaleString('fr-FR')""")
s=s.replace(r"""(link?'<p><a href="'+esc(link)+'" target="_blank" rel="noopener noreferrer">En savoir plus</a></p>':'')+'</article>';""",
            r"""(link?'<p><a href="'+esc(link)+'" target="_blank" rel="noopener noreferrer">En savoir plus</a></p>':'')+'</details>';""")
s=s.replace(r"""rows.map(e=>'<article class="bfl-social-row"><strong>'+esc(e.title)+'</strong><div class="bfl-social-muted">""",
            r"""rows.map(e=>'<details class="bfl-social-row"><summary><strong>'+esc(e.title)+'</strong></summary><div class="bfl-social-muted">""")
s=s.replace(r"""data-event-delete="'+esc(e.id)+'">Supprimer</button></article>').join('')""",
            r"""data-event-delete="'+esc(e.id)+'">Supprimer</button></details>').join('')""")
s=s.replace("host.innerHTML=rows.length?rows.map(e=>",
            "host.innerHTML='<p class=\"bfl-social-muted\">'+rows.filter(e=>new Date(e.starts_at)>new Date()).length+' / 30 événements futurs</p>'+(rows.length?rows.map(e=>")
s=s.replace(r""":'<p class="bfl-social-muted">Aucun événement enregistré.</p>';host.querySelectorAll('[data-event-edit]')""",
            r""":'<p class="bfl-social-muted">Aucun événement enregistré.</p>');host.querySelectorAll('[data-event-edit]')""")
# Avoid rendering the same Owner calendar editor twice.
s=s.replace("target.prepend(v6Status);await bflRenderEventManager(target);","target.prepend(v6Status);")

s=s.replace('<label>Fin (facultative)</label><input id="bflEventEnd" type="datetime-local">','<label>Fin</label><input id="bflEventEnd" type="datetime-local" required>')
s=s.replace("if(!title||!start){$e('bflEventFeedback').textContent='Le titre et la date de début sont obligatoires.';return;}","if(!title||!start||!end){$e('bflEventFeedback').textContent='Le titre, la date de début et la date de fin sont obligatoires.';return;}")

s=s.replace("if(!host||host.querySelector('#bflV7CountdownDisplay'))return;",
"if(!host)return;const existing=host.querySelector('#bflV7CountdownDisplay');if(existing){if(existing._timerId)clearInterval(existing._timerId);existing.remove();}")
s=s.replace("countdown.insertAdjacentElement('afterend',collapseButton);applyCountdownCollapse();",
"countdown.insertAdjacentElement('afterend',collapseButton);bflV7DisplayCountdowns(countdown);applyCountdownCollapse();")
s=s.replace("bflRefreshReleaseAccess();bflApplyCategoryDefinitions();window.BFL_REFRESH_HEADER?.();",
"bflRefreshReleaseAccess();bflV7DisplayCountdowns($('bflNextUpdateCountdown'));bflApplyCategoryDefinitions();window.BFL_REFRESH_HEADER?.();")


s=s.replace("""return '<article class="bfl-social-row"><div class="bfl-social-muted">'""",
            """return '<details class="bfl-social-row"><summary><strong>'+esc(e.title)+'</strong></summary><div class="bfl-social-muted">'""")
s=s.replace("""+'</div><strong>'+esc(e.title)+'</strong><p>'""",
            """+'</div><p>'""")
s=s.replace("""if(!host||host.querySelector('#bflV7CountdownDisplay'))return;""",
            """if(!host)return;const existing=host.querySelector('#bflV7CountdownDisplay');if(existing){if(existing._timerId)clearInterval(existing._timerId);existing.remove();}""")


s=s.replace("""return '<article class="bfl-social-row"><div class="bfl-social-muted">'""",
            """return '<details class="bfl-social-row"><summary><strong>'+esc(e.title)+'</strong></summary><div class="bfl-social-muted">'""")
s=s.replace("""+'</div><strong>'+esc(e.title)+'</strong><p>'""",
            """+'</div><p>'""")

p.write_text(s,encoding="utf-8")
print("BFL_V7_PATCH_OK")

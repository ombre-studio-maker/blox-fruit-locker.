from pathlib import Path
import re
p=Path("index.html")
s=p.read_text(encoding="utf-8")
changes=[]

def replace_once(old,new,label):
 global s
 if new in s:
  changes.append(label+": already present")
 elif old in s:
  s=s.replace(old,new,1);changes.append(label+": applied")
 else:
  raise SystemExit("Required source pattern missing: "+label)

# Complete the database-backed role migration while preserving historical YouTubeur wording in programme names.
s=s.replace("'youtubeur'","'influenceur'")
s=s.replace("youtubeur:'Youtubeur'","influenceur:'Influenceur'")
s=s.replace("youtubeur:'YouTubeur'","influenceur:'Influenceur'")
s=s.replace("which==='youtubeur'","which==='influenceur'")
s=s.replace("which==='influenceur'?'bflYouTubeurArea'","which==='influenceur'?'bflYouTubeurArea'")
s=s.replace("openPanel('youtubeur')","openPanel('influenceur')")
s=s.replace("bflRenderStaffMissions('youtubeur'","bflRenderStaffMissions('influenceur'")
s=s.replace("Panel YouTubeur","Panel Influenceur")
s=s.replace("Chargement du panel YouTubeur","Chargement du panel Influenceur")
s=s.replace("role==='youtubeur'","role==='influenceur'")
s=s.replace("['admin','owner','testeur','youtubeur']","['admin','owner','testeur','influenceur']")
s=s.replace("youtubeur:'YouTubeur'","influenceur:'Influenceur'")
# Role mission target is now Influenceur; the programme partner categories retain their existing requested names.
s=s.replace("Cet espace est réservé aux YouTubeurs et à l’équipe autorisée.","Cet espace est réservé aux Influenceurs et à l’équipe autorisée.")

# The calendar manager previously filtered events using ban-appeal statuses, hiding every real event.
replace_once("const rows=(data||[]).filter(r=>['new','in_review'].includes(String(r.status||'').toLowerCase()));host.innerHTML=rows.length?rows.map(e=>",
             "const rows=data||[];host.innerHTML=rows.length?rows.map(e=>",
             "restore all calendar events in Owner calendar manager")

# Add multi-select social network choices and persist them in the existing creator publication record.
replace_once("<label>Lien YouTube (obligatoire pour une vidéo)</label><input id=\"bflCreatorPostUrl\" type=\"url\" maxlength=\"500\" placeholder=\"https://youtu.be/…\"><button class=\"primary\" id=\"bflCreatorPublish\">Publier</button>",
             "<label>Lien de la publication (obligatoire pour une vidéo)</label><input id=\"bflCreatorPostUrl\" type=\"url\" maxlength=\"500\" placeholder=\"https://…\"><label>Réseaux sociaux (sélection multiple)</label><div id=\"bflCreatorNetworks\" class=\"bfl-v7-network-grid\"><label><input type=\"checkbox\" value=\"youtube\"> YouTube</label><label><input type=\"checkbox\" value=\"tiktok\"> TikTok</label><label><input type=\"checkbox\" value=\"instagram\"> Instagram</label><label><input type=\"checkbox\" value=\"x\"> X</label><label><input type=\"checkbox\" value=\"facebook\"> Facebook</label><label><input type=\"checkbox\" value=\"twitch\"> Twitch</label><label><input type=\"checkbox\" value=\"discord\"> Discord</label><label><input type=\"checkbox\" value=\"reddit\"> Reddit</label></div><button class=\"primary\" id=\"bflCreatorPublish\">Publier</button>",
             "add multi-select social network choices")
replace_once("const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue});",
             "const social_networks=[...$('bflCreatorNetworks').querySelectorAll('input:checked')].map(x=>x.value);const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue,social_networks});",
             "save selected social networks with creator publication")
replace_once("postLabels[post.post_type]+' · '+(post.status==='published'?'Publié':post.status==='pending'?'En attente':'Refusé')+' · '+new Date(post.created_at).toLocaleString('fr-FR')",
             "postLabels[post.post_type]+' · '+(post.status==='published'?'Publié':post.status==='pending'?'En attente':'Refusé')+' · '+(Array.isArray(post.social_networks)?post.social_networks.join(', '):'')+' · '+new Date(post.created_at).toLocaleString('fr-FR')",
             "show selected networks on creator posts")

# Add a larger achievement set and turn the achievements view into a collapsible panel.
replace_once("{name:'Architecte',desc:'Enregistre 3 builds sur cet appareil.',value:builds,target:3}];",
             "{name:'Architecte',desc:'Enregistre 3 builds sur cet appareil.',value:builds,target:3},{name:'Collection complète',desc:'Suis 100 éléments dans ta collection.',value:total,target:100},{name:'Passion fruits',desc:'Suis 50 fruits.',value:fruitCount,target:50},{name:'Spécialiste des skins',desc:'Suis 25 skins.',value:skinCount,target:25},{name:'Équipementier',desc:'Suis 25 équipements.',value:equipment,target:25},{name:'Créateur de builds',desc:'Enregistre 10 builds.',value:builds,target:10}];",
             "add more achievements")
replace_once("c.innerHTML='<h3>🎖️ Mes succès</h3><div class=\"bfl-social-grid\">'+achievements.map",
             "c.innerHTML='<details class=\"bfl-owner-block\" open><summary style=\"cursor:pointer;font-weight:800\">🎖️ Mes succès</summary><div class=\"bfl-social-grid\">'+achievements.map",
             "make achievements collapsible")
replace_once("+'</div>';}\nasync function blocksView",
             "+'</div></details>';}\nasync function blocksView",
             "close achievements collapsible")

# Add the Owner's named countdown manager and reusable role-panel collapsing.
helper=r'''
 function bflV7CollapseBlocks(target,openFirst=false){
  if(!target)return;
  [...target.querySelectorAll(':scope > .bfl-owner-block')].forEach((block,index)=>{
   if(block.closest('details'))return;
   const heading=block.querySelector(':scope > h4,:scope > h3');
   if(!heading)return;
   const details=document.createElement('details');details.className='bfl-owner-block bfl-v7-collapsible';details.open=openFirst&&index===0;
   const summary=document.createElement('summary');summary.textContent=heading.textContent;summary.style.cssText='cursor:pointer;font-weight:800;color:#f3bd55';
   heading.remove();details.append(summary,...block.childNodes);block.replaceWith(details);
  });
 }
 async function bflV7CountdownManager(target){
  if(!target||role!=='owner'||target.querySelector('#bflV7CountdownManager'))return;
  const section=document.createElement('details');section.id='bflV7CountdownManager';section.className='bfl-owner-block bfl-v7-collapsible';section.open=true;
  section.innerHTML='<summary style="cursor:pointer;font-weight:800;color:#f3bd55">⏳ Gestion des comptes à rebours</summary><p>Crée plusieurs comptes à rebours nommés. Chaque compte à rebours reste indépendant.</p><label>Nom</label><input id="bflV7CountdownTitle" maxlength="100" placeholder="Nom du compte à rebours"><label>Description</label><textarea id="bflV7CountdownDescription" maxlength="1000" rows="2"></textarea><label>Date et heure cible</label><input id="bflV7CountdownTarget" type="datetime-local"><label><input id="bflV7CountdownPublic" type="checkbox"> Visible par tous les joueurs</label><button type="button" class="primary" id="bflV7CountdownSave">Ajouter le compte à rebours</button><p id="bflV7CountdownFeedback" aria-live="polite"></p><div id="bflV7CountdownList">Chargement…</div>';
  target.append(section);
  const q=id=>section.querySelector('#'+id);let editing=null;
  const reset=()=>{editing=null;q('bflV7CountdownTitle').value='';q('bflV7CountdownDescription').value='';q('bflV7CountdownTarget').value='';q('bflV7CountdownPublic').checked=false;q('bflV7CountdownSave').textContent='Ajouter le compte à rebours';};
  const load=async()=>{const host=q('bflV7CountdownList');host.textContent='Chargement…';const {data,error}=await sb.from('bfl_countdowns').select('id,title,description,target_at,is_public').order('target_at',{ascending:true});if(error){host.textContent='Chargement impossible : '+error.message;return;}host.replaceChildren();if(!data?.length){host.textContent='Aucun compte à rebours enregistré.';return;}for(const row of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=row.title;const desc=document.createElement('p');desc.textContent=row.description||'';const date=document.createElement('p');date.textContent=new Date(row.target_at).toLocaleString('fr-FR')+' · '+(row.is_public?'Public':'Staff');const edit=document.createElement('button');edit.textContent='Modifier';edit.onclick=()=>{editing=row.id;q('bflV7CountdownTitle').value=row.title;q('bflV7CountdownDescription').value=row.description||'';const d=new Date(row.target_at);q('bflV7CountdownTarget').value=new Date(d-d.getTimezoneOffset()*60000).toISOString().slice(0,16);q('bflV7CountdownPublic').checked=!!row.is_public;q('bflV7CountdownSave').textContent='Enregistrer les modifications';};const del=document.createElement('button');del.textContent='Supprimer';del.onclick=async()=>{if(!confirm('Supprimer ce compte à rebours ?'))return;del.disabled=true;const {error}=await sb.from('bfl_countdowns').delete().eq('id',row.id);if(error){q('bflV7CountdownFeedback').textContent='Suppression impossible : '+error.message;del.disabled=false;return;}await load();};card.append(title,desc,date,edit,del);host.append(card);}};
  q('bflV7CountdownSave').onclick=async()=>{const title=q('bflV7CountdownTitle').value.trim(),targetAt=q('bflV7CountdownTarget').value,feedback=q('bflV7CountdownFeedback');if(title.length<2||!targetAt){feedback.textContent='Saisis un nom et une date cible.';return;}const payload={title,description:q('bflV7CountdownDescription').value.trim(),target_at:new Date(targetAt).toISOString(),is_public:q('bflV7CountdownPublic').checked,updated_by:uid()};q('bflV7CountdownSave').disabled=true;const result=editing?await sb.from('bfl_countdowns').update(payload).eq('id',editing):await sb.from('bfl_countdowns').insert({...payload,created_by:uid()});q('bflV7CountdownSave').disabled=false;if(result.error){feedback.textContent='Enregistrement impossible : '+result.error.message;return;}feedback.textContent='Compte à rebours enregistré.';reset();await load();};
  await load();
 }
 async function bflV7RenderCountdowns(target){
  if(!target||target.querySelector('#bflV7CountdownDisplay'))return;
  const {data,error}=await sb.from('bfl_countdowns').select('id,title,description,target_at').order('target_at',{ascending:true}).limit(100);
  if(error||!data?.length)return;
  const wrap=document.createElement('details');wrap.id='bflV7CountdownDisplay';wrap.className='bfl-owner-block';wrap.open=true;
  const summary=document.createElement('summary');summary.textContent='⏳ Comptes à rebours';summary.style.cursor='pointer';wrap.append(summary);
  const host=document.createElement('div');host.style.display='grid';host.style.gap='10px';wrap.append(host);
  data.forEach(item=>{const card=document.createElement('article');card.className='bfl-social-row';const name=document.createElement('strong');name.textContent=item.title;const desc=document.createElement('p');desc.textContent=item.description||'';const timer=document.createElement('strong');timer.dataset.target=item.target_at;card.append(name,desc,timer);host.append(card);});
  const tick=()=>host.querySelectorAll('[data-target]').forEach(el=>{const ms=new Date(el.dataset.target).getTime()-Date.now();if(ms<=0){el.textContent='Terminé';return;}const d=Math.floor(ms/86400000),h=Math.floor(ms/3600000)%24,m=Math.floor(ms/60000)%60,sec=Math.floor(ms/1000)%60;el.textContent=(d?d+' j ':'')+h+' h '+m+' min '+sec+' s';});
  tick();const timer=setInterval(tick,1000);wrap.addEventListener('toggle',()=>{if(!wrap.isConnected)clearInterval(timer);});target.append(wrap);
 }
 async function bflV7EnhancePanel(which,target){
  if(which==='owner'){await bflV7CountdownManager(target);bflV7CollapseBlocks(target,true);}
  if(which==='admin'){bflV7CollapseBlocks(target,true);const catalog=$id('bflCatalogArea');if(catalog){[...catalog.querySelectorAll('.gearCard,.categoryCard,.bflCatalogCategory')].forEach(node=>{if(node.closest('details'))return;const d=document.createElement('details');d.className='bfl-owner-block';const summary=document.createElement('summary');summary.textContent=node.querySelector('h3,h4,strong')?.textContent||'Catégorie du catalogue';summary.style.cursor='pointer';d.append(summary,node);node.before(d);});}}
  if(which==='tester'){bflV7CollapseBlocks(target,true);const rewards=document.createElement('details');rewards.className='bfl-owner-block';rewards.open=true;rewards.innerHTML='<summary style="cursor:pointer;font-weight:800">🏅 Récompenses testeurs</summary><p>Les récompenses de test seront affichées ici lorsqu’elles seront attribuées par l’Owner.</p>';target.append(rewards);}
  if(which==='influenceur'){bflV7CollapseBlocks(target,true);const mission=target.querySelector('#bflStaffMissions');if(mission&&!mission.closest('details')){const d=document.createElement('details');d.className='bfl-owner-block';const sum=document.createElement('summary');sum.textContent='Missions YouTubeur';sum.style.cursor='pointer';d.append(sum,mission);mission.before(d);}}
 }
'''
replace_once(" async function openPanel(which){",helper+"\n async function openPanel(which){","add V7 countdown manager and independent collapsible panels")
replace_once("   target.hidden=false;\n  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);",
             "   await bflV7EnhancePanel(which,target);target.hidden=false;\n  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);",
             "apply V7 enhancements after each staff panel loads")

# Show a countdown block in the public events view when public timers exist.
replace_once("const host=c.querySelector('#bflEventsPublicList');const {data,error}=await sb.from('bfl_events')",
             "const host=c.querySelector('#bflEventsPublicList');await bflV7RenderCountdowns(c);const {data,error}=await sb.from('bfl_events')",
             "display public named countdowns in the community events view")

# Keep public version gating unchanged; role labels reflect the new role name.
s=s.replace("youtubeur:'Youtubeur'","influenceur:'Influenceur'")
# Add V7 panel styling.
replace_once("</style>","<style>\n.bfl-v7-collapsible{padding:14px!important}.bfl-v7-collapsible>summary{list-style:none}.bfl-v7-collapsible>summary::-webkit-details-marker{display:none}.bfl-v7-network-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:7px;margin:8px 0 14px}.bfl-v7-network-grid label{display:flex!important;align-items:center;gap:7px;padding:8px;border:1px solid #34465d;border-radius:9px}.bfl-v7-network-grid input{width:auto!important}\n</style>\n<style>", "style V7 collapsible sections and network selector")
p.write_text(s,encoding="utf-8")
print("V7_PATCH_OK")
for item in changes: print(item)

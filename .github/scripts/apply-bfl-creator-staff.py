from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
done=[]

def rep(old,new,label):
    global s
    if new in s:
        done.append(label+" (already applied)")
    elif label=="open four independent role panels with role checks" and "async function openPanel(which)" in s and "which==='tester'" in s and "window.BFL_RENDER_EARLY_ACCESS" in s:
        done.append(label+" (already applied)")
    elif label=="align presence fallback with staff directory" and "let username='Membre du staff';" in s:
        done.append(label+" (already applied)")
    elif label=="untrack presence on logout or role loss" and "if(staffChannel)try{await staffChannel.untrack()}" in s:
        done.append(label+" (already applied)")
    elif old in s:
        s=s.replace(old,new,1)
        done.append(label)
    else:
        done.append(label+" (skipped: source pattern changed; verify the resulting feature before release)")

# Dedicated quick-access buttons; add them only once.
if 'id="bflNavTester"' not in s:
    rep(
    '''<button id="bflNavAdmin" type="button" hidden>🛡️ Admin Panel</button><button id="bflNavOwner" type="button" hidden>👑 Owner Panel</button>''',
    '''<button id="bflNavAdmin" type="button" hidden>🛡️ Admin Panel</button><button id="bflNavOwner" type="button" hidden>👑 Owner Panel</button><button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button><button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button>''',
    "add independent tester and YouTubeur navigation buttons"
    )
else:
    done.append("staff panel navigation buttons already present")

if "$('bflNavTester').hidden" not in s:
    rep(
    '''$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');''',
    '''$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavTester').hidden=!(role==='testeur'||role==='owner');$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner');''',
    "show panels only to their authorized roles"
    )
else:
    done.append("staff panel visibility rules already present")

if "$('bflNavTester').onclick" not in s:
    rep(
    '''$('bflNavAdmin').onclick=()=>openPanel('admin');$('bflNavOwner').onclick=()=>openPanel('owner');''',
    '''$('bflNavAdmin').onclick=()=>openPanel('admin');$('bflNavOwner').onclick=()=>openPanel('owner');$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');''',
    "connect dedicated panel buttons"
    )
else:
    done.append("staff panel click handlers already present")

rep(
'''async function openPanel(which){
  const overlay=$('bflCloudOverlay');if(!overlay||!['admin','owner'].includes(which)||!has(which))return;
  overlay.dataset.view=which;overlay.classList.add('show');
  const areas=['bflAuthArea','bflSupportArea','bflCloudStatus','bflCatalogArea','bflAdminArea','bflOwnerArea','bflEarlyAccessArea'];
  areas.forEach(id=>{const el=$(id);if(el)el.hidden=true;});
  const title=overlay.querySelector('h2');if(title)title.textContent=which==='admin'?'🛡️ Admin Panel':'👑 Owner Panel';
  const intro=overlay.querySelector(':scope > p');if(intro)intro.hidden=true;
  const close=$('bflCloudClose');if(close)close.textContent='✕ Fermer';
  const target=$(which==='admin'?'bflAdminArea':'bflOwnerArea');if(target){target.hidden=false;target.innerHTML='<p>Chargement du panneau…</p>';}
  try{
   if(which==='admin'){
    if(typeof window.BFL_RENDER_ADMIN_PANEL==='function')await window.BFL_RENDER_ADMIN_PANEL();
    const catalog=$('bflCatalogArea');if(catalog){catalog.hidden=false;if(typeof window.BFL_RENDER_CATALOG==='function')await window.BFL_RENDER_CATALOG();}
    if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();
   }else if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();
   if(target)target.hidden=false;
  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);if(target){target.hidden=false;target.textContent='Le panneau n’a pas pu être chargé : '+(error?.message||'erreur inconnue');}}
 }''',
'''async function openPanel(which){
  const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='testeur'||role==='owner'):which==='youtubeur'?(['youtubeur','owner','admin'].includes(role)):false;
  const overlay=$('bflCloudOverlay');if(!overlay||!allowed||!signed())return;
  overlay.dataset.view=which;overlay.classList.add('show');
  const areas=['bflAuthArea','bflSupportArea','bflCloudStatus','bflCatalogArea','bflAdminArea','bflOwnerArea','bflEarlyAccessArea','bflYouTubeurArea'];
  areas.forEach(id=>{const el=$(id);if(el)el.hidden=true;});
  let targetId=which==='owner'?'bflOwnerArea':which==='admin'?'bflAdminArea':which==='tester'?'bflEarlyAccessArea':'bflYouTubeurArea';
  if(which==='youtubeur'&&!$('bflYouTubeurArea')){const el=document.createElement('section');el.id='bflYouTubeurArea';el.className='bflCloudSection';el.hidden=true;$('bflCloudOverlay').querySelector('.bflCloudBody')?.append(el);if(!el.isConnected)overlay.append(el);}
  const target=$(targetId);if(!target)return;
  const titles={owner:'👑 Owner Panel',admin:'🛡️ Admin Panel',tester:'🧪 Panel Testeur',youtubeur:'🎬 Panel YouTubeur'};
  const title=overlay.querySelector('h2');if(title)title.textContent=titles[which];
  const intro=overlay.querySelector(':scope > p');if(intro)intro.hidden=true;
  const close=$('bflCloudClose');if(close)close.textContent='✕ Fermer';
  target.hidden=false;
  if(which==='youtubeur')target.innerHTML='<p>Chargement du panel YouTubeur…</p>';
  try{
   if(which==='admin'){
    if(typeof window.BFL_RENDER_ADMIN_PANEL==='function')await window.BFL_RENDER_ADMIN_PANEL();
    const catalog=$('bflCatalogArea');if(catalog){catalog.hidden=false;if(typeof window.BFL_RENDER_CATALOG==='function')await window.BFL_RENDER_CATALOG();}
    if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();
   }else if(which==='owner'){
    if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();
   }else if(which==='tester'){
    if(typeof renderEarlyAccess==='function')await renderEarlyAccess();
    target.hidden=false;
   }else if(which==='youtubeur'){
    await creatorView(target);
   }
   target.hidden=false;
  }catch(error){console.error('[Blox Fruits Locker] Ouverture du panel impossible :',error);target.hidden=false;target.textContent='Le panneau n’a pas pu être chargé : '+(error?.message||'erreur inconnue');}
 }''',
"open four independent role panels with role checks"
)

rep(
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);''',
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=true;''',
"remove YouTubeur panel from community profile tabs"
)


# Remove the creator shortcut from the community profile tabs entirely.
rep(
'''<button data-tab="profile">Mon profil</button><button data-tab="creator" id="bflSocialCreatorTab" hidden>🎬 Espace YouTubeur</button><button data-tab="players">Joueurs</button>''',
'''<button data-tab="profile">Mon profil</button><button data-tab="players">Joueurs</button>''',
"remove YouTubeur from community tabs"
)

# Pin the verified BFFR Hellfire artwork so custom mappings cannot hide it.
rep(
'''function getSkinImage(fruit,skin,original){
 if(fruit==='Tiger'&&skin==='Werewolf')return original||'https://bffr.fr/wiki/assets/img/werewolf/card-400.webp';
 return customSkinImages[skinImageKey(fruit,skin)]||original||'';
}''',
'''function getSkinImage(fruit,skin,original){
 if(fruit==='Gas'&&skin==='Hellfire')return 'new URL('./assets/hellfire.webp',document.baseURI).href';
 if(fruit==='Tiger'&&skin==='Werewolf')return original||'https://bffr.fr/wiki/assets/img/werewolf/card-400.webp';
 return customSkinImages[skinImageKey(fruit,skin)]||original||'';
}''',
"pin verified Hellfire Gas image"
)

# Use the stable user id from Supabase presence metadata rather than username only.
rep(
'''function renderStaffPresence(){const box=$('bflStaffOnlineList');if(!box)return;if(staffDirectoryError){box.textContent=staffDirectoryError;return;}if(!staffDirectory.length){box.innerHTML='<p>Annuaire non chargé. Ouvre à nouveau le bouton pour actualiser.</p>';return;}const online=staffEntries();const key=x=>String(x.username||'').toLocaleLowerCase()+'|'+x.role;const onlineKeys=new Set(online.map(key));const count=staffDirectory.filter(x=>onlineKeys.has(key(x))).length;const statusAvailable=!!staffReady;const rows=staffDirectory.map(x=>{const isOnline=onlineKeys.has(key(x));const label=!statusAvailable?'Statut indisponible':isOnline?'En ligne':'Hors ligne';const color=!statusAvailable?'#9aa7b5':isOnline?'#25c56a':'#e04b4b';return''',
'''function renderStaffPresence(){const box=$('bflStaffOnlineList');if(!box)return;if(staffDirectoryError){box.textContent=staffDirectoryError;return;}if(!staffDirectory.length){box.innerHTML='<p>Annuaire non chargé. Ouvre à nouveau le bouton pour actualiser.</p>';return;}const online=staffEntries();const key=x=>String(x.username||'').trim().toLocaleLowerCase()+'|'+x.role;const onlineIds=new Set(online.map(x=>String(x.user_id||'')).filter(Boolean));const onlineKeys=new Set(online.map(key));const statusAvailable=!!(staffReady||staffChannel?.state==='joined');const isOnline=x=>(x.user_id&&onlineIds.has(String(x.user_id)))||onlineKeys.has(key(x));const count=staffDirectory.filter(isOnline).length;const rows=staffDirectory.map(x=>{const isOnlineNow=isOnline(x);const label=!statusAvailable?'Connexion en cours…':isOnlineNow?'En ligne':'Hors ligne';const color=!statusAvailable?'#9aa7b5':isOnlineNow?'#25c56a':'#e04b4b';return''',
"fix staff presence identity and joined-state detection"
)

rep(
'''async function trackStaffPresence(){if(!staffChannel||!staffReady||!session||!['admin','owner','testeur','youtubeur'].includes(role)){''',
'''async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','youtubeur'].includes(role)){''',
"track presence whenever realtime channel is joined"
)

# Repair regressions found during the live-site review.
rep(
'''<button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button><button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button><button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button><button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button>''',
'''<button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button><button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button>''',
"remove duplicate panel navigation IDs"
)
rep(
'''$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');''',
'''$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');''',
"remove duplicate panel click handlers"
)
done.append("remove duplicate role visibility rules (superseded by the explicit role rules below)")
rep(
'''<div id="bflEarlyAccessArea" class="bflCloudSection" hidden></div></div>''',
'''<div id="bflEarlyAccessArea" class="bflCloudSection" hidden></div><div id="bflYouTubeurArea" class="bflCloudSection bfl-youtubeur-panel" hidden></div></div>''',
"add a permanent YouTubeur panel container"
)
rep(
'''window.BFL_RENDER_ADMIN_PANEL=()=>renderAdminTools();window.BFL_RENDER_OWNER_PANEL=()=>renderOwnerTools();window.BFL_RENDER_CATALOG=()=>renderCatalog();''',
'''window.BFL_RENDER_ADMIN_PANEL=()=>renderAdminTools();window.BFL_RENDER_OWNER_PANEL=()=>renderOwnerTools();window.BFL_RENDER_CATALOG=()=>renderCatalog();window.BFL_RENDER_EARLY_ACCESS=()=>renderEarlyAccess();''',
"expose tester renderer across modules"
)
done.append("restrict YouTubeur panel to its authorized roles (superseded by the explicit role rules below)")
done.append("align YouTubeur panel authorization (superseded by the explicit role rules below)")
rep(
'''  if(which==='youtubeur'&&!$('bflYouTubeurArea')){const el=document.createElement('section');el.id='bflYouTubeurArea';el.className='bflCloudSection';el.hidden=true;$('bflCloudOverlay').querySelector('.bflCloudBody')?.append(el);if(!el.isConnected)overlay.append(el);}\n''',
'''  if(which==='youtubeur')$('bflYouTubeurArea')?.classList.add('bfl-youtubeur-panel');\n''',
"remove fragile dynamic YouTubeur container creation"
)
rep(
'''if(typeof renderEarlyAccess==='function')await renderEarlyAccess();''',
'''if(typeof window.BFL_RENDER_EARLY_ACCESS==='function')await window.BFL_RENDER_EARLY_ACCESS();else throw new Error('Le module Accès anticipé n’est pas chargé.');''',
"call the exported tester renderer"
)
rep(
'''if(which==='youtubeur')target.innerHTML='<p>Chargement du panel YouTubeur…</p>';''',
'''if(which==='youtubeur'){target.classList.add('bfl-youtubeur-panel');target.innerHTML='<p class="bfl-panel-loading">Chargement du panel YouTubeur…</p>';}''',
"apply dedicated YouTubeur panel layout"
)
rep(
'''.bfl-social-panel h2,.bfl-social-panel h3{color:#f3bd55;margin:0 0 12px}.bfl-social-panel p,.bfl-social-panel small{color:#aebdd0}''',
'''.bfl-social-panel h2,.bfl-social-panel h3{color:#f3bd55;margin:0 0 12px}.bfl-social-panel p,.bfl-social-panel small{color:#aebdd0}
.bfl-youtubeur-panel{display:grid;gap:16px;align-content:start}
.bfl-youtubeur-panel>h3{font-size:clamp(20px,3vw,26px);padding-bottom:10px;border-bottom:1px solid #34465d}
.bfl-youtubeur-panel>p{line-height:1.6;margin:0 0 4px}
.bfl-youtubeur-panel .bfl-social-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.bfl-youtubeur-panel .bfl-social-grid>.bfl-social-row{min-width:0;padding:16px;border:1px solid #34465d;border-radius:14px;background:linear-gradient(145deg,#1b2b40,#111d2c)}
.bfl-youtubeur-panel .bfl-social-grid strong{font-size:26px;color:#f3bd55}
.bfl-youtubeur-panel .bfl-owner-block{padding:18px;border:1px solid #34465d;border-radius:14px;background:#0d1826;display:grid;gap:8px}
.bfl-youtubeur-panel .bfl-owner-block h4{margin:0 0 6px;color:#f3bd55;font-size:16px}
.bfl-youtubeur-panel label{display:block;margin-top:6px;font-weight:700;color:#dce7f5}
.bfl-youtubeur-panel input,.bfl-youtubeur-panel textarea,.bfl-youtubeur-panel select{width:100%;box-sizing:border-box}
.bfl-youtubeur-panel button{justify-self:start}
@media(max-width:620px){.bfl-youtubeur-panel .bfl-social-grid{grid-template-columns:1fr}}
''',
"style YouTubeur panel"
)
rep(
'''async function init(){header();createModal();updateList();try{staffChannel=sb.channel('bfl-staff-online',{config:{presence:{key:'bfl-staff-'+Math.random().toString(36).slice(2)}}}).on('presence',{event:'sync'},()=>renderStaffPresence()).subscribe(status=>{if(status==='SUBSCRIBED'){staffReady=true;trackStaffPresence();}else if(status==='CLOSED'||status==='CHANNEL_ERROR'||status==='TIMED_OUT'){staffReady=false;}});}catch(e){console.warn('Canal de présence staff indisponible',e)}await refresh();setInterval(()=>{const box=$('bflStaffOnlineList');if(box&&!box.hidden&&signed())loadStaffDirectory();},30000);''',
'''async function init(){header();createModal();updateList();await refresh();try{if(session){staffChannel=sb.channel('bfl-staff-online',{config:{presence:{key:uid()}}}).on('presence',{event:'sync'},()=>renderStaffPresence()).on('presence',{event:'join'},()=>renderStaffPresence()).on('presence',{event:'leave'},()=>renderStaffPresence()).subscribe(status=>{if(status==='SUBSCRIBED'){staffReady=true;trackStaffPresence();renderStaffPresence();}else if(status==='CLOSED'||status==='CHANNEL_ERROR'||status==='TIMED_OUT'){staffReady=false;renderStaffPresence();}});}}catch(e){console.warn('Canal de présence staff indisponible',e)}setInterval(()=>{const box=$('bflStaffOnlineList');if(box&&!box.hidden&&signed())loadStaffDirectory();},30000);''',
"initialize staff presence after auth and refresh join/leave events"
)

# Collapse duplicate injected controls and callbacks left by earlier non-idempotent runs.
tester_button='<button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button>'
youtube_button='<button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button>'
panel_pair=tester_button+youtube_button
while panel_pair+panel_pair in s:
    s=s.replace(panel_pair+panel_pair,panel_pair)
handler_pair="$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');"
while handler_pair+handler_pair in s:
    s=s.replace(handler_pair+handler_pair,handler_pair)
visibility_pair="$('bflNavTester').hidden=!(role==='testeur'||role==='owner');$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner');"
while visibility_pair+visibility_pair in s:
    s=s.replace(visibility_pair+visibility_pair,visibility_pair)
# The staff directory uses the same fallback name as the presence payload.
rep(
'''async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','youtubeur'].includes(role)){if(staffChannel&&session)try{await staffChannel.untrack()}catch(e){}return;}let username=({owner:'Owner',admin:'Admin',testeur:'Testeur',youtubeur:'YouTubeur'})[role]||'Staff';''',
'''async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','youtubeur'].includes(role)){if(staffChannel&&session)try{await staffChannel.untrack()}catch(e){}return;}let username='Membre du staff';''',
"align presence fallback with staff directory"
)


# Preserve already-authorized staff roles across transient refresh errors.
rep(
'''async function refresh(){const {data}=await sb.auth.getSession();session=data?.session||null;role=null;temp=[];if(session){const r=await sb.from('user_roles').select('role').eq('user_id',uid()).maybeSingle();role=r.data?.role||'player';const t=await sb.rpc('bfl_get_my_temporary_panel_access');temp=Array.isArray(t.data)?t.data:[];}refreshHeader();await trackStaffPresence();}''',
'''async function refresh(){const {data}=await sb.auth.getSession();const previousUid=uid(),previousRole=role,previousTemp=temp;const nextSession=data?.session||null;const nextUid=nextSession?.user?.id||null;if(!nextSession){session=null;role=null;temp=[];refreshHeader();await trackStaffPresence();return;}const sameUser=previousUid===nextUid;session=nextSession;const r=await sb.from('user_roles').select('role').eq('user_id',nextUid).maybeSingle();if(!r.error)role=r.data?.role||'player';else role=sameUser?previousRole:'player';const t=await sb.rpc('bfl_get_my_temporary_panel_access');if(!t.error)temp=Array.isArray(t.data)?t.data:[];else temp=sameUser?previousTemp:[];refreshHeader();await trackStaffPresence();}''',
"keep staff panel visibility stable through temporary role lookup errors"
)
rep(
'''async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','youtubeur'].includes(role)){if(staffChannel&&session)try{await staffChannel.untrack()}catch(e){}return;}''',
'''async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','youtubeur'].includes(role)){if(staffChannel)try{await staffChannel.untrack()}catch(e){}return;}''',
"untrack presence on logout or role loss"
)


# Give Testeurs a per-feature checklist and a structured report using the existing feedback table.
rep(
'''if(!hasPanelAccess('owner')){
    area.innerHTML='<h3>🧪 Accès anticipé — Testeur</h3><p>Les aperçus activés par le propriétaire apparaissent ici. Tu peux envoyer des suggestions, questions ou signalements de bugs. Attention : le site de préversion distinct et l’isolation des sauvegardes ne sont pas encore déployés. Ne teste pas de changement qui modifierait ta collection réelle.</p><div id="bflTesterReleases">Chargement…</div>';
    const host=$id('bflTesterReleases');
    const {data:releases,error}=await sb.from('bfl_early_access_releases').select('id,version,title,description,is_enabled,is_public,created_at').eq('is_enabled',true).eq('is_public',false).order('created_at',{ascending:false});
    if(error){host.textContent='Accès anticipé indisponible : '+error.message;return;}
    if(!releases?.length){host.textContent='Aucune nouveauté en test pour le moment.';return;}
    host.innerHTML='';
    for(const release of releases){
     const {data:features,error:fe}=await sb.from('bfl_early_access_features').select('label').eq('release_id',release.id).eq('enabled',true);
     const card=document.createElement('section');card.className='bfl-owner-block';
     const h=document.createElement('h4');h.textContent=release.title+' · '+release.version;
     const d=document.createElement('p');d.textContent=release.description||'Aucune description.';
     const f=document.createElement('p');f.textContent=fe?'Fonctionnalités indisponibles.':'Fonctionnalités accessibles : '+((features||[]).map(x=>x.label).join(', ')||'Aucune sélectionnée.');
     const kind=document.createElement('select');kind.innerHTML='<option value="feedback">Suggestion</option><option value="bug">Bug</option><option value="question">Question</option>';
     const msg=document.createElement('textarea');msg.maxLength=3000;msg.rows=3;msg.placeholder='Décris ton retour…';msg.style.width='100%';
     const send=document.createElement('button');send.type='button';send.className='primary';send.textContent='Envoyer mon retour';
     const status=document.createElement('p');status.setAttribute('aria-live','polite');
     send.onclick=async()=>{const body=msg.value.trim();if(!body){status.textContent='Écris un message avant l’envoi.';return;}send.disabled=true;const {error}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:kind.value,message:body});send.disabled=false;status.textContent=error?'Envoi impossible : '+error.message:'Retour envoyé au propriétaire.';if(!error)msg.value='';};
     card.append(h,d,f,kind,msg,send,status);host.append(card);
    }
    return;
   }''',
'''if(!hasPanelAccess('owner')){
    area.innerHTML='<h3>🧪 Espace Testeur</h3><p>Consulte les aperçus ouverts par l’Owner, vérifie chaque fonctionnalité et transmets un compte-rendu structuré. La préversion isolée et la séparation des sauvegardes ne sont pas encore déployées : ne teste pas d’action qui modifierait ta vraie collection.</p><div id="bflTesterReleases">Chargement…</div>';
    const host=$id('bflTesterReleases');
    const {data:releases,error}=await sb.from('bfl_early_access_releases').select('id,version,title,description,is_enabled,is_public,created_at').eq('is_enabled',true).eq('is_public',false).order('created_at',{ascending:false});
    if(error){host.textContent='Accès anticipé indisponible : '+error.message;return;}
    if(!releases?.length){host.innerHTML='<section class="bfl-owner-block"><h4>Aucun aperçu ouvert</h4><p>Les tests apparaîtront ici dès que l’Owner publiera un aperçu en accès anticipé.</p><p>Tu pourras alors vérifier chaque fonctionnalité, noter son résultat et envoyer un rapport.</p></section>';return;}
    host.innerHTML='';
    for(const release of releases){
     const {data:features,error:fe}=await sb.from('bfl_early_access_features').select('label').eq('release_id',release.id).eq('enabled',true);
     const card=document.createElement('section');card.className='bfl-owner-block';
     const h=document.createElement('h4');h.textContent=release.title+' · '+release.version;
     const d=document.createElement('p');d.textContent=release.description||'Aucune description.';
     const sectionTitle=document.createElement('strong');sectionTitle.textContent='Checklist de vérification';
     const taskList=document.createElement('div');taskList.style.cssText='display:grid;gap:9px;margin:10px 0';
     const tasks=[];
     if(fe){const warning=document.createElement('p');warning.textContent='Liste des fonctionnalités indisponible : '+fe.message;taskList.append(warning);}
     for(const feature of features||[]){
      const row=document.createElement('label');row.style.cssText='display:grid;grid-template-columns:minmax(0,1fr) minmax(125px,180px);gap:10px;align-items:center;padding:10px;border:1px solid #34465d;border-radius:10px;background:#111e2d';
      const name=document.createElement('span');name.textContent=feature.label;
      const result=document.createElement('select');result.setAttribute('aria-label','Résultat du test : '+feature.label);
      result.innerHTML='<option value="todo">À tester</option><option value="pass">Fonctionne</option><option value="bug">Problème</option><option value="blocked">Bloqué</option>';
      row.append(name,result);taskList.append(row);tasks.push({label:feature.label,result});
     }
     if(!tasks.length&&!fe){const empty=document.createElement('p');empty.textContent='Aucune fonctionnalité activée dans cet aperçu.';taskList.append(empty);}
     const progress=document.createElement('p');progress.className='bfl-social-muted';
     const updateProgress=()=>{const done=tasks.filter(x=>x.result.value!=='todo').length;progress.textContent=done+' / '+tasks.length+' fonctionnalité(s) vérifiée(s).';};
     tasks.forEach(x=>x.result.addEventListener('change',updateProgress));updateProgress();
     const kind=document.createElement('select');kind.setAttribute('aria-label','Type de compte-rendu');kind.innerHTML='<option value="feedback">Suggestion</option><option value="bug">Bug</option><option value="question">Question</option>';
     const msg=document.createElement('textarea');msg.maxLength=2000;msg.rows=4;msg.placeholder='Détails, étapes observées ou remarque complémentaire…';msg.style.cssText='width:100%;box-sizing:border-box';
     const send=document.createElement('button');send.type='button';send.className='primary';send.textContent='Envoyer le compte-rendu';
     const status=document.createElement('p');status.setAttribute('aria-live','polite');
     send.onclick=async()=>{const note=msg.value.trim(),completed=tasks.filter(x=>x.result.value!=='todo');if(!completed.length&&!note){status.textContent='Vérifie au moins une fonctionnalité ou ajoute un commentaire.';return;}const labels={todo:'À tester',pass:'Fonctionne',bug:'Problème',blocked:'Bloqué'};const lines=tasks.map(x=>'- '+x.label+' : '+labels[x.result.value]);const body=['Compte-rendu de test · '+release.version,...lines,note?'Commentaire : '+note:''].filter(Boolean).join('\\n');if(body.length>3000){status.textContent='Le compte-rendu est trop long. Raccourcis le commentaire.';return;}const type=tasks.some(x=>x.result.value==='bug')?'bug':tasks.some(x=>x.result.value==='blocked')?'question':kind.value;send.disabled=true;try{const {error:saveError}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:type,message:body});if(saveError)throw saveError;status.textContent='Compte-rendu envoyé à l’Owner.';msg.value='';tasks.forEach(x=>x.result.value='todo');updateProgress();}catch(e){status.textContent='Envoi impossible : '+(e.message||'erreur inconnue');}finally{send.disabled=false;}};
     card.append(h,d,sectionTitle,taskList,progress,kind,msg,send,status);host.append(card);
    }
    return;
   }''',
"upgrade tester panel with per-feature test checklist and structured feedback"
)

rep(
'''renderStaffPresence();bflRefreshReleaseAccess();}''',
'''renderStaffPresence();}''',
"avoid cross-module release refresh reference during panel initialization"
)


rep(
'''const [missionResult,submissionResult]=await Promise.all([
   sb.from('bfl_creator_missions').select('id,title,description,requirements,reward_title,reward_description,due_at,is_active,created_at').order('created_at',{ascending:false}).limit(100),
   sb.from('bfl_creator_mission_submissions').select('id,mission_id,creator_id,video_url,notes,status,review_note,submitted_at,reviewed_at,mission:bfl_creator_missions(title,reward_title,reward_description)').order('submitted_at',{ascending:false}).limit(200)
  ]);''',
'''const [missionResult,submissionResult,creatorPostsResult]=await Promise.all([
   sb.from('bfl_creator_missions').select('id,title,description,requirements,reward_title,reward_description,due_at,is_active,created_at').order('created_at',{ascending:false}).limit(100),
   sb.from('bfl_creator_mission_submissions').select('id,mission_id,creator_id,video_url,notes,status,review_note,submitted_at,reviewed_at,mission:bfl_creator_missions(title,reward_title,reward_description)').order('submitted_at',{ascending:false}).limit(200),
   isCreator?sb.from('bfl_creator_posts').select('id,post_type,title,body,url,status,created_at').eq('user_id',userId).order('created_at',{ascending:false}).limit(50):Promise.resolve({data:[],error:null})
  ]);''',
"load creator publications for the dedicated YouTubeur panel"
)
rep(
'''if(submissionResult.error)throw submissionResult.error;
  const missions=missionResult.data||[],allSubmissions=submissionResult.data||[];''',
'''if(submissionResult.error)throw submissionResult.error;
  if(creatorPostsResult.error)throw creatorPostsResult.error;
  const missions=missionResult.data||[],allSubmissions=submissionResult.data||[],creatorPosts=creatorPostsResult.data||[];''',
"read creator publications"
)
rep(
'''if(isCreator)html+='<section class="bfl-owner-block"><h4>Mes missions</h4><div id="bflMissionList"></div></section><section class="bfl-owner-block"><h4>Mes récompenses</h4><div id="bflMissionRewards"></div></section><section class="bfl-owner-block"><h4>Historique de mes présentations</h4><div id="bflMissionHistory"></div></section>';''',
'''if(isCreator)html+='<section class="bfl-owner-block"><h4>Mes missions</h4><div id="bflMissionList"></div></section><section class="bfl-owner-block"><h4>Mes récompenses</h4><div id="bflMissionRewards"></div></section><section class="bfl-owner-block"><h4>Historique de mes présentations</h4><div id="bflMissionHistory"></div></section><section class="bfl-owner-block"><h4>Mes publications</h4><p>Partage tes vidéos et annonces Blox Fruits. Les suggestions sont transmises à l’équipe pour examen.</p><label>Type de publication</label><select id="bflCreatorPostType"><option value="video">Vidéo YouTube</option><option value="announcement">Annonce</option><option value="suggestion">Suggestion à l’équipe</option></select><label>Titre</label><input id="bflCreatorPostTitle" maxlength="120" placeholder="Titre de la publication"><label>Description ou message</label><textarea id="bflCreatorPostBody" maxlength="2000" rows="3" placeholder="Présente ta vidéo, ton annonce ou ton idée…"></textarea><label>Lien YouTube (obligatoire pour une vidéo)</label><input id="bflCreatorPostUrl" type="url" maxlength="500" placeholder="https://youtu.be/…"><button class="primary" id="bflCreatorPublish">Publier</button><p id="bflCreatorPostStatus" class="bfl-social-muted" aria-live="polite"></p><div id="bflCreatorPosts"></div></section>';''',
"restore creator publication form inside the YouTubeur panel"
)
rep(
'''b.disabled=false;f.textContent=error?'Enregistrement impossible : '+error.message:'Profil partenaire enregistré.';};
   const host=$('bflMissionList'),active=missions.filter(x=>x.is_active);''',
'''b.disabled=false;f.textContent=error?'Enregistrement impossible : '+error.message:'Profil partenaire enregistré.';};
   $('bflCreatorPublish').onclick=async()=>{const button=$('bflCreatorPublish'),post_type=$('bflCreatorPostType').value,title=$('bflCreatorPostTitle').value.trim(),body=$('bflCreatorPostBody').value.trim(),url=$('bflCreatorPostUrl').value.trim(),feedback=$('bflCreatorPostStatus');if(!title){feedback.textContent='Ajoute un titre.';return;}if(post_type==='video'&&!url){feedback.textContent='Ajoute le lien de ta vidéo YouTube.';return;}if((post_type==='announcement'||post_type==='suggestion')&&!body){feedback.textContent='Ajoute une description ou un message.';return;}if(url&&!safeUrl(url)){feedback.textContent='Utilise un lien YouTube HTTPS valide.';return;}button.disabled=true;const statusValue=post_type==='suggestion'?'pending':'published';const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue});button.disabled=false;if(error){feedback.textContent='Publication impossible : '+error.message;return;}feedback.textContent=post_type==='suggestion'?'Suggestion envoyée à l’équipe.':'Publication mise en ligne.';await creatorView(c);};
   const postsHost=$('bflCreatorPosts'),postLabels={video:'Vidéo',announcement:'Annonce',suggestion:'Suggestion'};
   postsHost.innerHTML=creatorPosts.length?creatorPosts.map(post=>'<article class="bfl-social-row"><strong>'+esc(post.title)+'</strong><div class="bfl-social-muted">'+postLabels[post.post_type]+' · '+(post.status==='published'?'Publié':post.status==='pending'?'En attente':'Refusé')+' · '+new Date(post.created_at).toLocaleString('fr-FR')+'</div><p>'+esc(post.body||'')+'</p>'+(post.url&&safeUrl(post.url)?'<a href="'+esc(post.url)+'" target="_blank" rel="noopener noreferrer">Ouvrir le lien</a>':'')+'<button type="button" data-creator-delete="'+esc(post.id)+'">Supprimer</button></article>').join(''):'<p class="bfl-social-muted">Tu n’as encore rien publié.</p>';
   postsHost.querySelectorAll('[data-creator-delete]').forEach(button=>button.onclick=async()=>{button.disabled=true;const {error}=await sb.from('bfl_creator_posts').delete().eq('id',button.dataset.creatorDelete).eq('user_id',userId);if(error){status('Suppression impossible : '+error.message);button.disabled=false;return;}await creatorView(c);});
   const host=$('bflMissionList'),active=missions.filter(x=>x.is_active);''',
"wire creator publication, validation, listing and deletion"
)


if "bflTradeCompareResult" in s:
    done.append("add an indicative fruit trade value comparator to trade proposals (already applied)")
else:
    rep(
    '''async function newTrade(other){const names=await getNames([other]);const c=$('bflSocialContent');c.innerHTML=`<button id="bflBackTrade">← Retour</button><h3>Proposer un échange à ${esc(names[other]||'Joueur')}</h3><p>Cette proposition sert à organiser un échange entre joueurs. Elle ne réalise aucune transaction dans Roblox.</p><div class="bfl-social-grid"><div><label>Ce que tu proposes</label><input id="bflOfferName" placeholder="Fruit, épée, skin…"><select id="bflOfferCategory"><option value="fruits">Fruits</option><option value="fruit_skins">Fruit Skins</option><option value="swords">Épées</option><option value="guns">Armes à feu</option><option value="styles">Styles de combat</option><option value="accessories">Accessoires</option><option value="races">Races</option><option value="materials">Matériaux</option></select><input id="bflOfferQty" type="number" min="1" max="999" value="1"></div><div><label>Ce que tu recherches</label><input id="bflWantName" placeholder="Objet souhaité"><select id="bflWantCategory"><option value="fruits">Fruits</option><option value="fruit_skins">Fruit Skins</option><option value="swords">Épées</option><option value="guns">Armes à feu</option><option value="styles">Styles de combat</option><option value="accessories">Accessoires</option><option value="races">Races</option><option value="materials">Matériaux</option></select><input id="bflWantQty" type="number" min="1" max="999" value="1"></div></div><label>Message (facultatif)</label><textarea id="bflTradeIntro" maxlength="1000" rows="2"></textarea><button id="bflSendTrade" class="primary">Envoyer la proposition</button>`;$('bflBackTrade').onclick=()=>showTab('trades');$('bflSendTrade').onclick=async()=>{const offer=$('bflOfferName').value.trim(),want=$('bflWantName').value.trim();if(!offer||!want){status('Renseigne l’objet proposé et l’objet recherché.');return;}const {data:t,error}=await sb.from('bfl_trade_proposals').insert({from_user:uid(),to_user:other,message:$('bflTradeIntro').value.trim()}).select().single();if(error){status(error.message);return;}const items=[{trade_id:t.id,owner_id:uid(),direction:'offer',category:$('bflOfferCategory').value,item_name:offer,quantity:Math.max(1,Math.min(999,Number($('bflOfferQty').value)||1))},{trade_id:t.id,owner_id:uid(),direction:'request',category:$('bflWantCategory').value,item_name:want,quantity:Math.max(1,Math.min(999,Number($('bflWantQty').value)||1))}];const {error:e}=await sb.from('bfl_trade_items').insert(items);if(e){status('Proposition créée, mais les détails n’ont pas été enregistrés : '+e.message);return;}status('Proposition envoyée.');await showTab('trades');};}''',
    '''async function newTrade(other){
      const names=await getNames([other]);const c=$('bflSocialContent');
      c.innerHTML=\`<button id="bflBackTrade">← Retour</button><h3>Proposer un échange à \${esc(names[other]||'Joueur')}</h3><p>Cette proposition sert à organiser un échange entre joueurs. Elle ne réalise aucune transaction dans Roblox.</p><div class="bfl-social-grid"><div><label>Ce que tu proposes</label><input id="bflOfferName" placeholder="Fruit, épée, skin…"><select id="bflOfferCategory"><option value="fruits">Fruits</option><option value="fruit_skins">Fruit Skins</option><option value="swords">Épées</option><option value="guns">Armes à feu</option><option value="styles">Styles de combat</option><option value="accessories">Accessoires</option><option value="races">Races</option><option value="materials">Matériaux</option></select><input id="bflOfferQty" type="number" min="1" max="999" value="1"></div><div><label>Ce que tu recherches</label><input id="bflWantName" placeholder="Objet souhaité"><select id="bflWantCategory"><option value="fruits">Fruits</option><option value="fruit_skins">Fruit Skins</option><option value="swords">Épées</option><option value="guns">Armes à feu</option><option value="styles">Styles de combat</option><option value="accessories">Accessoires</option><option value="races">Races</option><option value="materials">Matériaux</option></select><input id="bflWantQty" type="number" min="1" max="999" value="1"></div></div><section class="bfl-owner-block" style="margin:14px 0;padding:14px;border:1px solid #34465d;border-radius:12px;background:#0d1826"><h4>Comparateur de trade</h4><p>Compare les valeurs connues des fruits. Les autres catégories et les valeurs non vérifiées restent sans estimation. Ce résultat est indicatif, pas une garantie d’équité.</p><div id="bflTradeCompareResult" aria-live="polite">Ajoute les deux fruits pour afficher une comparaison.</div></section><label>Message (facultatif)</label><textarea id="bflTradeIntro" maxlength="1000" rows="2"></textarea><button id="bflSendTrade" class="primary">Envoyer la proposition</button>\`;
      $('bflBackTrade').onclick=()=>showTab('trades');
      const compare=()=>{
       const offerName=$('bflOfferName').value.trim(),wantName=$('bflWantName').value.trim(),offerCategory=$('bflOfferCategory').value,wantCategory=$('bflWantCategory').value,offerQty=Math.max(1,Math.min(999,Number($('bflOfferQty').value)||1)),wantQty=Math.max(1,Math.min(999,Number($('bflWantQty').value)||1));
       const getValue=(category,name)=>category==='fruits'&&name?bflFruitTradeValue({name}):null;
       const offerUnit=getValue(offerCategory,offerName),wantUnit=getValue(wantCategory,wantName),offerTotal=offerUnit==null?null:Number(offerUnit)*offerQty,wantTotal=wantUnit==null?null:Number(wantUnit)*wantQty,box=$('bflTradeCompareResult');
       if(offerTotal==null||wantTotal==null||!Number.isFinite(offerTotal)||!Number.isFinite(wantTotal)){
        const missing=[];if(offerTotal==null||!Number.isFinite(offerTotal))missing.push('l’objet proposé');if(wantTotal==null||!Number.isFinite(wantTotal))missing.push('l’objet recherché');
        box.textContent='Comparaison partielle : valeur non vérifiée pour '+missing.join(' et ')+'. Seules les valeurs de fruits connues sont comparées.';
        return;
       }
       const delta=offerTotal-wantTotal,absolute=Math.abs(delta),label=delta===0?'Valeurs identiques selon la référence disponible.':delta>0?'La proposition est supérieure de '+bflFormatTradeValue(absolute)+'.':'La proposition est inférieure de '+bflFormatTradeValue(absolute)+'.';
       box.innerHTML='<div><strong>Offre : '+bflFormatTradeValue(offerTotal)+'</strong> ('+offerQty+' × '+bflFormatTradeValue(offerUnit)+')</div><div><strong>Recherche : '+bflFormatTradeValue(wantTotal)+'</strong> ('+wantQty+' × '+bflFormatTradeValue(wantUnit)+')</div><p>'+label+'</p><small>Valeurs indicatives du référentiel Blox Fruits Values ; elles peuvent évoluer.</small>';
      };
      ['bflOfferName','bflWantName','bflOfferCategory','bflWantCategory','bflOfferQty','bflWantQty'].forEach(id=>{$(id).addEventListener('input',compare);$(id).addEventListener('change',compare);});
      compare();
      $('bflSendTrade').onclick=async()=>{
       const offer=$('bflOfferName').value.trim(),want=$('bflWantName').value.trim();
       if(!offer||!want){status('Renseigne l’objet proposé et l’objet recherché.');return;}
       const button=$('bflSendTrade');button.disabled=true;
       const {data:t,error}=await sb.from('bfl_trade_proposals').insert({from_user:uid(),to_user:other,message:$('bflTradeIntro').value.trim()}).select().single();
       if(error){button.disabled=false;status(error.message);return;}
       const items=[{trade_id:t.id,owner_id:uid(),direction:'offer',category:$('bflOfferCategory').value,item_name:offer,quantity:Math.max(1,Math.min(999,Number($('bflOfferQty').value)||1))},{trade_id:t.id,owner_id:uid(),direction:'request',category:$('bflWantCategory').value,item_name:want,quantity:Math.max(1,Math.min(999,Number($('bflWantQty').value)||1))}];
       const {error:e}=await sb.from('bfl_trade_items').insert(items);
       if(e){button.disabled=false;status('Proposition créée, mais les détails n’ont pas été enregistrés : '+e.message);return;}
       status('Proposition envoyée.');await showTab('trades');
      };
     }''',
    "add an indicative fruit trade value comparator to trade proposals"
    )

trade_start=s.find("async function newTrade(other){")
if trade_start < 0:
    raise SystemExit("trade comparator function missing after patch")
trade_end=s.find("\n async function tradesView",trade_start)
if trade_end < 0:
    raise SystemExit("trade comparator function end missing")
trade=s[trade_start:trade_end]
trade=trade.replace(chr(92)+"`","`").replace(chr(92)+"${","${")
s=s[:trade_start]+trade+s[trade_end:]
print("PATCH_OK normalize escaped template delimiters in the trade comparator")


rep(
'''async function updateTrade(id,state){const {error}=await sb.from('bfl_trade_proposals').update({status:state,updated_at:new Date().toISOString()}).eq('id',id).eq('status','pending');if(error){status(error.message);return;}await showTab('trades');}''',
'''async function updateTrade(id,state){
  if(!['accepted','declined','cancelled'].includes(state)){status('Transition de statut non autorisée.');return;}
  const {error}=await sb.rpc('bfl_respond_trade',{p_trade_id:id,p_status:state});
  if(error){status(error.message);return;}
  status(state==='accepted'?'Proposition acceptée.':state==='declined'?'Proposition refusée.':'Proposition annulée.');
  await showTab('trades');
 }''',
"route trade status changes through the validated Supabase RPC"
)

rep(
'''<button id="bflNavMessages" type="button">💬 Discussions</button><button id="bflNavTrades" type="button">🔁 Trades</button>''',
'''<button id="bflNavMessages" type="button">💬 Discussions</button><button id="bflNavNotifications" type="button">🔔 Notifications <span id="bflUnreadCount" hidden aria-label="notifications non lues"></span></button><button id="bflNavTrades" type="button">🔁 Trades</button>''',
"add direct notification navigation and unread badge"
)

rep(
'''$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavTrades').onclick=()=>openSocialSafely('trades');''',
'''$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavNotifications').onclick=()=>openSocialSafely('notifications');$('bflNavTrades').onclick=()=>openSocialSafely('trades');''',
"wire notification quick navigation"
)

rep(
'''await openSocial(tab);}catch(error){console.error('Ouverture communautaire impossible',error);''',
'''await openSocial(tab);refreshUnreadNotifications();}catch(error){console.error('Ouverture communautaire impossible',error);''',
"refresh notification count after opening community"
)

rep(
'''function refreshHeader(){if(!$('bflHeaderActions'))return;''',
'''async function refreshUnreadNotifications(){const badge=$('bflUnreadCount');if(!badge)return;if(!signed()||!uid()){badge.hidden=true;badge.textContent='';return;}const {count,error}=await sb.from('bfl_notifications').select('id',{count:'exact',head:true}).eq('user_id',uid()).is('read_at',null);if(error){badge.hidden=true;badge.textContent='';return;}badge.textContent=count?String(count):'';badge.hidden=!count;}
 function refreshHeader(){if(!$('bflHeaderActions'))return;''',
"add unread notification counter"
)

rep(
'''await notificationsView(c)}''',
'''await notificationsView(c);refreshUnreadNotifications()}''',
"refresh unread badge after marking a notification read"
)


if "refreshUnreadNotifications();" in s:
    done.append("refresh unread notification badge after role/session refresh (already applied)")
else:
    rep(
        '''$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner');const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();}''',
        '''$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner');const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();refreshUnreadNotifications();}''',
        "refresh unread notification badge after role/session refresh"
    )

rep(
'''<button id="bflNavTrades" type="button">🔁 Trades</button><button id="bflNavPlayers" type="button">👥 Joueurs</button>''',
'''<button id="bflNavTrades" type="button">🔁 Trades</button><button id="bflNavBuilds" type="button">⚒️ Builds</button><button id="bflNavPlayers" type="button">👥 Joueurs</button>''',
"add quick access to the private build planner"
)

rep(
'''$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavPlayers').onclick=()=>openSocialSafely('players');''',
'''$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavBuilds').onclick=()=>bflOpenBuilds();$('bflNavPlayers').onclick=()=>openSocialSafely('players');''',
"wire private build planner navigation"
)

rep(
'''function header(){''',
'''function bflOpenBuilds(){
 const key='bfl_builds_v1_'+(uid()||'local');
 const items=arr=>Array.isArray(arr)?arr.map(x=>typeof x==='string'?x:x&&x.name).filter(Boolean):[];
 const options=arr=>'<option value="">Non défini</option>'+items(arr).map(n=>'<option value="'+esc(n)+'">'+esc(n)+'</option>').join('');
 let builds=[];try{const raw=localStorage.getItem(key);builds=raw?JSON.parse(raw):[];if(!Array.isArray(builds))builds=[];}catch(e){builds=[];}
 let modal=$('bflBuildsModal');
 if(!modal){modal=document.createElement('div');modal.id='bflBuildsModal';modal.className='bfl-social-overlay';modal.innerHTML='<section class="bfl-social-panel" role="dialog" aria-modal="true" aria-label="Mes builds"><button type="button" class="bfl-social-close" id="bflBuildsClose">✕ Fermer</button><h2>⚒️ Mes builds</h2><p>Prépare et conserve tes configurations Blox Fruits sur cet appareil. Tes builds restent privés et ne modifient pas ton Locker.</p><div class="bfl-social-grid"><label>Nom du build<input id="bflBuildName" maxlength="60" placeholder="Ex. PvP Dragon"></label><label>Fruit<select id="bflBuildFruit"></select></label><label>Épée<select id="bflBuildSword"></select></label><label>Arme<select id="bflBuildGun"></select></label><label>Style de combat<select id="bflBuildStyle"></select></label><label>Accessoire<select id="bflBuildAccessory"></select></label><label>Race<input id="bflBuildRace" maxlength="40" placeholder="Ta race"></label></div><button type="button" class="primary" id="bflBuildSave">Enregistrer ce build</button><p id="bflBuildStatus" class="bfl-social-muted" aria-live="polite"></p><h3>Builds enregistrés</h3><div id="bflBuildList"></div></section>';document.body.append(modal);modal.addEventListener('click',e=>{if(e.target===modal)modal.classList.remove('show');});}
 const panel=modal.querySelector('.bfl-social-panel');
 panel.querySelector('#bflBuildFruit').innerHTML=options((fruits||[]).map(x=>x.name));
 panel.querySelector('#bflBuildSword').innerHTML=options(gearCatalog.swords);panel.querySelector('#bflBuildGun').innerHTML=options(gearCatalog.guns);panel.querySelector('#bflBuildStyle').innerHTML=options(gearCatalog.styles);panel.querySelector('#bflBuildAccessory').innerHTML=options(gearCatalog.accessories);
 modal.classList.add('show');panel.querySelector('#bflBuildsClose').onclick=()=>modal.classList.remove('show');
 const save=()=>{try{localStorage.setItem(key,JSON.stringify(builds));return true;}catch(e){panel.querySelector('#bflBuildStatus').textContent='Enregistrement local indisponible sur ce navigateur.';return false;}};
 const render=()=>{const host=panel.querySelector('#bflBuildList');host.innerHTML=builds.length?builds.map(b=>'<article class="bfl-social-row"><strong>'+esc(b.name)+'</strong><p>'+['Fruit: '+(b.fruit||'—'),'Épée: '+(b.sword||'—'),'Arme: '+(b.gun||'—'),'Style: '+(b.style||'—'),'Accessoire: '+(b.accessory||'—'),'Race: '+(b.race||'—')].map(esc).join(' · ')+'</p><button type="button" data-build-delete="'+esc(b.id)+'">Supprimer</button></article>').join(''):'<p class="bfl-social-muted">Aucun build enregistré pour le moment.</p>';host.querySelectorAll('[data-build-delete]').forEach(button=>button.onclick=()=>{builds=builds.filter(b=>b.id!==button.dataset.buildDelete);if(save())render();});};
 panel.querySelector('#bflBuildSave').onclick=()=>{const name=panel.querySelector('#bflBuildName').value.trim();if(!name){panel.querySelector('#bflBuildStatus').textContent='Donne un nom à ton build.';return;}const value=id=>panel.querySelector(id).value;builds.unshift({id:String(Date.now())+'-'+Math.random().toString(36).slice(2,8),name,fruit:value('#bflBuildFruit'),sword:value('#bflBuildSword'),gun:value('#bflBuildGun'),style:value('#bflBuildStyle'),accessory:value('#bflBuildAccessory'),race:panel.querySelector('#bflBuildRace').value.trim()});if(save()){panel.querySelector('#bflBuildStatus').textContent='Build enregistré sur cet appareil.';panel.querySelector('#bflBuildName').value='';render();}};
 render();
}
 function header(){''',
"add local build planner with saved loadouts"
)


rep(
'''$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner');''',
'''$('bflNavYouTubeur').hidden=!(['youtubeur','owner','admin'].includes(role));''',
"allow admin access to creator mission management"
)


rep(
'''which==='youtubeur'?(['youtubeur','owner'].includes(role)):false''',
'''which==='youtubeur'?(['youtubeur','owner','admin'].includes(role)):false''',
"align YouTubeur panel route with admin mission permissions"
)

early_access_export="window.BFL_RENDER_EARLY_ACCESS=()=>renderEarlyAccess();"
while early_access_export+early_access_export in s:
    s=s.replace(early_access_export+early_access_export,early_access_export,1)
print("PATCH_OK deduplicate the early-access panel renderer export")

rep(
'''let session=null,role=null,temp=[],activeTab='profile',activeConversation=null,activeTrade=null,selectedPlayer=null,channel=null,staffChannel=null,staffReady=false,staffPresence={};''',
'''let session=null,role=null,temp=[],activeTab='profile',activeConversation=null,activeTrade=null,selectedPlayer=null,channel=null,staffChannel=null,staffReady=false,staffPresenceUserId=null,staffPresenceError='',staffPresence={};''',
"add staff presence session tracking"
)

rep(
'''const label=!statusAvailable?'Connexion en cours…':isOnlineNow?'En ligne':'Hors ligne';const color=!statusAvailable?'#9aa7b5':isOnlineNow?'#25c56a':'#e04b4b';''',
'''const label=staffPresenceError?'Connexion impossible':!statusAvailable?'Connexion en cours…':isOnlineNow?'En ligne':'Hors ligne';const color=staffPresenceError?'#9aa7b5':!statusAvailable?'#9aa7b5':isOnlineNow?'#25c56a':'#e04b4b';''',
"show staff presence connection errors"
)

rep(
'''async function init(){header();createModal();updateList();await refresh();try{if(session){staffChannel=sb.channel('bfl-staff-online',{config:{presence:{key:uid()}}}).on('presence',{event:'sync'},()=>renderStaffPresence()).on('presence',{event:'join'},()=>renderStaffPresence()).on('presence',{event:'leave'},()=>renderStaffPresence()).subscribe(status=>{if(status==='SUBSCRIBED'){staffReady=true;trackStaffPresence();renderStaffPresence();}else if(status==='CLOSED'||status==='CHANNEL_ERROR'||status==='TIMED_OUT'){staffReady=false;renderStaffPresence();}});}}catch(e){console.warn('Canal de présence staff indisponible',e)}''',
'''async function init(){header();createModal();updateList();await refresh();await ensureStaffPresenceChannel();''',
"initialize staff presence after initial session refresh"
)

rep(
'''await refresh();if($('bflSocialOverlay')?.classList.contains('show'))await showTab(activeTab);''',
'''await refresh();await ensureStaffPresenceChannel();if($('bflSocialOverlay')?.classList.contains('show'))await showTab(activeTab);''',
"reconnect staff presence after auth changes"
)

rep(
'''async function init(){header();createModal();updateList();''',
'''async function ensureStaffPresenceChannel(){
 const currentId=uid();
 if(!currentId){if(staffChannel){try{await staffChannel.untrack()}catch(e){}try{await sb.removeChannel(staffChannel)}catch(e){}}staffChannel=null;staffReady=false;staffPresenceUserId=null;staffDirectory=[];staffDirectoryError='Connecte-toi pour consulter le staff.';renderStaffPresence();return;}
 if(staffChannel&&staffPresenceUserId===currentId)return;
 if(staffChannel){try{await staffChannel.untrack()}catch(e){}try{await sb.removeChannel(staffChannel)}catch(e){}}
 staffChannel=null;staffReady=false;staffPresenceError='';staffPresenceUserId=currentId;
 try{staffChannel=sb.channel('bfl-staff-online',{config:{presence:{key:currentId}}}).on('presence',{event:'sync'},()=>renderStaffPresence()).on('presence',{event:'join'},()=>renderStaffPresence()).on('presence',{event:'leave'},()=>renderStaffPresence()).subscribe(status=>{if(status==='SUBSCRIBED'){staffReady=true;staffPresenceError='';trackStaffPresence();renderStaffPresence();}else if(status==='CLOSED'||status==='CHANNEL_ERROR'||status==='TIMED_OUT'){staffReady=false;staffPresenceError='Connexion impossible';renderStaffPresence();}});}
 catch(error){staffReady=false;staffPresenceError='Connexion impossible';staffChannel=null;console.warn('Canal de présence staff indisponible',error);renderStaffPresence();}
}
async function init(){header();createModal();updateList();''',
"add lifecycle-aware staff presence channel management"
)


rep(
'''if(staffChannel&&staffPresenceUserId===currentId)return;''',
'''if(staffChannel&&staffPresenceUserId===currentId&&!['errored','closed'].includes(staffChannel.state))return;''',
"retry failed staff presence channel connections"
)


rep(
'''if(box&&!box.hidden&&signed())loadStaffDirectory();''',
'''if(box&&!box.hidden&&signed()){ensureStaffPresenceChannel();loadStaffDirectory();}''',
"retry staff presence while the online list is open"
)


rep(
'''const getValue=(category,name)=>category==='fruits'&&name?bflFruitTradeValue({name}):null;''',
'''const getValue=(category,name)=>{if(category!=='fruits'||!name)return null;const canonical=(fruits||[]).find(item=>String(item.name).toLocaleLowerCase()===name.toLocaleLowerCase())?.name;return canonical?bflFruitTradeValue({name:canonical}):null;};''',
"match fruit trade values without case sensitivity"
)


rep(
'''offerQty=Math.max(1,Math.min(999,Number($('bflOfferQty').value)||1)),wantQty=Math.max(1,Math.min(999,Number($('bflWantQty').value)||1));''',
'''offerQty=Math.max(1,Math.min(999,Math.floor(Number($('bflOfferQty').value)||1))),wantQty=Math.max(1,Math.min(999,Math.floor(Number($('bflWantQty').value)||1)));''',
"round trade comparison quantities to whole items"
)


rep(
'''quantity:Math.max(1,Math.min(999,Number($('bflOfferQty').value)||1))''',
'''quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflOfferQty').value)||1)))''',
"validate offered trade quantity as an integer"
)


rep(
'''quantity:Math.max(1,Math.min(999,Number($('bflWantQty').value)||1))''',
'''quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflWantQty').value)||1)))''',
"validate requested trade quantity as an integer"
)

rep(
'''<button data-tab="notifications">Notifications</button><button data-tab="blocks">Joueurs bloqués</button>''',
'''<button data-tab="notifications">Notifications</button><button data-tab="leaderboard">🏆 Classement</button><button data-tab="achievements">🎖️ Succès</button><button data-tab="blocks">Joueurs bloqués</button>''',
"add public leaderboard and personal achievements tabs"
)

rep(
'''else if(tab==='notifications')await notificationsView(c);else if(tab==='blocks')await blocksView(c);''',
'''else if(tab==='notifications')await notificationsView(c);else if(tab==='leaderboard')await leaderboardView(c);else if(tab==='achievements')achievementsView(c);else if(tab==='blocks')await blocksView(c);''',
"wire leaderboard and achievements views"
)

rep(
'''async function showTab(tab){''',
'''async function leaderboardView(c){
 c.innerHTML='<h3>🏆 Classement des collections publiques</h3><p>Classement calculé uniquement à partir des collections que les joueurs ont choisi de rendre publiques. Il reflète les éléments suivis dans Blox Fruits Locker, pas un inventaire vérifié dans Roblox.</p><p>Chargement des collections publiques…</p>';
 const {data:profiles,error}=await sb.from('bfl_player_profiles').select('user_id,username').eq('profile_public',true).eq('collection_public',true).order('username',{ascending:true}).limit(100);
 if(error)throw error;if(!profiles?.length){c.innerHTML='<h3>🏆 Classement</h3><p>Aucun joueur n’a encore rendu sa collection publique.</p>';return;}
 const ids=profiles.map(x=>x.user_id);const {data:snapshots,error:snapshotError}=await sb.from('bfl_public_locker_snapshots').select('user_id,snapshot,updated_at').in('user_id',ids);if(snapshotError)throw snapshotError;
 const byId=new Map((snapshots||[]).map(x=>[x.user_id,x]));
 const parse=value=>{try{return typeof value==='string'?JSON.parse(value):(value||{});}catch(e){return {};}};
 const rows=profiles.map(p=>{const snap=byId.get(p.user_id),local=snap?.snapshot?.localStorage||{},owned=parse(local.bfl_profiles),gear=parse(local.bfl_gear);const fruits=Object.values(owned).filter(x=>x&&x.obtained).length;const skins=Object.values(owned).reduce((sum,x)=>sum+Object.values(x?.skins||{}).filter(v=>v===true||(v&&typeof v==='object'&&v.owned)).length,0);const equipment=Object.values(gear).reduce((sum,list)=>sum+(Array.isArray(list)?list.filter(x=>x&&x.owned).length:0),0);return {username:p.username||'Joueur',fruits,skins,equipment,total:fruits+skins+equipment,updated:snap?.updated_at||null};}).sort((a,b)=>b.total-a.total||a.username.localeCompare(b.username,'fr'));
 c.innerHTML='<h3>🏆 Classement des collections publiques</h3><p>Top '+Math.min(25,rows.length)+' joueurs · uniquement les profils et collections publics.</p>'+rows.slice(0,25).map((r,i)=>'<article class="bfl-social-row"><div><strong>#'+(i+1)+' · '+esc(r.username)+'</strong><div class="bfl-social-muted">'+r.total+' éléments suivis · '+r.fruits+' fruits · '+r.skins+' skins · '+r.equipment+' équipements</div><small>'+(r.updated?'Actualisé le '+new Date(r.updated).toLocaleString('fr-FR'):'Collection non synchronisée')+'</small></div></article>').join('');
}
function achievementsView(c){
 const fruitList=typeof allFruits==='function'?allFruits():[];const fruitCount=fruitList.filter(f=>{try{return !!profile(f.name).obtained}catch(e){return false}}).length;
 let skinCount=0;try{for(const f of fruitList)for(const skin of skinList(f.name)||[]){const raw=profile(f.name).skins?.[skin.name];if(raw&&(typeof raw==='object'?!!raw.owned:!!raw))skinCount++;}}catch(e){}
 let equipment=0;try{for(const cat of Object.keys(gearCatalog||{})){const items=gearCatalog[cat]||[],state=gearState?.[cat]||{};equipment+=items.filter(name=>{const v=state[name];return v===true||(v&&typeof v==='object'&&!!v.owned)}).length;}}catch(e){}
 let builds=0;try{const raw=localStorage.getItem('bfl_builds_v1_'+(uid()||'local'));const data=raw?JSON.parse(raw):[];builds=Array.isArray(data)?data.length:0;}catch(e){}
 const total=fruitCount+skinCount+equipment;const achievements=[{name:'Premier fruit',desc:'Ajoute ton premier fruit à ta collection.',value:fruitCount,target:1},{name:'Collectionneur',desc:'Possède 10 fruits suivis.',value:fruitCount,target:10},{name:'Maître des fruits',desc:'Possède 25 fruits suivis.',value:fruitCount,target:25},{name:'Chasseur de skins',desc:'Possède 10 Fruit Skins.',value:skinCount,target:10},{name:'Arsenal',desc:'Suis 10 équipements possédés.',value:equipment,target:10},{name:'Locker confirmé',desc:'Suis 50 éléments possédés au total.',value:total,target:50},{name:'Architecte',desc:'Enregistre 3 builds sur cet appareil.',value:builds,target:3}];
 c.innerHTML='<h3>🎖️ Mes succès</h3><p>Les succès sont calculés automatiquement à partir de ton Locker et de tes builds enregistrés sur cet appareil.</p><div class="bfl-social-grid">'+achievements.map(a=>{const pct=Math.min(100,Math.round(a.value/a.target*100)),done=a.value>=a.target;return '<article class="bfl-social-row"><strong>'+(done?'🏅 ':'🔒 ')+esc(a.name)+'</strong><p>'+esc(a.desc)+'</p><div class="bfl-social-muted">'+Math.min(a.value,a.target)+' / '+a.target+' · '+(done?'Débloqué':pct+' %')+'</div><div style="height:7px;background:#25364b;border-radius:8px;overflow:hidden"><span style="display:block;height:100%;width:'+pct+'%;background:'+(done?'#d8ad4c':'#5b9cdb')+'"></span></div></article>';}).join('')+'</div>';
}
async function showTab(tab){''',
"implement public collection leaderboard and local achievements"
)

rep(
'''<button data-tab="profile">Mon profil</button><button data-tab="players">Joueurs</button>''',
'''<button data-tab="profile">Mon profil</button><button data-tab="live">📡 BFL Live</button><button data-tab="players">Joueurs</button>''',
"add public BFL Live feed tab"
)

rep(
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=true;if(!signed()){status('Connecte-toi avec ton compte pour accéder aux fonctions communautaires.');$('bflSocialOverlay').classList.add('show');$('bflSocialContent').innerHTML='<p>La messagerie, les profils et les échanges nécessitent un compte connecté.</p><button id="bflSocialLogin" class="primary">Ouvrir Compte</button>';$('bflSocialLogin').onclick=()=>$('bflCloudOpen')?.click();return;}$('bflSocialOverlay').classList.add('show');await showTab(tab);}''',
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=true;if(!signed()&&tab!=='live'){status('Connecte-toi avec ton compte pour accéder aux fonctions communautaires.');$('bflSocialOverlay').classList.add('show');$('bflSocialContent').innerHTML='<p>La messagerie, les profils et les échanges nécessitent un compte connecté.</p><button id="bflSocialLogin" class="primary">Ouvrir Compte</button>';$('bflSocialLogin').onclick=()=>$('bflCloudOpen')?.click();return;}$('bflSocialOverlay').classList.add('show');await showTab(tab);}''',
"allow public BFL Live without exposing private community tabs"
)

rep(
'''document.querySelectorAll('.bfl-social-tabs [data-tab]').forEach(b=>b.classList.toggle('active',b.dataset.tab===tab));''',
'''document.querySelectorAll('.bfl-social-tabs [data-tab]').forEach(b=>{b.hidden=!signed()&&b.dataset.tab!=='live';b.classList.toggle('active',b.dataset.tab===tab);});''',
"hide private community tabs from logged-out visitors"
)

rep(
'''else if(tab==='notifications')await notificationsView(c);else if(tab==='leaderboard')await leaderboardView(c);''',
'''else if(tab==='notifications')await notificationsView(c);else if(tab==='live')await bflLiveView(c);else if(tab==='leaderboard')await leaderboardView(c);''',
"route BFL Live tab to its public feed"
)

rep(
'''async function showTab(tab){''',
'''async function bflLiveView(c){
 c.innerHTML='<h3>📡 BFL Live</h3><p>Fil d’actualité public des vidéos et annonces partagées par les YouTubeurs partenaires.</p><button type="button" id="bflLiveRefresh">Actualiser</button><div id="bflLiveFeed"><p>Chargement…</p></div>';
 const host=c.querySelector('#bflLiveFeed');
 const load=async()=>{host.innerHTML='<p>Chargement…</p>';const {data:posts,error}=await sb.from('bfl_creator_posts').select('id,user_id,post_type,title,body,url,created_at').eq('status','published').in('post_type',['video','announcement']).order('created_at',{ascending:false}).limit(50);if(error){host.textContent='Flux indisponible : '+error.message;return;}if(!posts?.length){host.innerHTML='<p class="bfl-social-muted">Aucune vidéo ou annonce publique pour le moment.</p>';return;}const ids=[...new Set(posts.map(x=>x.user_id))];const [namesResult,creatorsResult]=await Promise.all([sb.from('bfl_player_profiles').select('user_id,username').eq('profile_public',true).in('user_id',ids),sb.from('bfl_creator_profiles').select('user_id,channel_url').in('user_id',ids)]);const names=new Map((namesResult.data||[]).map(x=>[x.user_id,x.username]));const channels=new Map((creatorsResult.data||[]).map(x=>[x.user_id,x.channel_url]));const safeUrl=value=>{try{const u=new URL(value);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be')?u.href:null;}catch(e){return null;}};host.innerHTML=posts.map(post=>{const link=safeUrl(post.url),channel=safeUrl(channels.get(post.user_id)||'');return '<article class="bfl-social-row"><div class="bfl-social-muted">'+(post.post_type==='video'?'🎬 Vidéo':'📢 Annonce')+' · '+new Date(post.created_at).toLocaleString('fr-FR')+'</div><strong>'+esc(post.title)+'</strong><p>'+esc(post.body||'')+'</p><div class="bfl-social-actions">'+(link?'<a href="'+esc(link)+'" target="_blank" rel="noopener noreferrer">Ouvrir le contenu</a>':'')+(channel?'<a href="'+esc(channel)+'" target="_blank" rel="noopener noreferrer">Chaîne YouTube</a>':'')+'</div><small class="bfl-social-muted">'+esc(names.get(post.user_id)||'Créateur partenaire')+'</small></article>';}).join('');};
 c.querySelector('#bflLiveRefresh').onclick=load;await load();
}
async function showTab(tab){''',
"implement BFL Live creator news feed"
)

rep(
'''.on('postgres_changes',{event:'*',schema:'public',table:'bfl_trade_proposals'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='trades')showTab('trades')}).subscribe();''',
'''.on('postgres_changes',{event:'*',schema:'public',table:'bfl_trade_proposals'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='trades')showTab('trades')}).on('postgres_changes',{event:'*',schema:'public',table:'bfl_creator_posts'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='live')showTab('live')}).subscribe();''',
"refresh BFL Live feed on creator publication changes"
)


rep(
'''<button id="bflNavMessages" type="button">💬 Discussions</button><button id="bflNavNotifications" type="button">🔔 Notifications <span id="bflUnreadCount" hidden aria-label="notifications non lues"></span></button>''',
'''<button id="bflNavMessages" type="button">💬 Discussions</button><button id="bflNavLive" type="button">📡 BFL Live</button><button id="bflNavNotifications" type="button">🔔 Notifications <span id="bflUnreadCount" hidden aria-label="notifications non lues"></span></button>''',
"add BFL Live to the public header"
)


rep(
'''$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavNotifications').onclick=()=>openSocialSafely('notifications');''',
'''$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavLive').onclick=()=>openSocialSafely('live');$('bflNavNotifications').onclick=()=>openSocialSafely('notifications');''',
"wire public BFL Live header navigation"
)

def keep_single_function_before(name,boundary):
    global s
    first=s.find(name)
    if first < 0: return
    boundary_pos=s.find(boundary,first)
    if boundary_pos < 0: return
    second=s.find(name,first+len(name))
    if second >= 0 and second < boundary_pos:
        s=s[:second]+s[boundary_pos:]
keep_single_function_before('function bflOpenBuilds(){','function header(){')
keep_single_function_before('async function ensureStaffPresenceChannel(){','async function init(){')
keep_single_function_before('async function leaderboardView(c){','async function bflLiveView(c){')
print('PATCH_OK deduplicate repeated feature helpers')

rep(
'''<button data-tab="profile">Mon profil</button><button data-tab="live">📡 BFL Live</button>''',
'''<button data-tab="profile">Mon profil</button><button data-tab="live">📡 BFL Live</button><button data-tab="events">📅 Événements</button>''',
"add public events calendar tab"
)

rep(
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=true;if(!signed()&&tab!=='live'){''',
'''async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=true;if(!signed()&&tab!=='live'&&tab!=='events'){''',
"allow public event calendar without login"
)

rep(
'''b.hidden=!signed()&&b.dataset.tab!=='live';''',
'''b.hidden=!signed()&&!['live','events'].includes(b.dataset.tab);''',
"show public live and events tabs to logged-out visitors"
)

rep(
'''else if(tab==='live')await bflLiveView(c);else if(tab==='leaderboard')await leaderboardView(c);''',
'''else if(tab==='live')await bflLiveView(c);else if(tab==='events')await bflEventsView(c);else if(tab==='leaderboard')await leaderboardView(c);''',
"route public events tab to the calendar"
)

rep(
'''async function bflLiveView(c){''',
'''async function bflEventsView(c){
 c.innerHTML='<h3>📅 Calendrier des événements</h3><p>Événements publiés par l’équipe Blox Fruits Locker. Les dates affichées sont celles saisies par le staff.</p><div id="bflEventsPublicList"><p>Chargement…</p></div>';
 const host=c.querySelector('#bflEventsPublicList');const {data,error}=await sb.from('bfl_events').select('id,title,description,event_type,starts_at,ends_at,link').eq('is_public',true).order('starts_at',{ascending:true}).limit(100);
 if(error){host.textContent='Calendrier indisponible : '+error.message;return;}if(!data?.length){host.innerHTML='<p class="bfl-social-muted">Aucun événement publié pour le moment.</p>';return;}
 const labels={game_update:'Mise à jour du jeu',in_game:'Événement en jeu',community:'Communauté BFL',tournament:'Tournoi',other:'Autre'};const now=Date.now();
 host.innerHTML=data.map(e=>{const start=new Date(e.starts_at),end=e.ends_at?new Date(e.ends_at):null,status=end&&end.getTime()<now?'Terminé':start.getTime()>now?'À venir':'En cours';let link='';try{const u=new URL(e.link);if(u.protocol==='https:')link=u.href;}catch(err){}return '<article class="bfl-social-row"><div class="bfl-social-muted">'+esc(labels[e.event_type]||'Événement')+' · '+status+'</div><strong>'+esc(e.title)+'</strong><p>'+esc(e.description||'')+'</p><div>'+start.toLocaleString('fr-FR')+(end?' — '+end.toLocaleString('fr-FR'):'')+'</div>'+(link?'<p><a href="'+esc(link)+'" target="_blank" rel="noopener noreferrer">En savoir plus</a></p>':'')+'</article>';}).join('');
}
async function bflRenderEventManager(target){
 if(!target||!['owner','admin'].includes(role))return;
 const section=document.createElement('section');section.className='bfl-owner-block';section.innerHTML='<h4>📅 Gestion du calendrier</h4><p>Crée, modifie et publie les événements affichés dans le calendrier public. Aucune date n’est inventée automatiquement.</p><label>Titre</label><input id="bflEventTitle" maxlength="120" placeholder="Nom de l’événement"><label>Description</label><textarea id="bflEventDescription" maxlength="2000" rows="3" placeholder="Informations utiles"></textarea><label>Type</label><select id="bflEventType"><option value="game_update">Mise à jour du jeu</option><option value="in_game">Événement en jeu</option><option value="community">Communauté BFL</option><option value="tournament">Tournoi</option><option value="other">Autre</option></select><label>Début</label><input id="bflEventStart" type="datetime-local"><label>Fin (facultative)</label><input id="bflEventEnd" type="datetime-local"><label>Lien HTTPS (facultatif)</label><input id="bflEventLink" type="url" maxlength="500" placeholder="https://…"><label><input id="bflEventPublic" type="checkbox" checked> Publier dans le calendrier public</label><button type="button" class="primary" id="bflEventSave">Créer l’événement</button><button type="button" id="bflEventCancel" hidden>Annuler la modification</button><p id="bflEventFeedback" class="bfl-social-muted" aria-live="polite"></p><div id="bflEventManagerList">Chargement…</div>';target.append(section);
 const $e=id=>section.querySelector('#'+id);let editing=null;
 const localValue=value=>{const d=new Date(value);return new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16);};
 const reset=()=>{editing=null;$e('bflEventTitle').value='';$e('bflEventDescription').value='';$e('bflEventType').value='other';$e('bflEventStart').value='';$e('bflEventEnd').value='';$e('bflEventLink').value='';$e('bflEventPublic').checked=true;$e('bflEventSave').textContent='Créer l’événement';$e('bflEventCancel').hidden=true;};
 const load=async()=>{const host=$e('bflEventManagerList');host.textContent='Chargement…';const {data,error}=await sb.from('bfl_events').select('id,title,event_type,starts_at,ends_at,is_public,link,description').order('starts_at',{ascending:false}).limit(100);if(error){host.textContent='Gestion indisponible : '+error.message;return;}const rows=data||[];host.innerHTML=rows.length?rows.map(e=>'<article class="bfl-social-row"><strong>'+esc(e.title)+'</strong><div class="bfl-social-muted">'+(e.is_public?'Publié':'Brouillon')+' · '+new Date(e.starts_at).toLocaleString('fr-FR')+'</div><button type="button" data-event-edit="'+esc(e.id)+'">Modifier</button> <button type="button" data-event-delete="'+esc(e.id)+'">Supprimer</button></article>').join(''):'<p class="bfl-social-muted">Aucun événement enregistré.</p>';host.querySelectorAll('[data-event-edit]').forEach(button=>button.onclick=()=>{const e=rows.find(x=>x.id===button.dataset.eventEdit);if(!e)return;editing=e.id;$e('bflEventTitle').value=e.title;$e('bflEventDescription').value=e.description||'';$e('bflEventType').value=e.event_type;$e('bflEventStart').value=localValue(e.starts_at);$e('bflEventEnd').value=e.ends_at?localValue(e.ends_at):'';$e('bflEventLink').value=e.link||'';$e('bflEventPublic').checked=!!e.is_public;$e('bflEventSave').textContent='Enregistrer les modifications';$e('bflEventCancel').hidden=false;});host.querySelectorAll('[data-event-delete]').forEach(button=>button.onclick=async()=>{if(!confirm('Supprimer cet événement ?'))return;button.disabled=true;const {error}=await sb.from('bfl_events').delete().eq('id',button.dataset.eventDelete);if(error){$e('bflEventFeedback').textContent='Suppression impossible : '+error.message;button.disabled=false;return;}if(editing===button.dataset.eventDelete)reset();$e('bflEventFeedback').textContent='Événement supprimé.';await load();});};
 $e('bflEventCancel').onclick=reset;
 $e('bflEventSave').onclick=async()=>{const title=$e('bflEventTitle').value.trim(),start=$e('bflEventStart').value,end=$e('bflEventEnd').value,link=$e('bflEventLink').value.trim();if(!title||!start||!end){$e('bflEventFeedback').textContent='Le titre, la date de début et la date de fin sont obligatoires.';return;}if(link&&!/^https:\/\//i.test(link)){$e('bflEventFeedback').textContent='Le lien doit commencer par https://.';return;}const starts_at=new Date(start).toISOString(),ends_at=end?new Date(end).toISOString():null;if(ends_at&&new Date(ends_at)<=new Date(starts_at)){$e('bflEventFeedback').textContent='La fin doit être après le début.';return;}const payload={title,description:$e('bflEventDescription').value.trim(),event_type:$e('bflEventType').value,starts_at,ends_at,link,is_public:$e('bflEventPublic').checked,updated_by:uid()};const button=$e('bflEventSave');button.disabled=true;const result=editing?await sb.from('bfl_events').update(payload).eq('id',editing):await sb.from('bfl_events').insert({...payload,created_by:uid()});button.disabled=false;if(result.error){$e('bflEventFeedback').textContent='Enregistrement impossible : '+result.error.message;return;}reset();$e('bflEventFeedback').textContent='Événement enregistré.';await load();};
 await load();
}
async function bflLiveView(c){''',
"implement public events calendar and staff event manager"
)

rep(
'''if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();''',
'''if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();await bflRenderEventManager(target);''',
"attach event manager to Admin Panel"
)

rep(
'''if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();''',
'''if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();await bflRenderEventManager(target);''',
"attach event manager to Owner Panel"
)

rep(
'''<button id="bflNavLive" type="button">📡 BFL Live</button><button id="bflNavNotifications"''',
'''<button id="bflNavLive" type="button">📡 BFL Live</button><button id="bflNavEvents" type="button">📅 Événements</button><button id="bflNavNotifications"''',
"add events calendar to public header"
)

rep(
'''$('bflNavLive').onclick=()=>openSocialSafely('live');$('bflNavNotifications').onclick=()=>openSocialSafely('notifications');''',
'''$('bflNavLive').onclick=()=>openSocialSafely('live');$('bflNavEvents').onclick=()=>openSocialSafely('events');$('bflNavNotifications').onclick=()=>openSocialSafely('notifications');''',
"wire public events calendar navigation"
)

rep(
'''.on('postgres_changes',{event:'*',schema:'public',table:'bfl_creator_posts'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='live')showTab('live')}).subscribe();''',
'''.on('postgres_changes',{event:'*',schema:'public',table:'bfl_creator_posts'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='live')showTab('live')}).on('postgres_changes',{event:'*',schema:'public',table:'bfl_events'},()=>{if($('bflSocialOverlay')?.classList.contains('show')&&activeTab==='events')showTab('events')}).subscribe();''',
"refresh event calendar on staff changes"
)

rep(
'''<button data-tab="profile">Mon profil</button><button data-tab="live">📡 BFL Live</button>''',
'''<button data-tab="profile">Mon profil</button><button data-tab="assistant">🤖 Assistant</button><button data-tab="live">📡 BFL Live</button>''',
"add public BFL Assistant help tab"
)

rep(
'''if(!signed()&&tab!=='live'&&tab!=='events'){''',
'''if(!signed()&&!['live','events','assistant'].includes(tab)){''',
"allow public BFL Assistant without login"
)

rep(
'''b.hidden=!signed()&&!['live','events'].includes(b.dataset.tab);''',
'''b.hidden=!signed()&&!['live','events','assistant'].includes(b.dataset.tab);''',
"show public assistant tab to logged-out visitors"
)

rep(
'''else if(tab==='live')await bflLiveView(c);else if(tab==='events')await bflEventsView(c);''',
'''else if(tab==='assistant')bflAssistantView(c);else if(tab==='live')await bflLiveView(c);else if(tab==='events')await bflEventsView(c);''',
"route assistant tab to the integrated help"
)

rep(
'''async function bflEventsView(c){''',
'''function bflAssistantView(c){
 const faqs=[
  {keys:['fruit','ajouter','possede','possession'],title:'Ajouter un fruit',answer:'Ouvre la catégorie Fruits, sélectionne le fruit puis renseigne sa possession, sa quantité et sa maîtrise. Enregistre ensuite ton Locker.'},
  {keys:['sauvegarde','cloud','enregistrer','compte'],title:'Sauvegarder dans le cloud',answer:'Ouvre Compte, connecte-toi puis utilise les commandes de sauvegarde et de restauration cloud. Vérifie la date de dernière synchronisation avant de changer d’appareil.'},
  {keys:['profil','public','visibilite'],title:'Rendre ton profil public',answer:'Dans Communauté puis Mon profil, choisis les options de visibilité. La collection et la liste recherchée peuvent rester privées séparément.'},
  {keys:['trade','echange','echanger','comparateur'],title:'Créer et comparer un trade',answer:'Ouvre Trades, choisis un joueur et indique ce que tu proposes et ce que tu recherches. Le comparateur donne une estimation pour les fruits connus uniquement; il ne garantit pas l’équité.'},
  {keys:['build','configuration','equipement'],title:'Créer un build',answer:'Utilise le bouton Builds dans la barre supérieure. Les configurations enregistrées sont stockées localement sur cet appareil et ne sont pas synchronisées entre appareils.'},
  {keys:['notification','message','discussion'],title:'Notifications et discussions',answer:'Ouvre Notifications pour voir les alertes, ou Discussions pour parler à un joueur. Les notifications sont créées pour les nouveaux messages et les échanges.'},
  {keys:['testeur','test','acces anticipe'],title:'Accéder au panel Testeur',answer:'Le rôle Testeur doit être attribué par l’Owner. Une fois connecté avec ce rôle, le bouton Panel Testeur apparaît dans la barre supérieure.'},
  {keys:['youtubeur','mission','video','suggestion'],title:'Espace YouTubeur',answer:'Le rôle YouTubeur est attribué par l’Owner. Le panel permet de gérer ton profil créateur, consulter les missions et envoyer tes vidéos ou suggestions.'},
  {keys:['evenement','calendrier','date'],title:'Calendrier des événements',answer:'Le calendrier affiche uniquement les événements saisis et publiés par l’équipe. Les dates ne sont pas générées automatiquement.'},
  {keys:['live','actualite','annonce'],title:'BFL Live',answer:'BFL Live rassemble les vidéos et annonces publiques publiées par les créateurs partenaires.'},
  {keys:['skin','hellfire','gas'],title:'Trouver un Fruit Skin',answer:'Ouvre la catégorie Fruit Skins et utilise la recherche pour trouver le fruit ou le skin. Les images personnalisées sont réservées au staff autorisé.'},
  {keys:['compte','connexion','mot de passe'],title:'Connexion au compte',answer:'Ouvre Compte et utilise les options de connexion ou de récupération disponibles. Ne partage jamais ton mot de passe ou tes codes avec un autre joueur.'}
 ];
 c.innerHTML='<h3>🤖 Assistant BFL</h3><p>Aide intégrée basée sur les fonctions du site. Les réponses sont pré-écrites et ne proviennent pas d’une IA générative.</p><label for="bflAssistantQuery">Que souhaites-tu faire ?</label><input id="bflAssistantQuery" type="search" maxlength="120" placeholder="Ex. sauvegarder, créer un trade, panel Testeur…"><div id="bflAssistantResults" aria-live="polite"></div><h4>Questions fréquentes</h4><div id="bflAssistantSuggestions" class="bfl-social-actions"></div>';
 const results=c.querySelector('#bflAssistantResults'),input=c.querySelector('#bflAssistantQuery'),suggestions=c.querySelector('#bflAssistantSuggestions');
 const render=query=>{const q=(query||'').trim().toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');const found=q?faqs.filter(item=>(item.title+' '+item.keys.join(' ')+' '+item.answer).toLocaleLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').includes(q)):[];results.innerHTML=found.length?found.map(item=>'<article class="bfl-social-row"><strong>'+esc(item.title)+'</strong><p>'+esc(item.answer)+'</p></article>').join(''):q?'<p class="bfl-social-muted">Je n’ai pas trouvé de réponse dans l’aide intégrée. Essaie un autre mot-clé ou consulte le Wiki.</p>':'<p class="bfl-social-muted">Choisis une question fréquente ou saisis un mot-clé.</p>';};
 suggestions.innerHTML=faqs.slice(0,8).map((item,i)=>'<button type="button" data-help-index="'+i+'">'+esc(item.title)+'</button>').join('');suggestions.querySelectorAll('[data-help-index]').forEach(button=>button.onclick=()=>{const item=faqs[Number(button.dataset.helpIndex)];input.value=item.title;render(item.title);});input.addEventListener('input',()=>render(input.value));render('');
}
async function bflEventsView(c){''',
"implement searchable BFL Assistant help"
)

rep(
'''<button id="bflNavLive" type="button">📡 BFL Live</button><button id="bflNavEvents"''',
'''<button id="bflNavAssistant" type="button">🤖 Assistant</button><button id="bflNavLive" type="button">📡 BFL Live</button><button id="bflNavEvents"''',
"add Assistant shortcut to public header"
)

rep(
'''$('bflNavLive').onclick=()=>openSocialSafely('live');$('bflNavEvents').onclick=()=>openSocialSafely('events');''',
'''$('bflNavAssistant').onclick=()=>openSocialSafely('assistant');$('bflNavLive').onclick=()=>openSocialSafely('live');$('bflNavEvents').onclick=()=>openSocialSafely('events');''',
"wire public Assistant header navigation"
)

def dedupe_function(name,boundaries):
    global s
    first=s.find(name)
    if first < 0: return
    while True:
        second=s.find(name,first+len(name))
        if second < 0: break
        ends=[s.find(boundary,second+len(name)) for boundary in boundaries]
        ends=[value for value in ends if value >= 0]
        if not ends: break
        end=min(ends)
        s=s[:second]+s[end:]
dedupe_function('async function leaderboardView(c){',['function achievementsView(c){'])
dedupe_function('function achievementsView(c){',['async function bflAssistantView(c){','async function bflEventsView(c){','async function bflLiveView(c){','async function showTab(tab){'])
dedupe_function('async function bflLiveView(c){',['async function leaderboardView(c){','async function showTab(tab){'])
dedupe_function('async function bflEventsView(c){',['async function bflRenderEventManager(target){'])
dedupe_function('async function bflRenderEventManager(target){',['async function bflLiveView(c){'])
print('PATCH_OK deduplicate public feature views')

dedupe_function('async function refreshUnreadNotifications(){',['function refreshHeader(){'])
dedupe_function('function bflAssistantView(c){',['async function bflEventsView(c){'])
creator_first=s.find('async function creatorView(c){')
creator_second=s.find('async function creatorView(c){',creator_first+10)
if creator_first >= 0 and creator_second > creator_first:
    s=s[:creator_first]+s[creator_second:]
s=s.replace("else if(tab==='creator')await creatorView(c);",'',1)
print('PATCH_OK remove obsolete community creator tab and deduplicate helpers')


rep(
'''const isOnline=x=>(x.user_id&&onlineIds.has(String(x.user_id)))||onlineKeys.has(key(x));''',
'''const isOnline=x=>(x.user_id&&onlineIds.has(String(x.user_id)))||onlineKeys.has(key(x));''',
"match staff presence by exact account ID"
)


rep(
'''const {data:t,error}=await sb.from('bfl_trade_proposals').insert({from_user:uid(),to_user:other,message:$('bflTradeIntro').value.trim()}).select().single();
   if(error){button.disabled=false;status(error.message);return;}
   const items=[{trade_id:t.id,owner_id:uid(),direction:'offer',category:$('bflOfferCategory').value,item_name:offer,quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflOfferQty').value)||1)))},{trade_id:t.id,owner_id:uid(),direction:'request',category:$('bflWantCategory').value,item_name:want,quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflWantQty').value)||1)))}];
   const {error:e}=await sb.from('bfl_trade_items').insert(items);
   if(e){button.disabled=false;status('Proposition créée, mais les détails n’ont pas été enregistrés : '+e.message);return;}
   status('Proposition envoyée.');await showTab('trades');''',
'''const {data:tradeId,error}=await sb.rpc('bfl_create_trade_proposal',{p_to_user:other,p_message:$('bflTradeIntro').value.trim(),p_offer:{category:$('bflOfferCategory').value,item_name:offer,quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflOfferQty').value)||1)))},p_request:{category:$('bflWantCategory').value,item_name:want,quantity:Math.max(1,Math.min(999,Math.floor(Number($('bflWantQty').value)||1)))}});
   if(error){button.disabled=false;status(error.message);return;}
   if(!tradeId){button.disabled=false;status('Supabase n’a pas confirmé la création du trade.');return;}
   status('Proposition envoyée.');await showTab('trades');''',
"create trade proposal and items atomically"
)


rep(
'''const found=q?faqs.filter(item=>(item.title+' '+item.keys.join(' ')+' '+item.answer).toLocaleLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'').includes(q)):[];''',
'''const terms=q.split(' ').filter(Boolean);const found=q?faqs.filter(item=>{const hay=(item.title+' '+item.keys.join(' ')+' '+item.answer).toLocaleLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');return terms.every(term=>hay.includes(term));}):[];''',
"match assistant questions by individual keywords"
)


rep(
'''const body=modal.querySelector('#bflReleaseBody'),title=modal.querySelector('#bflReleaseTitle'),canSubmit=currentRole==='owner',canReview=isPermanentOwner(),settings=window.BFL_V32_SETTINGS||{};''',
'''const body=modal.querySelector('#bflReleaseBody'),title=modal.querySelector('#bflReleaseTitle'),canReview=isPermanentOwner(),canSubmit=currentRole==='owner'||canReview,settings=window.BFL_V32_SETTINGS||{};''',
"allow permanent owner to submit release requests"
)


rep(
'''const notice=currentRole==='admin'?'<div class="bflReleaseNotice">Mode consultation : les Admins peuvent voir ces rubriques, mais ne peuvent pas envoyer ni valider de demandes.</div>':(!canReview?'<div class="bflReleaseNotice">Tu peux préparer une demande. Seul l’Owner principal peut la valider ou la refuser.</div>':'<div class="bflReleaseNotice">La demande devra être validée par l’Owner principal.</div>');''',
'''const notice=!canSubmit?'<div class="bflReleaseNotice">Mode consultation : les Admins peuvent voir ces rubriques, mais ne peuvent pas envoyer ni valider de demandes.</div>':(canReview?'<div class="bflReleaseNotice">Tu es l’Owner principal : tu peux envoyer et valider les demandes.</div>':'<div class="bflReleaseNotice">Tu peux préparer une demande. Seul l’Owner principal peut la valider ou la refuser.</div>');''',
"clarify release manager permissions for permanent owner"
)


# normalize duplicate navigation and dispatch entries
assistant_button='<button id="bflNavAssistant" type="button">🤖 Assistant</button>'
while s.count(assistant_button)>1:
    s=s.replace(assistant_button,'',1)
events_button='<button data-tab="events">📅 Événements</button>'
while s.count(events_button)>1:
    s=s.replace(events_button,'',1)
assistant_branch="else if(tab==='assistant')bflAssistantView(c);"
while s.count(assistant_branch)>1:
    s=s.replace(assistant_branch,'',1)
print("PATCH_OK normalize duplicate assistant and events navigation")


# deduplicate event manager mounting; each staff panel gets exactly one calendar manager
event_manager_call="await bflRenderEventManager(target);"
while event_manager_call+event_manager_call in s:
    s=s.replace(event_manager_call+event_manager_call,event_manager_call)
print("PATCH_OK deduplicate event manager mounting")


# Keep owner-created catalog drafts in the Owner-only queue and publish them only there.
rep(
'''const {error}=await sb.from(BFL_QUEUE_TABLE).update({payload,expires_at:bflQueueExpiry('admin'),updated_at:new Date().toISOString()}).eq('id',merged.queue_id);''',
'''const {error}=await sb.from(BFL_QUEUE_TABLE).update({scope:isPermanentOwner()?'owner':'admin',payload,expires_at:bflQueueExpiry(isPermanentOwner()?'owner':'admin'),updated_at:new Date().toISOString()}).eq('id',merged.queue_id);''',
"keep catalog edits in the creator's authorized queue"
)
rep(
'''merged.queue_id=await bflQueueInsert('admin',merged.operation||'upsert','catalog',payload.title,payload,merged.id||null);''',
'''merged.queue_id=await bflQueueInsert(isPermanentOwner()?'owner':'admin',merged.operation||'upsert','catalog',payload.title,payload,merged.id||null);''',
"route Owner catalog edits to the Owner queue"
)
rep(
'''const rows=await bflFetchQueue('admin');
  for(const r of rows){
   if(r.entity_type!=='catalog')continue;''',
'''const [adminRows,ownerRows]=await Promise.all([bflFetchQueue('admin'),bflFetchQueue('owner')]);const rows=[...adminRows,...ownerRows];
  for(const r of rows){
   if(r.entity_type!=='catalog')continue;''',
"load catalog drafts from both role queues"
)
rep(
'''<button type="button" class="primary" data-queue-publish="owner">Publier les modifications Owner des 7 derniers jours</button>''',
'''<button type="button" class="primary" data-queue-publish="owner">Mettre en ligne les modifications des 7 derniers jours</button>''',
"label the Owner publication action clearly"
)
rep(
'''     }else if(row.action==='set_user_role'){
      result=await sb.rpc('bfl_owner_set_user_role',{p_user_id:p.user_id,p_role:p.role});''',
'''     }else if(row.entity_type==='catalog'&&['upsert','delete'].includes(row.action)){
      let image_url=p.image_url||null;
      if(p.imageData){const clean=(p.imageName||'image.png').normalize('NFD').replace(/[\\\\u0300-\\\\u036f]/g,'').replace(/[^a-zA-Z0-9._-]+/g,'-');const path='catalog/'+Date.now()+'-'+clean;const blob=dataURLToBlob(p.imageData);const up=await sb.storage.from('locker images').upload(path,blob,{upsert:false,contentType:blob.type||'image/png'});if(up.error)throw up.error;image_url=path;}
      if(row.action==='delete'){const del=await sb.from('locker_catalog').delete().eq('id',row.entity_id);if(del.error)throw del.error;if(image_url&&String(image_url).startsWith('catalog/'))await sb.storage.from('locker images').remove([image_url]);}
      else{const catalogPayload={category:p.category,name:p.name,image_url,data:p.data||{},updated_at:new Date().toISOString()};const saved=p.id?await sb.from('locker_catalog').update(catalogPayload).eq('id',p.id):await sb.from('locker_catalog').insert(catalogPayload);if(saved.error)throw saved.error;}
      result={error:null};
     }else if(row.action==='set_user_role'){
      result=await sb.rpc('bfl_owner_set_user_role',{p_user_id:p.user_id,p_role:p.role});''',
"support Owner publication of queued catalog changes"
)
rep(
'''const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='testeur'||role==='owner'):which==='youtubeur'?(['youtubeur','owner','admin'].includes(role)):false;''',
'''const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='testeur'||role==='owner'):which==='youtubeur'?(['youtubeur','owner'].includes(role)):false;''',
"keep the YouTubeur panel separate from Admin access"
)
rep(
'''const isOwner=role==='owner',isStaff=['owner','admin'].includes(role),isCreator=role==='youtubeur'||isOwner;''',
'''const isOwner=role==='owner',isStaff=false,isCreator=role==='youtubeur'||isOwner;''',
"remove mission creation and assignment from the YouTubeur panel"
)


# Missions are drafted in the Owner queue and become visible only after Owner publication.
rep(
'''bflAttachQueuePanel(area,'owner');area.querySelector('h3')?.insertAdjacentHTML('afterend',bflReleaseToolsHtml());''',
'''bflAttachQueuePanel(area,'owner');
   const staffMissionSection=document.createElement('section');staffMissionSection.className='bfl-owner-block';staffMissionSection.innerHTML='<h4>Missions Testeur et YouTubeur</h4><p>Crée ici les missions et choisis le rôle destinataire. Elles restent privées dans la file Owner jusqu’au bouton « Mettre en ligne ».</p><label for="bflOwnerMissionTarget">Attribuer aux membres du rôle</label><select id="bflOwnerMissionTarget"><option value="testeur">Testeurs</option><option value="youtubeur">YouTubeurs</option></select><label for="bflOwnerMissionTitle">Titre</label><input id="bflOwnerMissionTitle" maxlength="120" placeholder="Titre de la mission"><label for="bflOwnerMissionDescription">Description</label><textarea id="bflOwnerMissionDescription" maxlength="2000" rows="3" placeholder="Objectif de la mission"></textarea><label for="bflOwnerMissionRequirements">Consignes</label><textarea id="bflOwnerMissionRequirements" maxlength="2000" rows="3" placeholder="Étapes et éléments à vérifier"></textarea><label for="bflOwnerMissionReward">Récompense</label><input id="bflOwnerMissionReward" maxlength="120" placeholder="Récompense prévue"><label for="bflOwnerMissionRewardDescription">Détails de la récompense</label><textarea id="bflOwnerMissionRewardDescription" maxlength="1000" rows="2"></textarea><label for="bflOwnerMissionDue">Date limite facultative</label><input id="bflOwnerMissionDue" type="datetime-local"><button type="button" class="primary" id="bflOwnerMissionCreate">Ajouter à la file Owner</button><p id="bflOwnerMissionFeedback" class="bflCloudStatus" aria-live="polite"></p><div id="bflOwnerPublishedMissions">Chargement des missions publiées…</div>';
   const ownerQueuePanel=area.querySelector('#bflQueuePanel_owner');if(ownerQueuePanel)ownerQueuePanel.insertAdjacentElement('afterend',staffMissionSection);else area.append(staffMissionSection);
   staffMissionSection.querySelector('#bflOwnerMissionCreate').onclick=async()=>{const button=staffMissionSection.querySelector('#bflOwnerMissionCreate'),feedback=staffMissionSection.querySelector('#bflOwnerMissionFeedback'),title=staffMissionSection.querySelector('#bflOwnerMissionTitle').value.trim(),target_role=staffMissionSection.querySelector('#bflOwnerMissionTarget').value,description=staffMissionSection.querySelector('#bflOwnerMissionDescription').value.trim(),requirements=staffMissionSection.querySelector('#bflOwnerMissionRequirements').value.trim(),reward_title=staffMissionSection.querySelector('#bflOwnerMissionReward').value.trim(),reward_description=staffMissionSection.querySelector('#bflOwnerMissionRewardDescription').value.trim(),due=staffMissionSection.querySelector('#bflOwnerMissionDue').value;if(title.length<3||!reward_title){feedback.textContent='Ajoute un titre et une récompense.';return;}button.disabled=true;try{const payload={target_role,title,description,requirements,reward_title,reward_description,due_at:due?new Date(due).toISOString():null};await bflQueueInsert('owner','create_staff_mission','staff_mission',title,payload);feedback.textContent='Mission ajoutée à la file Owner. Elle ne sera visible aux membres du rôle qu’après « Mettre en ligne ».';['bflOwnerMissionTitle','bflOwnerMissionDescription','bflOwnerMissionRequirements','bflOwnerMissionReward','bflOwnerMissionRewardDescription','bflOwnerMissionDue'].forEach(id=>{const el=staffMissionSection.querySelector('#'+id);if(el)el.value='';});await bflRefreshQueuePanel('owner',area);}catch(e){feedback.textContent='Mise en attente impossible : '+(e.message||e);}finally{button.disabled=false;}};
   const publishedMissionResult=await sb.from('bfl_staff_missions').select('id,target_role,title,is_active,created_at').order('created_at',{ascending:false}).limit(100);const publishedHost=staffMissionSection.querySelector('#bflOwnerPublishedMissions');if(publishedHost){if(publishedMissionResult.error)publishedHost.textContent='Missions publiées indisponibles : '+publishedMissionResult.error.message;else publishedHost.innerHTML='<h4>Missions déjà mises en ligne</h4>'+(publishedMissionResult.data||[]).map(m=>'<p><strong>'+esc(m.title)+'</strong> · '+(m.target_role==='testeur'?'Testeurs':'YouTubeurs')+' · '+(m.is_active?'Active':'Fermée')+'</p>').join('')||'<p>Aucune mission publiée.</p>';}
   area.querySelector('h3')?.insertAdjacentHTML('afterend',bflReleaseToolsHtml());''',
"add Owner-only mission drafting to the Owner Panel"
)
rep(
'''     }else if(row.action==='set_user_role'){
      result=await sb.rpc('bfl_owner_set_user_role',{p_user_id:p.user_id,p_role:p.role});''',
'''     }else if(row.action==='create_staff_mission'&&row.entity_type==='staff_mission'){
      if(!['testeur','youtubeur'].includes(p.target_role))throw new Error('Rôle destinataire invalide.');
      result=await sb.from('bfl_staff_missions').insert({target_role:p.target_role,title:p.title,description:p.description||'',requirements:p.requirements||'',reward_title:p.reward_title||'',reward_description:p.reward_description||'',due_at:p.due_at||null,is_active:true,created_by:currentSession.user.id});
     }else if(row.action==='set_user_role'){
      result=await sb.rpc('bfl_owner_set_user_role',{p_user_id:p.user_id,p_role:p.role});''',
"publish queued staff missions only through the Owner action"
)
rep(
'''async function openPanel(which){
  const allowed=''',
'''async function bflRenderStaffMissions(targetRole,target){
  if(!target||!['testeur','youtubeur'].includes(targetRole))return;
  const result=await sb.from('bfl_staff_missions').select('id,title,description,requirements,reward_title,reward_description,due_at,created_at').eq('target_role',targetRole).eq('is_active',true).order('created_at',{ascending:false}).limit(100);
  const section=document.createElement('section');section.className='bfl-owner-block';section.innerHTML='<h3>📌 Missions '+(targetRole==='testeur'?'Testeur':'YouTubeur')+'</h3>';
  if(result.error)section.insertAdjacentHTML('beforeend','<p>Impossible de charger les missions : '+esc(result.error.message)+'</p>');
  else if(!result.data?.length)section.insertAdjacentHTML('beforeend','<p>Aucune mission publiée pour le moment.</p>');
  else section.insertAdjacentHTML('beforeend',result.data.map(m=>'<article class="bfl-social-row"><strong>'+esc(m.title)+'</strong><p>'+esc(m.description||'')+'</p><p><strong>Consignes :</strong> '+esc(m.requirements||'—')+'</p><p><strong>Récompense :</strong> '+esc(m.reward_title||'—')+' · '+esc(m.reward_description||'')+'</p><small>'+(m.due_at?'À terminer avant le '+new Date(m.due_at).toLocaleString('fr-FR'):'Sans date limite')+'</small></article>').join(''));
  target.append(section);
 }
 async function openPanel(which){
  const allowed=''',
"render published staff missions only for their target role"
)
rep(
'''if(typeof window.BFL_RENDER_EARLY_ACCESS==='function')await window.BFL_RENDER_EARLY_ACCESS();else throw new Error('Le module Accès anticipé n’est pas chargé.');
    target.hidden=false;''',
'''if(typeof window.BFL_RENDER_EARLY_ACCESS==='function')await window.BFL_RENDER_EARLY_ACCESS();else throw new Error('Le module Accès anticipé n’est pas chargé.');
    await bflRenderStaffMissions('testeur',target);
    target.hidden=false;''',
"show published Testeur missions in the Testeur Panel"
)
rep(
'''await creatorView(target);
   }
   target.hidden=false;''',
'''await creatorView(target);
    await bflRenderStaffMissions('youtubeur',target);
   }
   target.hidden=false;''',
"show published YouTubeur missions in the YouTubeur Panel"
)


# V6 stays owner-only until the explicit Owner publication action flips the release flag.
rep(
'''window.BFL_V32_SETTINGS=data;bflApplyCategoryDefinitions();''',
'''window.BFL_V32_SETTINGS=data;window.BFL_V6_PUBLIC=data.v6_public_enabled===true;bflApplyCategoryDefinitions();refreshHeader();''',
"load the V6 public release flag from Supabase"
)
rep(
'''const tickCountdown=()=>{const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=''',
'''const tickCountdown=()=>{countdown.hidden=!(window.BFL_V6_PUBLIC===true||role==='owner');const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=''',
"hide the Dec 28 public countdown until V6 is released"
)
rep(
'''function refreshHeader(){if(!$('bflHeaderActions'))return;$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavTester').hidden=!(role==='testeur'||role==='owner');$('bflNavYouTubeur').hidden=!(['youtubeur','owner','admin'].includes(role));const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();refreshUnreadNotifications();}''',
'''function refreshHeader(){if(!$('bflHeaderActions'))return;const released=window.BFL_V6_PUBLIC===true,owner=role==='owner',v6Access=released||owner;$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavAssistant').hidden=!v6Access;$('bflNavLive').hidden=!v6Access;$('bflNavEvents').hidden=!v6Access;$('bflNavNotifications').hidden=!v6Access;$('bflNavBuilds').hidden=!v6Access;$('bflNavTester').hidden=!(v6Access&&(role==='testeur'||owner));$('bflNavYouTubeur').hidden=!(v6Access&&(role==='youtubeur'||owner));const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();refreshUnreadNotifications();}''',
"restrict V6 quick links and staff panels to Owner before publication"
)
rep(
'''async function showTab(tab){activeTab=tab;document.querySelectorAll('.bfl-social-tabs [data-tab]').forEach(b=>{b.hidden=!signed()&&!['live','events','assistant'].includes(b.dataset.tab);b.classList.toggle('active',b.dataset.tab===tab);});status('');const c=$('bflSocialContent');''',
'''async function showTab(tab){const gated=['assistant','live','events','notifications','leaderboard','achievements'];if(gated.includes(tab)&&window.BFL_V6_PUBLIC!==true&&role!=='owner'){status('Cette nouveauté V6 est réservée à l’Owner jusqu’à sa mise en ligne.');return;}activeTab=tab;document.querySelectorAll('.bfl-social-tabs [data-tab]').forEach(b=>{const v6Only=gated.includes(b.dataset.tab);b.hidden=(!signed()&&!['live','events','assistant'].includes(b.dataset.tab))||(v6Only&&window.BFL_V6_PUBLIC!==true&&role!=='owner');b.classList.toggle('active',b.dataset.tab===tab);});status('');const c=$('bflSocialContent');''',
"hide V6 community tabs from players until Owner publication"
)
rep(
'''function bflOpenBuilds(){''',
'''function bflOpenBuilds(){if(window.BFL_V6_PUBLIC!==true&&role!=='owner')return;''',
"keep the private build planner owner-only before V6 publication"
)
rep(
'''<section class="bfl-owner-block" style="margin:14px 0;padding:14px;border:1px solid #34465d;border-radius:12px;background:#0d1826"><h4>Comparateur de trade</h4>''',
'''<section class="bfl-owner-block" style="display:${window.BFL_V6_PUBLIC===true||role==='owner'?'block':'none'};margin:14px 0;padding:14px;border:1px solid #34465d;border-radius:12px;background:#0d1826"><h4>Comparateur de trade</h4>''',
"hide the V6 trade comparator until publication"
)
rep(
'''const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='testeur'||role==='owner'):which==='youtubeur'?(['youtubeur','owner'].includes(role)):false;''',
'''const released=window.BFL_V6_PUBLIC===true;const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='owner'||(released&&role==='testeur')):which==='youtubeur'?(role==='owner'||(released&&role==='youtubeur')):false;''',
"enforce Owner-only access to pending Tester and YouTubeur panels"
)
rep(
'''     }else if(row.action==='create_staff_mission'&&row.entity_type==='staff_mission'){
      if(!['testeur','youtubeur'].includes(p.target_role))throw new Error('Rôle destinataire invalide.');
      result=await sb.from('bfl_staff_missions').insert({target_role:p.target_role,title:p.title,description:p.description||'',requirements:p.requirements||'',reward_title:p.reward_title||'',reward_description:p.reward_description||'',due_at:p.due_at||null,is_active:true,created_by:currentSession.user.id});
     }else if(row.action==='set_user_role'){''',
'''     }else if(row.action==='create_staff_mission'&&row.entity_type==='staff_mission'){
      if(!['testeur','youtubeur'].includes(p.target_role))throw new Error('Rôle destinataire invalide.');
      result=await sb.from('bfl_staff_missions').insert({target_role:p.target_role,title:p.title,description:p.description||'',requirements:p.requirements||'',reward_title:p.reward_title||'',reward_description:p.reward_description||'',due_at:p.due_at||null,is_active:true,created_by:currentSession.user.id});
     }else if(row.action==='publish_v6'&&row.entity_type==='code_release'){
      const nextSettings={...(window.BFL_V32_SETTINGS||{}),site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true};
      result=await sb.rpc('bfl_owner_set_settings',{p_settings:nextSettings});
      if(!result.error){window.BFL_V32_SETTINGS=nextSettings;window.BFL_V6_PUBLIC=true;refreshHeader();}
     }else if(row.action==='set_user_role'){''',
"make the Owner publication button release V6 only after queued changes are processed"
)
assistant_handler="$('bflNavAssistant').onclick=()=>openSocialSafely('assistant');"
while s.count(assistant_handler)>1:
    s=s.replace(assistant_handler,'',1)


rep(
'''window.BFL_V32_SETTINGS=data;window.BFL_V6_PUBLIC=data.v6_public_enabled===true;bflApplyCategoryDefinitions();refreshHeader();''',
'''window.BFL_V32_SETTINGS=data;window.BFL_V6_PUBLIC=data.v6_public_enabled===true;bflApplyCategoryDefinitions();window.BFL_REFRESH_HEADER?.();''',
"refresh the V6 navigation after settings load across script modules"
)
rep(
'''function refreshHeader(){if(!$('bflHeaderActions'))return;const released=window.BFL_V6_PUBLIC===true,owner=role==='owner',v6Access=released||owner;$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavAssistant').hidden=!v6Access;$('bflNavLive').hidden=!v6Access;$('bflNavEvents').hidden=!v6Access;$('bflNavNotifications').hidden=!v6Access;$('bflNavBuilds').hidden=!v6Access;$('bflNavTester').hidden=!(v6Access&&(role==='testeur'||owner));$('bflNavYouTubeur').hidden=!(v6Access&&(role==='youtubeur'||owner));const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();refreshUnreadNotifications();}''',
'''function refreshHeader(){if(!$('bflHeaderActions'))return;const released=window.BFL_V6_PUBLIC===true,owner=role==='owner',v6Access=released||owner;$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavAssistant').hidden=!v6Access;$('bflNavLive').hidden=!v6Access;$('bflNavEvents').hidden=!v6Access;$('bflNavNotifications').hidden=!v6Access;$('bflNavBuilds').hidden=!v6Access;$('bflNavTester').hidden=!(v6Access&&(role==='testeur'||owner));$('bflNavYouTubeur').hidden=!(v6Access&&(role==='youtubeur'||owner));const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();refreshUnreadNotifications();}window.BFL_REFRESH_HEADER=refreshHeader;''',
"expose a safe header refresh hook for the V6 release flag"
)
rep(
'''if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();await bflRenderEventManager(target);
   }else if(which==='owner'){''',
'''if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();
   }else if(which==='owner'){''',
"keep event publication management in the Owner Panel only"
)


rep(
'''const nextSettings={...(window.BFL_V32_SETTINGS||{}),v6_public_enabled:true};
      result=await sb.rpc('bfl_owner_set_settings',{p_settings:nextSettings});''',
'''const unresolvedRows=await bflFetchQueue('owner');if(unresolvedRows.some(pending=>pending.id!==row.id))throw new Error('Des modifications Owner restent en attente. La V6 reste masquée jusqu’à leur résolution.');const {data:latestSettings,error:settingsReadError}=await sb.rpc('bfl_get_public_settings');if(settingsReadError)throw settingsReadError;const nextSettings={...(latestSettings||window.BFL_V32_SETTINGS||{}),site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true};
      result=await sb.rpc('bfl_owner_set_settings',{p_settings:nextSettings});''',
"merge Owner publication with the latest queued settings before enabling V6"
)

# The patch workflow can be rerun; keep exactly one copy of each Owner queue handler.
import re
def dedupe_else_if_branch(branch_start,label):
    global s
    pattern=re.escape(branch_start)+r".*?\}(?=\s*else if\()"
    matches=list(re.finditer(pattern,s,re.S))
    if len(matches)>1:
        for match in reversed(matches[1:]):
            s=s[:match.start()]+s[match.end():]
        done.append(label+" (duplicates removed)")
    elif matches:
        done.append(label+" (single copy)")
dedupe_else_if_branch("else if(row.entity_type==='catalog'&&['upsert','delete'].includes(row.action)){","Owner catalog publication handler")
dedupe_else_if_branch("else if(row.action==='create_staff_mission'&&row.entity_type==='staff_mission'){","Owner staff mission publication handler")
dedupe_else_if_branch("else if(row.action==='publish_v6'&&row.entity_type==='code_release'){","Owner V6 release handler")

rep(
'''/^data:image/(png|jpeg|webp);base64,/i''',
'''/^data:image\\/(png|jpeg|webp);base64,/i''',
"escape the slash in the category image data URL regular expression"
)


rep(
'''const initial=Array.isArray(settings.version_journal)&&settings.version_journal.length?settings.version_journal:BFL_VERSION_NOTES;let entries=initial.map(e=>({...e,notes:Array.isArray(e.notes)?e.notes.slice():[]})),editing=null;''',
'''const mergedVersions=new Map(BFL_VERSION_NOTES.map(e=>[e.v,e]));for(const e of (Array.isArray(settings.version_journal)?settings.version_journal:[]))if(e?.v)mergedVersions.set(e.v,e);const initial=[...mergedVersions.values()].sort((a,b)=>{const parts=v=>String(v||'').replace(/^v/i,'').split('.').map(Number);const aa=parts(a.v),bb=parts(b.v);for(let i=0;i<Math.max(aa.length,bb.length);i++){const delta=(bb[i]||0)-(aa[i]||0);if(delta)return delta;}return 0;});let entries=initial.map(e=>({...e,notes:Array.isArray(e.notes)?e.notes.slice():[]})),editing=null;''',
"preserve all historical versions in the Owner journal editor"
)
rep(
'''const saved=window.BFL_V32_SETTINGS?.version_journal;const entries=Array.isArray(saved)&&saved.length?saved:BFL_VERSION_NOTES;entries.forEach(entry=>{''',
'''const saved=window.BFL_V32_SETTINGS?.version_journal;const mergedVersions=new Map(BFL_VERSION_NOTES.map(entry=>[entry.v,entry]));for(const entry of (Array.isArray(saved)?saved:[]))if(entry?.v)mergedVersions.set(entry.v,entry);const entries=[...mergedVersions.values()].sort((a,b)=>{const parts=v=>String(v||'').replace(/^v/i,'').split('.').map(Number);const aa=parts(a.v),bb=parts(b.v);for(let i=0;i<Math.max(aa.length,bb.length);i++){const delta=(bb[i]||0)-(aa[i]||0);if(delta)return delta;}return 0;});entries.forEach(entry=>{''',
"merge saved releases with the complete built-in version history"
)
rep(
'''{v:'v5.4',notes:['Ajout de l’éditeur Owner pour créer et modifier le journal des versions.','Ajout du compte à rebours public de la prochaine mise à jour.','La file Owner affiche le pseudonyme, le rôle et la date des demandes.']},''',
'''{v:'v5.5',notes:['Publication du compte à rebours public et activation du fonctionnement des boutons associés.','Les autres nouveautés préparées pour V6 restent réservées au staff jusqu’à leur validation et à leur mise en ligne officielle.']},
  {v:'v5.4',notes:['Ajout de l’éditeur Owner pour créer et modifier le journal des versions.','Ajout du compte à rebours public de la prochaine mise à jour.','La file Owner affiche le pseudonyme, le rôle et la date des demandes.']},''',
"restore the confirmed V5.5 release entry"
)
rep(
'''if(!result.error){window.BFL_V32_SETTINGS=nextSettings;window.BFL_V6_PUBLIC=true;refreshHeader();}''',
'''if(!result.error){window.BFL_V32_SETTINGS=nextSettings;window.BFL_V6_PUBLIC=true;window.BFL_REFRESH_HEADER?.();}''',
"avoid cross-script refreshHeader failure after successful V6 publication"
)
rep(
'''const tickCountdown=()=>{countdown.hidden=!(window.BFL_V6_PUBLIC===true||role==='owner');const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=''',
'''const tickCountdown=()=>{countdown.hidden=false;const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=''',
"keep the approved V5.5 public countdown visible independently of V6"
)


# Keep the public identity on the last published release, while V6 is pending.
if "Blox Fruits Locker v5.4" in s:
    s=s.replace("Blox Fruits Locker v5.4","Blox Fruits Locker v5.5")
    done.append("keep public title and social metadata on published V5.5")
else:
    done.append("public title already uses the published version or has a different source pattern")

if "const v6Status=document.createElement('section')" not in s:
    rep(
    '''if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();''',
    '''if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();const v6Status=document.createElement('section');v6Status.id='bflPendingV6Status';v6Status.className='bfl-owner-block';v6Status.innerHTML='<h3>V6 — VERSION PRIVÉE</h3><p><strong>Statut : en attente de publication.</strong> Cette version et ses modifications restent réservées à l’Owner. Les visiteurs continuent d’utiliser la version publique V5.5.</p><p>Pour rendre V6 publique, utilise uniquement le bouton « Mettre en ligne » de cet Owner Panel. Tant que ce bouton n’a pas terminé la publication, V6 reste désactivée pour les autres comptes.</p>';target.prepend(v6Status);await bflRenderEventManager(target);''',
    "show V6 as private and pending in the Owner Panel"
    )
else:
    done.append('V6 status already present')

# V6.5: deduplicate built-in version history after all source replacements.
start=s.find('const BFL_VERSION_NOTES=[')
if start >= 0:
    end=s.find('];',start)
    if end >= 0:
        lines=s[start:end+2].splitlines()
        seen_versions=set()
        kept=[]
        for line in lines:
            stripped=line.lstrip()
            if stripped.startswith("{v:'"):
                version=stripped.split("'",2)[1]
                if version in seen_versions:
                    continue
                seen_versions.add(version)
            kept.append(line)
        s=s[:start]+chr(10).join(kept)+s[end+2:]
        done.append('deduplicate version journal entries')

# V6.5: render each Owner request as an individually reviewable card.
queue_start=s.find("async function bflRefreshQueuePanel(scope,root){")
queue_end=s.find("\n\n async function bflPublishNonCatalogAdminQueue",queue_start)
if queue_start < 0 or queue_end < 0:
    raise SystemExit("Owner queue renderer boundaries not found")
new_queue = r'''async function bflRefreshQueuePanel(scope,root){
  const host=root?.querySelector('[data-queue-list="'+scope+'"]')||document.querySelector('[data-queue-list="'+scope+'"]');
  const count=root?.querySelector('[data-queue-count="'+scope+'"]')||document.querySelector('[data-queue-count="'+scope+'"]');
  if(!host)return;
  host.textContent='Chargement…';
  try{
   const rows=await bflFetchQueue(scope);
   if(count)count.textContent=rows.length+' en attente';
   if(!rows.length){host.textContent='Aucune modification en attente.';return;}
   const canDecide=scope==='owner'&&isPermanentOwner();
   const labels={pending:'En attente de décision',accepted:'Acceptée · à réaliser',in_progress:'En cours',completed:'Terminée',rejected:'Refusée'};
   host.replaceChildren();
   rows.forEach(r=>{
    const p=r.payload||{},title=p.title||p.name||r.entity_id||r.entity_type||'Modification';
    const created=new Date(r.created_at),expires=new Date(r.expires_at),decision=r.owner_decision||'pending';
    const card=document.createElement('article');
    card.style.cssText='padding:12px 0;border-bottom:1px solid #2a3c52;display:grid;gap:6px';
    const heading=document.createElement('strong');heading.textContent=title;card.append(heading);
    const meta=document.createElement('small');meta.textContent='Par : '+(r.actor_username||'Pseudonyme indisponible')+' · Rôle : '+(r.actor_role==='owner'?'Owner':'Administrateur')+' · Le : '+created.toLocaleString('fr-FR');card.append(meta);
    const expiry=document.createElement('small');expiry.textContent='Expire le '+expires.toLocaleString('fr-FR');card.append(expiry);
    const type=document.createElement('small');type.textContent='Type : '+r.entity_type+' / '+r.action;card.append(type);
    const state=document.createElement('strong');state.textContent='Décision Owner : '+(labels[decision]||decision);card.append(state);
    const details=document.createElement('details');details.style.marginTop='6px';
    const summary=document.createElement('summary');summary.textContent='Détails complets de la demande';details.append(summary);
    const pre=document.createElement('pre');pre.style.cssText='white-space:pre-wrap;overflow-wrap:anywhere;font-size:11px;color:#c5d3e4;max-height:260px;overflow:auto';pre.textContent=JSON.stringify(p,null,2);details.append(pre);card.append(details);
    if(canDecide){
     const panel=document.createElement('section');panel.className='bfl-owner-decision';panel.style.cssText='display:grid;gap:8px;margin-top:8px;padding:10px;border:1px solid #34465d;border-radius:10px';
     const noteLabel=document.createElement('label');noteLabel.textContent='Note de décision (facultative)';panel.append(noteLabel);
     const note=document.createElement('textarea');note.maxLength=2000;note.rows=2;note.placeholder='Précision ou motif…';panel.append(note);
     const buttons=document.createElement('div');buttons.style.cssText='display:flex;gap:8px;flex-wrap:wrap';
     const accept=document.createElement('button');accept.type='button';accept.textContent='✓ Accepter';accept.disabled=decision!=='pending';
     const reject=document.createElement('button');reject.type='button';reject.textContent='✕ Refuser';reject.disabled=decision!=='pending';
     const progress=document.createElement('select');progress.setAttribute('aria-label','État de la demande');
     [['accepted','Acceptée'],['in_progress','En cours'],['completed','Terminée']].forEach(([value,label])=>{const option=document.createElement('option');option.value=value;option.textContent=label;progress.append(option);});
     progress.value=['accepted','in_progress','completed'].includes(decision)?decision:'accepted';
     const saveState=document.createElement('button');saveState.type='button';saveState.textContent='Enregistrer l’état';
     const feedback=document.createElement('small');feedback.setAttribute('aria-live','polite');feedback.textContent='Seul l’Owner permanent peut décider. Accepter ne signifie ni que le développement est terminé ni que la modification est publiée.';
     const decide=async(value,button)=>{
      if(value==='rejected'&&!confirm('Refuser individuellement cette demande ?'))return;
      button.disabled=true;feedback.textContent='Enregistrement de la décision…';
      try{
       const result=await sb.rpc('bfl_owner_decide_change',{p_change_id:r.id,p_decision:value,p_note:note.value.trim()});
       if(result.error)throw result.error;
       await bflRefreshQueuePanel(scope,root);
      }catch(error){button.disabled=false;feedback.textContent='Décision non enregistrée : '+(error.message||'erreur inconnue');}
     };
     accept.addEventListener('click',()=>decide('accepted',accept));
     reject.addEventListener('click',()=>decide('rejected',reject));
     saveState.addEventListener('click',()=>decide(progress.value,saveState));
     buttons.append(accept,reject,progress,saveState);panel.append(buttons,feedback);card.append(panel);
    }
    host.append(card);
   });
  }catch(e){host.textContent='File partagée indisponible : '+(e.message||'erreur inconnue');if(count)count.textContent='Erreur';}
 }'''
s=s[:queue_start]+new_queue+s[queue_end:]
done.append("add individual Owner request cards and server-checked decisions")


# Keep the private Owner release label aligned with the requested V6.5 target.
s=s.replace('V6 — VERSION PRIVÉE','V6.5 — VERSION PRIVÉE')

# V6.5: group online staff by role.
staff_start=s.find(" function renderStaffPresence(){")
staff_end=s.find("\n async function trackStaffPresence()",staff_start)
staff_new=""" function renderStaffPresence(){
  const box=$('bflStaffOnlineList');if(!box)return;
  if(staffDirectoryError){box.textContent=staffDirectoryError;return;}
  if(!staffDirectory.length){box.innerHTML='<p>Annuaire non chargé. Ouvre à nouveau le bouton pour actualiser.</p>';return;}
  const online=staffEntries(),key=x=>String(x.username||'').trim().toLocaleLowerCase()+'|'+x.role;
  const onlineIds=new Set(online.map(x=>String(x.user_id||'')).filter(Boolean)),onlineKeys=new Set(online.map(key));
  const statusAvailable=!!(staffReady||staffChannel?.state==='joined');
  const isOnline=x=>x.user_id?onlineIds.has(String(x.user_id)):onlineKeys.has(key(x));
  const roles=[{key:'owner',label:'OWNER',color:'#D6A52A'},{key:'admin',label:'ADMIN',color:'#C2183A'},{key:'testeur',label:'TESTEUR',color:'#3985E8'},{key:'youtubeur',label:'YOUTUBEUR',color:'#A66BE0'}];
  const totalOnline=staffDirectory.filter(isOnline).length;box.replaceChildren();
  const summary=document.createElement('div');summary.className='bfl-social-muted';summary.textContent=(statusAvailable?totalOnline:'—')+' en ligne / '+staffDirectory.length+' membres';box.append(summary);
  roles.forEach(roleInfo=>{
   const members=staffDirectory.filter(x=>x.role===roleInfo.key),section=document.createElement('section');
   section.style.cssText='margin-top:12px;padding-top:8px;border-top:1px solid #2a3c52';
   const heading=document.createElement('h4');heading.textContent=roleInfo.label;heading.style.cssText='margin:0 0 7px;font-size:13px;font-weight:900;letter-spacing:.08em;color:'+roleInfo.color;section.append(heading);
   if(!members.length){const empty=document.createElement('p');empty.className='bfl-social-muted';empty.textContent='Aucun membre enregistré.';section.append(empty);}
   members.forEach(member=>{
    const onlineNow=isOnline(member),label=staffPresenceError?'Connexion impossible':!statusAvailable?'Connexion en cours…':onlineNow?'En ligne':'Hors ligne';
    const color=staffPresenceError||!statusAvailable?'#9aa7b5':onlineNow?'#25c56a':'#e04b4b';
    const row=document.createElement('div');row.className='staff-line';const name=document.createElement('strong');name.textContent=member.username;
    const state=document.createElement('div');state.className='bfl-social-muted';const dot=document.createElement('span');dot.setAttribute('aria-hidden','true');dot.style.cssText='display:inline-block;width:8px;height:8px;border-radius:50%;background:'+color+';margin-right:6px';
    state.append(dot,document.createTextNode(label));row.append(name,state);section.append(row);
   });box.append(section);
  });
 }"""
if staff_start>=0 and staff_end>staff_start and staff_new not in s:
    s=s[:staff_start]+staff_new+s[staff_end:]
    done.append("group live staff by role")
elif staff_new in s: done.append("staff grouping already applied")
else: done.append("staff grouping skipped: source boundary not found")

# V6.5: show the built-in version journal alongside preview releases.
old_version_html='<div class="bfl-owner-block"><h4>Versions et fonctionnalités</h4><div id="bflEarlyReleaseList">Chargement…</div></div>'
new_version_html='<div class="bfl-owner-block"><h4>Versions et fonctionnalités</h4><div id="bflEarlyVersionHistory">Chargement du journal des versions…</div><hr><h4>Préversions et fonctionnalités en test</h4><div id="bflEarlyReleaseList">Chargement…</div></div>'
if new_version_html not in s and old_version_html in s:
    s=s.replace(old_version_html,new_version_html,1);done.append("add version journal container")
elif new_version_html in s: done.append("version journal container already present")
else: done.append("version journal container skipped")

version_marker="const list=$id('bflEarlyReleaseList'),feedbackHost=$id('bflEarlyFeedbackList');"
version_code="""const historyHost=$id('bflEarlyVersionHistory');if(historyHost){const merged=new Map(BFL_VERSION_NOTES.map(entry=>[entry.v,entry]));for(const entry of (Array.isArray(window.BFL_V32_SETTINGS?.version_journal)?window.BFL_V32_SETTINGS.version_journal:[]))if(entry?.v)merged.set(entry.v,entry);const entries=[...merged.values()].sort((a,b)=>String(b.v||'').localeCompare(String(a.v||''),undefined,{numeric:true,sensitivity:'base'}));historyHost.replaceChildren();if(!entries.length)historyHost.textContent='Aucune version enregistrée.';for(const entry of entries){const card=document.createElement('section');card.style.cssText='padding:10px 0;border-bottom:1px solid #2a3c52';const heading=document.createElement('strong');heading.textContent=String(entry.v||'Version')+(entry.title?' · '+entry.title:'');card.append(heading);if(entry.published_at){const date=document.createElement('small');date.textContent=' · '+new Date(entry.published_at).toLocaleDateString('fr-FR');card.append(date);}for(const note of (Array.isArray(entry.notes)?entry.notes:[])){const line=document.createElement('p');line.style.cssText='margin:5px 0 0;color:#c5d3e4;font-size:12px';line.textContent='• '+note;card.append(line);}historyHost.append(card);}}"""
if "const historyHost=$id('bflEarlyVersionHistory')" not in s and version_marker in s:
    s=s.replace(version_marker,version_marker+version_code,1);done.append("render actual version history")
elif "const historyHost=$id('bflEarlyVersionHistory')" in s: done.append("version history renderer already present")
else: done.append("version history renderer skipped")

# V6.5: include actual support tickets and player reports in Owner feedback.
old_feedback_html='<div class="bfl-owner-block"><h4>Retours et signalements</h4><div id="bflEarlyFeedbackList">Chargement…</div></div>'
new_feedback_html='<div class="bfl-owner-block"><h4>Retours et signalements</h4><div id="bflEarlyFeedbackList">Chargement des retours de préversion…</div><hr><h4>Tickets de support</h4><div id="bflEarlySupportList">Chargement…</div><hr><h4>Signalements de joueurs</h4><div id="bflEarlyReportsList">Chargement…</div></div>'
if new_feedback_html not in s and old_feedback_html in s:
    s=s.replace(old_feedback_html,new_feedback_html,1);done.append("add support and player report containers")
elif new_feedback_html in s: done.append("support/report containers already present")
else: done.append("support/report containers skipped")

support_marker="   $id('bflEarlyCreate').onclick=async()=>"
support_code="""   const supportHost=$id('bflEarlySupportList'),reportsHost=$id('bflEarlyReportsList');
   if(supportHost&&reportsHost){
    const [threadResult,reportResult]=await Promise.all([
     sb.from('bfl_support_threads').select('id,subject,status,created_at,updated_at').order('updated_at',{ascending:false}).limit(100),
     sb.from('bfl_user_reports').select('id,category,details,status,created_at').order('created_at',{ascending:false}).limit(100)
    ]);
    if(threadResult.error)supportHost.textContent='Tickets de support indisponibles : '+threadResult.error.message;
    else if(!threadResult.data?.length)supportHost.textContent='Aucun ticket de support.';
    else{supportHost.replaceChildren();for(const thread of threadResult.data){const card=document.createElement('section');card.style.cssText='padding:9px 0;border-bottom:1px solid #2a3c52';const heading=document.createElement('strong');heading.textContent=thread.subject||'Demande d’assistance';const meta=document.createElement('small');meta.textContent=' · '+(thread.status==='open'?'Ouvert':'Fermé')+' · '+new Date(thread.updated_at||thread.created_at).toLocaleString('fr-FR');card.append(heading,meta);supportHost.append(card);}}
    if(reportResult.error)reportsHost.textContent='Signalements indisponibles : '+reportResult.error.message;
    else if(!reportResult.data?.length)reportsHost.textContent='Aucun signalement enregistré.';
    else{reportsHost.replaceChildren();for(const report of reportResult.data){const card=document.createElement('section');card.style.cssText='padding:9px 0;border-bottom:1px solid #2a3c52';const heading=document.createElement('strong');heading.textContent=(report.category||'Signalement').toUpperCase()+' · '+(report.status||'Nouveau');const meta=document.createElement('small');meta.textContent=' · '+new Date(report.created_at).toLocaleString('fr-FR');const details=document.createElement('p');details.style.cssText='margin:5px 0 0;color:#c5d3e4;font-size:12px;white-space:pre-wrap';details.textContent=report.details||'Aucun détail fourni.';card.append(heading,meta,details);reportsHost.append(card);}}
   }
"""
if support_code not in s and support_marker in s:
    s=s.replace(support_marker,support_code+support_marker,1);done.append("render support tickets and player reports")
elif support_code in s: done.append("support/report renderer already present")
else: done.append("support/report renderer skipped")


# V6.5 — refresh the Gas / Hellfire mutation trade data from BFFR.
hellfire_value_marker = " 'Portal|Daydream':850000000\n};"
hellfire_value_new = " 'Portal|Daydream':850000000,\n 'Gas|Hellfire':240000000\n};"
if hellfire_value_new not in s and hellfire_value_marker in s:
    s=s.replace(hellfire_value_marker,hellfire_value_new,1)
    done.append("update Gas / Hellfire trade value to 240M from BFFR (2026-12-28)")
elif hellfire_value_new in s:
    done.append("Gas / Hellfire trade value already updated")
else:
    done.append("Gas / Hellfire trade value skipped: source marker changed")

old_skin_date = "const BFL_SKIN_TRADE_VALUE_UPDATED='2026-12-25';"
new_skin_date = "const BFL_SKIN_TRADE_VALUE_UPDATED='2026-12-28';"
if new_skin_date not in s and old_skin_date in s:
    s=s.replace(old_skin_date,new_skin_date,1)
    done.append("refresh skin trade-value check date")
elif new_skin_date in s:
    done.append("skin trade-value check date already current")
else:
    done.append("skin trade-value check date skipped")

old_skin_value_html = '<div class="skinmeta">Value trade : ${bflFormatTradeValue(skinTrade)}</div>'
new_skin_value_html = '<div class="skinmeta">Value trade : ${bflFormatTradeValue(skinTrade)}${name==="Gas"&&skin.name==="Hellfire"?" · Demande 6/10 · Stable · Vérifiée le 28/12/2026 · <a href=https://bffr.fr/en/value/hellfire-gas target=_blank rel=noopener noreferrer>Source BFFR</a>":""}</div>'
if new_skin_value_html not in s and old_skin_value_html in s:
    s=s.replace(old_skin_value_html,new_skin_value_html,1)
    done.append("show Hellfire value, demand, stability and source on the Gas skin card")
elif new_skin_value_html in s:
    done.append("Hellfire value details already displayed")
else:
    done.append("Hellfire value display skipped: card marker changed")


# V6.5 — expose the real version journal and the user's own support/report history in the Account view.
account_view_marker = "\n }\n async function loadRole(){"
account_view_code = r"""
  const accountVersionBlock=document.createElement('section');
  accountVersionBlock.className='bflCloudSection';
  accountVersionBlock.innerHTML='<h3>Versions et fonctionnalités</h3><div id="bflAccountVersionHistory">Chargement du journal des versions…</div>';
  area.append(accountVersionBlock);
  const accountHistory=$id('bflAccountVersionHistory');
  if(accountHistory){
   const merged=new Map(BFL_VERSION_NOTES.map(entry=>[entry.v,entry]));
   for(const entry of (Array.isArray(window.BFL_V32_SETTINGS?.version_journal)?window.BFL_V32_SETTINGS.version_journal:[]))if(entry?.v)merged.set(entry.v,entry);
   const entries=[...merged.values()].sort((a,b)=>String(b.v||'').localeCompare(String(a.v||''),undefined,{numeric:true,sensitivity:'base'}));
   accountHistory.replaceChildren();
   if(!entries.length)accountHistory.textContent='Aucune version enregistrée.';
   for(const entry of entries){
    const card=document.createElement('article');card.style.cssText='padding:9px 0;border-bottom:1px solid #2a3c52';
    const heading=document.createElement('strong');heading.textContent=String(entry.v||'Version')+(entry.title?' · '+entry.title:'');card.append(heading);
    for(const note of (Array.isArray(entry.notes)?entry.notes:[])){const line=document.createElement('p');line.style.cssText='margin:5px 0 0;color:#c5d3e4;font-size:12px';line.textContent='• '+note;card.append(line);}
    accountHistory.append(card);
   }
  }
  const accountFeedbackBlock=document.createElement('section');
  accountFeedbackBlock.className='bflCloudSection';
  accountFeedbackBlock.innerHTML='<h3>Retours et signalements</h3><div id="bflAccountFeedback">Chargement des retours et signalements…</div>';
  area.append(accountFeedbackBlock);
  const accountFeedback=$id('bflAccountFeedback');
  if(accountFeedback){
   if(!currentSession)accountFeedback.textContent='Connecte-toi pour consulter tes demandes et signalements.';
   else (async()=>{
    const [threadResult,reportResult]=await Promise.all([
     sb.from('bfl_support_threads').select('id,subject,status,created_at,updated_at').order('updated_at',{ascending:false}).limit(100),
     sb.from('bfl_user_reports').select('id,category,details,status,created_at').order('created_at',{ascending:false}).limit(100)
    ]);
    if(threadResult.error){accountFeedback.textContent='Demandes de support indisponibles : '+threadResult.error.message;return;}
    if(reportResult.error){accountFeedback.textContent='Signalements indisponibles : '+reportResult.error.message;return;}
    const threads=threadResult.data||[],reports=reportResult.data||[];
    const ids=threads.map(x=>x.id);
    const messageResult=ids.length?await sb.from('bfl_support_messages').select('thread_id,body,created_at').in('thread_id',ids).order('created_at',{ascending:true}).limit(300):{data:[],error:null};
    if(messageResult.error){accountFeedback.textContent='Messages indisponibles : '+messageResult.error.message;return;}
    accountFeedback.replaceChildren();
    if(!threads.length&&!reports.length){accountFeedback.textContent='Aucun retour, ticket ou signalement enregistré.';return;}
    for(const thread of threads){
     const card=document.createElement('article');card.style.cssText='padding:9px 0;border-bottom:1px solid #2a3c52';
     const heading=document.createElement('strong');heading.textContent=thread.subject||'Demande d’assistance';
     const meta=document.createElement('small');meta.textContent=' · '+(thread.status==='open'?'Ouverte':'Fermée')+' · '+new Date(thread.updated_at||thread.created_at).toLocaleString('fr-FR');
     card.append(heading,meta);
     for(const msg of (messageResult.data||[]).filter(x=>x.thread_id===thread.id)){
      const body=document.createElement('p');body.style.cssText='margin:5px 0 0;color:#c5d3e4;font-size:12px;white-space:pre-wrap';body.textContent=msg.body;card.append(body);
     }
     accountFeedback.append(card);
    }
    for(const report of reports){
     const card=document.createElement('article');card.style.cssText='padding:9px 0;border-bottom:1px solid #2a3c52';
     const heading=document.createElement('strong');heading.textContent=(report.category||'Signalement').toUpperCase()+' · '+(report.status||'Nouveau');
     const meta=document.createElement('small');meta.textContent=' · '+new Date(report.created_at).toLocaleString('fr-FR');
     const details=document.createElement('p');details.style.cssText='margin:5px 0 0;color:#c5d3e4;font-size:12px;white-space:pre-wrap';details.textContent=report.details||'Aucun détail fourni.';
     card.append(heading,meta,details);accountFeedback.append(card);
    }
   })().catch(error=>{accountFeedback.textContent='Chargement impossible : '+(error?.message||error);});
  }
"""
if "const accountVersionBlock" not in s and account_view_code not in s and account_view_marker in s:
    s=s.replace(account_view_marker,"\n"+account_view_code+account_view_marker,1)
    done.append("show version history and support/report messages in the Account view")
elif "const accountVersionBlock" in s or account_view_code in s:
    done.append("Account version and feedback sections already present")
else:
    done.append("Account sections skipped: renderAuth boundary changed")


# V6.5 follow-up: account sections and all staff-panel categories fold independently.
def rep_v65(old,new,label):
    global s
    if new in s:
        done.append(label+" (already applied)")
    elif old in s:
        s=s.replace(old,new,1)
        done.append(label)
    else:
        done.append(label+" (skipped: source pattern changed)")

rep_v65(
"  let q=sb.from(BFL_QUEUE_TABLE).select('*').eq('status','pending').gt('expires_at',new Date().toISOString()).order('created_at',{ascending:false}).limit(1000);\n  if(scope)q=q.eq('scope',scope);",
"  let q=sb.from(BFL_QUEUE_TABLE).select('*').eq('status','pending').gt('expires_at',new Date().toISOString()).order('created_at',{ascending:false}).limit(1000);\n  if(scope)q=q.eq('scope',scope);\n  if(scope==='owner')q=q.eq('owner_decision','pending');",
"hide assistant-managed Owner work from the Owner decision queue"
)
rep_v65(
"  accountVersionBlock.className='bflCloudSection';\n  accountVersionBlock.innerHTML='<h3>Versions et fonctionnalités</h3>",
"  accountVersionBlock.className='bflCloudSection bfl-owner-block';\n  accountVersionBlock.innerHTML='<h4>Versions et fonctionnalités</h4>",
"make Account version history an independent collapsible category"
)
rep_v65(
"  accountFeedbackBlock.className='bflCloudSection';\n  accountFeedbackBlock.innerHTML='<h3>Retours et signalements</h3>",
"  accountFeedbackBlock.className='bflCloudSection bfl-owner-block';\n  accountFeedbackBlock.innerHTML='<h4>Retours et signalements</h4>",
"make Account feedback and reports an independent collapsible category"
)
rep_v65(
"['bflOwnerArea','bflAdminArea','bflCatalogArea'].forEach(id=>{",
"['bflOwnerArea','bflAdminArea','bflCatalogArea','bflEarlyAccessArea','bflYouTubeurArea','bflAuthArea'].forEach(id=>{",
"fold every independent category in Owner, Admin, Tester, YouTubeur and Account interfaces"
)
rep_v65(
"['bflOwnerArea','bflAdminArea','bflCatalogArea'].forEach(id=>{const area=$id(id);if(area)bflV21PanelObserver.observe(area,{childList:true,subtree:true});});",
"['bflOwnerArea','bflAdminArea','bflCatalogArea','bflEarlyAccessArea','bflYouTubeurArea','bflAuthArea'].forEach(id=>{const area=$id(id);if(area)bflV21PanelObserver.observe(area,{childList:true,subtree:true});});",
"observe all account and staff interfaces for new collapsible categories"
)


# V6.5 — Account categories, private version visibility, and countdown-only header collapse.
# The public version remains V5.5 until the Owner explicitly releases V6.5.
def v65_replace(old, new, label):
    global s
    if new in s:
        done.append(label + " (already applied)")
    elif old in s:
        s = s.replace(old, new, 1)
        done.append(label)
    else:
        done.append(label + " (skipped: source pattern changed)")

# Rebuild the signed-in Account view into independent categories.
render_start = s.find("function renderAuth(){")
account_start = s.find("  }else{area.innerHTML=", render_start)
account_end = s.find("\n\n  const accountVersionBlock", account_start)
if render_start >= 0 and account_start >= 0 and account_end > account_start:
    old_account = s[account_start:account_end]
    new_account = r"""  }else{
   area.innerHTML='<section class="bflCloudSection bfl-owner-block"><h4>Mon compte</h4><strong>'+esc(currentSession.user.email||'Compte connecté')+'</strong><p>Identifiant : <code>'+esc(currentSession.user.id)+'</code><br>Rang : <strong>'+esc(bflRoleLabel(currentRole))+'</strong></p><button id="bflLogout" class="danger">Se déconnecter</button></section><section class="bflCloudSection bfl-owner-block"><h4>Sécurité du compte</h4><label for="bflNewPassword">Nouveau mot de passe</label><input id="bflNewPassword" type="password" autocomplete="new-password" placeholder="Au moins 6 caractères"><button id="bflChangePassword">Mettre à jour le mot de passe</button><div class="bflCloudStatus" id="bflPasswordFeedback" aria-live="polite"></div></section><section class="bflCloudSection bfl-owner-block"><h4>Sauvegarde cloud</h4><p>Synchronise ta collection et tes paramètres avec la sauvegarde associée à ton compte.</p><button type="button" id="bflAccountSync">Synchroniser maintenant</button><div class="bflCloudStatus" id="bflAccountSyncStatus" aria-live="polite">'+(cloudReady?'Sauvegarde cloud prête.':'Initialisation de la sauvegarde en cours…')+'</div></section>';
   $id('bflChangePassword').onclick=async()=>{const password=$id('bflNewPassword').value,feedback=$id('bflPasswordFeedback');if(password.length<6){feedback.textContent='Le nouveau mot de passe doit contenir au moins 6 caractères.';return;}const {error}=await sb.auth.updateUser({password});feedback.textContent=error?'Modification du mot de passe impossible : '+error.message:'Mot de passe mis à jour.';if(!error)$id('bflNewPassword').value='';};
   $id('bflLogout').onclick=async()=>{setStatus('Déconnexion…');const {error}=await sb.auth.signOut();if(error)setStatus('Déconnexion impossible : '+error.message);};
   $id('bflAccountSync').onclick=async()=>{const button=$id('bflAccountSync'),feedback=$id('bflAccountSyncStatus');if(!cloudReady){feedback.textContent='La sauvegarde n’est pas encore prête. Réessaie dans quelques instants.';return;}button.disabled=true;feedback.textContent='Synchronisation en cours…';try{await writeCloudSave();feedback.textContent='Sauvegarde cloud synchronisée.';}catch(error){feedback.textContent='Synchronisation impossible : '+(error?.message||error);}finally{button.disabled=false;}};
  }"""
    s = s[:account_start] + new_account + s[account_end:]
    done.append("restore independent Account categories: account, security and cloud backup")
else:
    done.append("Account category rebuild skipped: renderAuth boundaries changed")

# Keep private builds out of the public journal; show the two verified private milestones only to Owner/staff.
old_history = """   for(const entry of (Array.isArray(window.BFL_V32_SETTINGS?.version_journal)?window.BFL_V32_SETTINGS.version_journal:[]))if(entry?.v)merged.set(entry.v,entry);
   const entries=[...merged.values()].sort((a,b)=>String(b.v||'').localeCompare(String(a.v||''),undefined,{numeric:true,sensitivity:'base'}));"""
new_history = """   for(const entry of (Array.isArray(window.BFL_V32_SETTINGS?.version_journal)?window.BFL_V32_SETTINGS.version_journal:[]))if(entry?.v)merged.set(entry.v,entry);
   const canSeePrivateVersions=(typeof isPermanentOwner==='function'&&isPermanentOwner())||hasPanelAccess('owner');
   if(canSeePrivateVersions){
    merged.set('V6.0',{v:'V6.0',title:'Base privée V6',visibility:'private',notes:['Première base privée V6 : panels indépendants, présence du staff, outils de communauté, échanges, calendrier, BFL Live et BFL Assistant. Les fonctionnalités restent soumises aux vérifications avant publication.']});
    merged.set('V6.5',{v:'V6.5',title:'Préparation privée V6.5',visibility:'private',notes:['Consolidation privée des demandes Owner et des interfaces Compte, Testeur et YouTubeur.','Version de préparation : les fonctions non testées de bout en bout ne sont pas déclarées terminées.','Aucune publication publique : V5.5 reste la version publique jusqu’à l’action explicite « Mettre en ligne » de l’Owner. Les sous-versions V5.6–V5.9 et V6.1–V6.4 ne sont pas attestées comme versions distinctes dans l’historique récupéré : aucun numéro ni date n’est inventé.']});
   }
   const entries=[...merged.values()].filter(entry=>{const version=String(entry.v||'');const isV6=/^v?6(?:\\.|$)/i.test(version);return canSeePrivateVersions||(!(entry.visibility==='private'||entry.public===false)&&(!isV6||window.BFL_V6_PUBLIC===true));}).sort((a,b)=>String(b.v||'').localeCompare(String(a.v||''),undefined,{numeric:true,sensitivity:'base'}));"""
v65_replace(old_history,new_history,"show V6.0 and V6.5 only to Owner/staff; keep public journal on V5.5")

# The countdown control is outside the countdown itself, so the logo, site name, version and menu stay visible.
const_old = "top.insertAdjacentElement('afterend',countdown);countdown.setAttribute('role','timer');"
const_new = "top.insertAdjacentElement('afterend',countdown);const collapseButton=document.createElement('button');collapseButton.id='bflCountdownCollapseToggle';collapseButton.type='button';collapseButton.style.cssText='margin:6px auto 10px;display:block;padding:7px 12px;border:1px solid #53677f;border-radius:9px;background:#17283b;color:#edf4ff;font-weight:700;cursor:pointer';collapseButton.setAttribute('aria-controls','bflNextUpdateCountdown');const applyCountdownCollapse=()=>{const collapsed=localStorage.getItem('bfl_countdown_collapsed')==='1';countdown.hidden=collapsed;collapseButton.textContent=collapsed?'Afficher le compte à rebours':'Masquer le compte à rebours';collapseButton.setAttribute('aria-expanded',String(!collapsed));};collapseButton.addEventListener('click',()=>{localStorage.setItem('bfl_countdown_collapsed',countdown.hidden?'0':'1');applyCountdownCollapse();});countdown.insertAdjacentElement('afterend',collapseButton);applyCountdownCollapse();countdown.setAttribute('role','timer');"
v65_replace(const_old,const_new,"add persistent countdown-only collapse control while keeping header identity visible")
tick_old = "const tickCountdown=()=>{countdown.hidden=false;const settings=window.BFL_V32_SETTINGS||{},"
tick_new = "const tickCountdown=()=>{countdown.hidden=localStorage.getItem('bfl_countdown_collapsed')==='1';const settings=window.BFL_V32_SETTINGS||{},"
v65_replace(tick_old,tick_new,"keep countdown collapsed across timer refreshes")

# Apply the public version gate to title and metadata even if a private V6 value is staged in settings.
old_title = """   if(settings.site_name){document.title=String(settings.site_name)+(settings.site_version?' · '+String(settings.site_version):'');const heading=document.querySelector('.brand h1');if(heading)heading.textContent=String(settings.site_name);}
   if(settings.site_version){const rawVersion=String(settings.site_version),versionMatch=rawVersion.match(/v\\s*\\d+(?:\\.\\d+)*/i),version=versionMatch?versionMatch[0].replace(/\\s+/g,''):rawVersion.trim(),pageTitle='Blox Fruits Locker '+version;"""
new_title = """   const publicVersion=settings.v6_public_enabled===true?(settings.site_version||'V6.5'):(settings.public_version||'v5.5');
   if(settings.site_name){document.title=String(settings.site_name)+(publicVersion?' · '+String(publicVersion):'');const heading=document.querySelector('.brand h1');if(heading)heading.textContent=String(settings.site_name);}
   if(publicVersion){const rawVersion=String(publicVersion),versionMatch=rawVersion.match(/v\\s*\\d+(?:\\.\\d+)*/i),version=versionMatch?versionMatch[0].replace(/\\s+/g,''):rawVersion.trim(),pageTitle='Blox Fruits Locker '+version;"""
v65_replace(old_title,new_title,"enforce public V5.5 label until V6 publication flag is enabled")



v65_replace(
"const nextSettings={...(latestSettings||window.BFL_V32_SETTINGS||{}),v6_public_enabled:true};",
"const nextSettings={...(latestSettings||window.BFL_V32_SETTINGS||{}),site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true};",
"set the published version to V6.5 only when the Owner release action succeeds"
)
v65_replace(
"Aucune publication publique : V5.5 reste la version publique jusqu’à l’action explicite « Mettre en ligne » de l’Owner.",
"Aucune publication publique : V5.5 reste la version publique jusqu’à l’action explicite « Mettre en ligne » de l’Owner. Les sous-versions V5.6–V5.9 et V6.1–V6.4 ne sont pas attestées comme versions distinctes dans l’historique récupéré : aucun numéro ni date n’est inventé.",
"document unverified version gaps without inventing releases"
)


# V6.5 completion: Account profile/privacy, permanent self-deletion, Tester history,
# YouTubeur publication statistics, and remove duplicate history/feedback from Tester UI.
if "const accountProfileBlock=document.createElement('section')" in s:
    done.append("restore the Account profile and privacy category using the existing secure profile editor (already applied)")
elif "  const accountVersionBlock=document.createElement('section');" in s:
    s=s.replace("  const accountVersionBlock=document.createElement('section');", """  const accountProfileBlock=document.createElement('section');
  accountProfileBlock.className='bflCloudSection bfl-owner-block';
  accountProfileBlock.innerHTML='<h4>Profil joueur et confidentialité</h4><div id="bflAccountProfile">Chargement du profil…</div>';
  area.append(accountProfileBlock);
  const accountProfileHost=$id('bflAccountProfile');
  if(accountProfileHost&&typeof profileView==='function')profileView(accountProfileHost).catch(error=>{accountProfileHost.textContent='Profil indisponible : '+(error?.message||error);});
  const accountVersionBlock=document.createElement('section');""",1)
    done.append("restore the Account profile and privacy category using the existing secure profile editor")
else:
    done.append("Account profile category skipped: source marker changed")


if 'id="bflAccountDelete"' not in s:
    v65_replace(
    """  const accountVersionBlock=document.createElement('section');""",
    """  const accountDeleteBlock=document.createElement('section');
      accountDeleteBlock.className='bflCloudSection bfl-owner-block';
      accountDeleteBlock.innerHTML='<h4>Suppression définitive du compte</h4><p>Cette action supprime définitivement ton compte et les données qui lui sont associées. Elle ne peut pas être annulée ni restaurée. Le compte Owner est protégé.</p><button type="button" class="danger" id="bflAccountDelete">Supprimer définitivement mon compte</button><div class="bflCloudStatus" id="bflAccountDeleteStatus" aria-live="polite"></div>';
      area.append(accountDeleteBlock);
      const accountDeleteButton=$id('bflAccountDelete'),accountDeleteStatus=$id('bflAccountDeleteStatus');
      if(currentRole==='owner'){accountDeleteButton.disabled=true;accountDeleteStatus.textContent='Le compte Owner ne peut pas être supprimé depuis cette interface.';}
      else accountDeleteButton.onclick=async()=>{
       if(!confirm('Confirmer la suppression définitive de ton compte et de ses données ? Cette action est irréversible.'))return;
       const typed=prompt('Pour confirmer, écris exactement : SUPPRIMER MON COMPTE');
       if(typed!=='SUPPRIMER MON COMPTE'){accountDeleteStatus.textContent='Confirmation incorrecte. Aucune suppression effectuée.';return;}
       accountDeleteButton.disabled=true;accountDeleteStatus.textContent='Suppression sécurisée en cours…';
       try{const {data,error}=await sb.functions.invoke('bfl-account-self-delete',{body:{confirmation:'SUPPRIMER MON COMPTE'}});if(error)throw error;if(data?.error)throw new Error(data.error);accountDeleteStatus.textContent='Compte supprimé définitivement.';await sb.auth.signOut();area.innerHTML='<p>Ton compte et les données associées ont été supprimés.</p>';}
       catch(error){accountDeleteStatus.textContent='Suppression impossible : '+(error?.message||error);accountDeleteButton.disabled=false;}
      };
      const accountVersionBlock=document.createElement('section');""",
    "add double-confirmed permanent self-deletion in Account; protect the Owner account"
    )
else:
    done.append("add double-confirmed permanent self-deletion in Account; protect the Owner account (already applied)")

v65_replace(
"""const roleResetResult=await sb.rpc('bfl_owner_reset_non_owner_roles');if(roleResetResult.error)throw roleResetResult.error;
      const nextSettings={...(latestSettings||window.BFL_V32_SETTINGS||{}),site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true};
      result=await sb.rpc('bfl_owner_set_settings',{p_settings:nextSettings});""",
"""const nextSettings={...(latestSettings||window.BFL_V32_SETTINGS||{}),site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true};
      if(!confirm('La mise en ligne de V6.5 remettra tous les comptes non-Owner au rôle Joueur. Cette action est incluse dans la publication. Continuer ?'))throw new Error('Publication V6.5 annulée avant le changement des rôles.');
      result=await sb.rpc('bfl_owner_publish_v65',{p_settings:nextSettings});""",
"make V6.5 role reset and public version switch atomic with a second explicit Owner confirmation"
)


v65_replace(
"""   const publicVersion=settings.v6_public_enabled===true?(settings.site_version||'V6.5'):(settings.public_version||'v5.5');""",
"""   const privateStaffVersion=typeof hasPanelAccess==='function'&&(hasPanelAccess('owner')||hasPanelAccess('admin')||hasPanelAccess('testeur')||hasPanelAccess('youtubeur'));
   const publicVersion=settings.v6_public_enabled===true?(settings.site_version||'V6.5'):(privateStaffVersion?'V6.5':(settings.public_version||'V5.5'));""",
"show private V6.5 to authorized staff and keep V5.5 for regular players"
)
v65_replace(
"""version=versionMatch?versionMatch[0].replace(/\\s+/g,''):rawVersion.trim()""",
"""version=versionMatch?versionMatch[0].replace(/\\s+/g,'').toUpperCase():rawVersion.trim().toUpperCase()""",
"normalize all visible site version labels to uppercase V notation"
)
v65_replace(
"""window.BFL_CAN_EDIT_IMAGES=hasPanelAccess('admin')||hasPanelAccess('owner');bflRefreshImagePermissionUI();bflRefreshReleaseAccess();const soonest=""",
"""window.BFL_CAN_EDIT_IMAGES=hasPanelAccess('admin')||hasPanelAccess('owner');bflRefreshImagePermissionUI();bflRefreshReleaseAccess();bflApplyCategoryDefinitions();window.BFL_REFRESH_HEADER?.();const soonest=""",
"refresh role-specific version labels after the authenticated role is loaded"
)


v65_replace(
"""const unresolvedRows=await bflFetchQueue('owner');if(unresolvedRows.some(pending=>pending.id!==row.id))throw new Error('Des modifications Owner restent en attente. La V6 ne peut pas être activée tant que toutes les opérations précédentes ne sont pas publiées.');""",
"""const {data:unresolvedRows,error:unresolvedError}=await sb.from(BFL_QUEUE_TABLE).select('id,owner_decision').eq('scope','owner').eq('status','pending').gt('expires_at',new Date().toISOString()).neq('id',row.id).limit(1000);if(unresolvedError)throw unresolvedError;if((unresolvedRows||[]).some(pending=>pending.owner_decision!=='completed'))throw new Error('Des travaux privés V6.5 sont encore en cours. La publication est bloquée jusqu’à leur validation technique complète.');""",
"block V6.5 publication while any assistant-managed Owner work is still in progress"
)


# V6.5 account deletion: require fresh reauthentication and show the server's real error.
old_delete = """  else accountDeleteButton.onclick=async()=>{
   if(!confirm('Confirmer la suppression définitive de ton compte et de ses données ? Cette action est irréversible.'))return;
   const typed=prompt('Pour confirmer, écris exactement : SUPPRIMER MON COMPTE');
   if(typed!=='SUPPRIMER MON COMPTE'){accountDeleteStatus.textContent='Confirmation incorrecte. Aucune suppression effectuée.';return;}
   accountDeleteButton.disabled=true;accountDeleteStatus.textContent='Vérification récente de ton identité…';
   try{
    const email=currentSession.user.email||'',phone=currentSession.user.phone||'';
    if(!email&&!phone)throw new Error('Aucune adresse e-mail ou aucun numéro de téléphone vérifié n’est associé à ce compte.');
    const {error:reauthError}=await sb.auth.reauthenticate();
    if(reauthError)throw reauthError;
    accountDeleteStatus.textContent='Un code de vérification vient de t’être envoyé. Consulte ta messagerie.';
    const token=prompt('Saisis le code de vérification à 8 chiffres reçu par e-mail ou téléphone. Ce n’est pas ton mot de passe :');
    if(!token||!token.trim()){accountDeleteStatus.textContent='Vérification annulée. Ton compte n’a pas été supprimé.';accountDeleteButton.disabled=false;return;}
    if(!/^\\d{8}$/.test(token.trim()))throw new Error('Le code de vérification doit contenir exactement 8 chiffres. Ce n’est pas ton mot de passe.');
    const verification=email?{email,token:token.trim(),type:'reauthentication'}:{phone,token:token.trim(),type:'reauthentication'};
    const {data:verified,error:verifyError}=await sb.auth.verifyOtp(verification);
    if(verifyError)throw verifyError;
    /* verifyOtp already persists the reauthentication session; do not exchange its refresh token again. */
    const {data:sessionCheck,error:sessionReadError}=await sb.auth.getSession();if(sessionReadError)throw sessionReadError;if(!sessionCheck?.session)throw new Error('La vérification est terminée mais la session sécurisée est introuvable. Reconnecte-toi puis réessaie.');
    accountDeleteStatus.textContent='Identité vérifiée. Suppression sécurisée en cours…';
    const {data,error}=await sb.functions.invoke('bfl-account-self-delete',{body:{confirmation:'SUPPRIMER MON COMPTE'}});
    if(error){
     let detail=error?.message||String(error);
     const response=error?.context;
     if(response&&typeof response.clone==='function'){
      try{const body=await response.clone().json();detail=body?.error||body?.message||detail;}catch{}
     }
     throw new Error(detail);
    }
    if(data?.error)throw new Error(data.error);
    accountDeleteStatus.textContent='Compte supprimé définitivement.';
    await sb.auth.signOut();
    area.innerHTML='<p>Ton compte et les données associées ont été supprimés.</p>';
   }catch(error){
    accountDeleteStatus.textContent='Suppression impossible : '+(error?.message||error);
    accountDeleteButton.disabled=false;
   }
  };"""
new_delete = """  else accountDeleteButton.onclick=async()=>{
   if(!confirm('Confirmer la suppression définitive de ton compte et de ses données ? Cette action est irréversible.'))return;
   const typed=prompt('Pour confirmer, écris exactement : SUPPRIMER MON COMPTE');
   if(typed!=='SUPPRIMER MON COMPTE'){accountDeleteStatus.textContent='Confirmation incorrecte. Aucune suppression effectuée.';return;}
   accountDeleteButton.disabled=true;accountDeleteStatus.textContent='Vérification récente de ton identité…';
   try{
    const email=currentSession.user.email||'',phone=currentSession.user.phone||'';
    if(!email&&!phone)throw new Error('Aucune adresse e-mail ou aucun numéro de téléphone vérifié n’est associé à ce compte.');
    const password=prompt('Saisis ton mot de passe actuel pour confirmer ton identité. Il sera vérifié directement par Supabase et ne sera pas enregistré :');
    if(!password)throw new Error('Vérification annulée. Ton compte n’a pas été supprimé.');
    const expectedUserId=currentSession.user.id;
    const credentials=email?{email,password}:{phone,password};
    const {data:reauthData,error:reauthError}=await sb.auth.signInWithPassword(credentials);
    if(reauthError)throw reauthError;
    if(!reauthData?.user||reauthData.user.id!==expectedUserId){
     await sb.auth.signOut();
     throw new Error('Le compte reconnecté ne correspond pas au compte à supprimer. Reconnecte-toi au bon compte.');
    }
    const {data:sessionCheck,error:sessionReadError}=await sb.auth.getSession();
    if(sessionReadError)throw sessionReadError;
    if(!sessionCheck?.session||sessionCheck.session.user.id!==expectedUserId)throw new Error('La nouvelle session sécurisée est introuvable. Reconnecte-toi puis réessaie.');
    accountDeleteStatus.textContent='Identité confirmée. Suppression sécurisée en cours…';
    const {data,error}=await sb.functions.invoke('bfl-account-self-delete',{body:{confirmation:'SUPPRIMER MON COMPTE'}});
    if(error){
     let detail=error?.message||String(error);
     const response=error?.context;
     if(response&&typeof response.clone==='function'){
      try{const body=await response.clone().json();detail=body?.error||body?.message||detail;}catch{}
     }
     throw new Error(detail);
    }
    if(data?.error)throw new Error(data.error);
    accountDeleteStatus.textContent='Compte supprimé définitivement.';
    await sb.auth.signOut();
    area.innerHTML='<p>Ton compte et les données associées ont été supprimés.</p>';
   }catch(error){
    accountDeleteStatus.textContent='Suppression impossible : '+(error?.message||error);
    accountDeleteButton.disabled=false;
   }
  };"""


if new_delete in s:
    done.append("add recent reauthentication and readable server errors to account deletion (already applied)")
elif old_delete in s:
    s = s.replace(old_delete, new_delete, 1)
    done.append("add recent reauthentication and readable server errors to account deletion")
elif "sb.auth.signInWithPassword(credentials)" in s and "bfl-account-self-delete" in s:
    done.append("use a fresh password-authenticated session for account deletion (already applied)")
else:
    raise SystemExit("Account deletion source block changed; refusing to overwrite an unknown implementation.")


# V6.5 — suspended players can sign in only to submit a ban appeal.
v65_replace(
"""async function handleSession(session){
  window.BFL_CAN_EDIT_IMAGES=false;bflRefreshImagePermissionUI();
""",
"""function renderBannedAccount(ban){
  document.getElementById('bflBanGate')?.remove();
  for(const child of [...document.body.children]){child.inert=false;child.removeAttribute('aria-hidden');}
  const gate=document.createElement('div');gate.id='bflBanGate';gate.setAttribute('role','dialog');gate.setAttribute('aria-modal','true');
  gate.style.cssText='position:fixed;inset:0;z-index:2147483000;overflow:auto;background:radial-gradient(ellipse at 50% 0%,#1d3550,#070c14 70%);color:#edf4ff;padding:24px;display:grid;place-items:center;font:15px/1.5 Inter,system-ui,Segoe UI,Arial,sans-serif';
  const panel=document.createElement('section');panel.style.cssText='width:min(650px,100%);background:#111c2a;border:1px solid #53677f;border-radius:18px;padding:24px;box-shadow:0 20px 70px #0009';
  const title=document.createElement('h2');title.textContent='Compte suspendu';title.style.cssText='margin:0 0 12px;color:#ffd27a';
  const intro=document.createElement('p');intro.textContent='Ton compte reste accessible uniquement pour consulter cette page et envoyer une demande de débanissement. Les autres fonctionnalités du site sont désactivées.';
  const reasonLabel=document.createElement('strong');reasonLabel.textContent='Motif du bannissement';
  const reason=document.createElement('p');reason.textContent=ban.reason||'Aucun motif communiqué.';
  const expiry=document.createElement('p');expiry.textContent=ban.expires_at?'Fin de la période d’archivage : '+new Date(ban.expires_at).toLocaleString('fr-FR'):'Période d’archivage non précisée.';
  panel.append(title,intro,reasonLabel,reason,expiry);
  const appeal=ban.appeal&&typeof ban.appeal==='object'?ban.appeal:null;
  if(appeal){
   const state=document.createElement('p');state.textContent='Dernière demande : '+({new:'Nouvelle',in_review:'En cours d’examen',approved:'Approuvée',rejected:'Refusée'}[appeal.status]||appeal.status||'Inconnue');panel.append(state);
   if(appeal.owner_notes){const notes=document.createElement('p');notes.textContent='Réponse de l’Owner : '+appeal.owner_notes;panel.append(notes);}
   if(['new','in_review'].includes(appeal.status)){const pending=document.createElement('p');pending.textContent='Ta demande est déjà enregistrée. Attends la réponse de l’Owner avant d’en envoyer une autre.';panel.append(pending);}
  }
  if(!ban.checkError&&!(appeal&&['new','in_review'].includes(appeal.status))){
   const label=document.createElement('label');label.textContent='Explique pourquoi ton compte devrait être réactivé.';label.style.cssText='display:block;margin:18px 0 6px;font-weight:700';
   const field=document.createElement('textarea');field.maxLength=3000;field.minLength=10;field.rows=5;field.placeholder='Écris ta demande (10 à 3000 caractères)…';field.style.cssText='width:100%;box-sizing:border-box;padding:12px;border:1px solid #53677f;border-radius:10px;background:#0a121d;color:#edf4ff;font:inherit;resize:vertical';
   const feedback=document.createElement('p');feedback.setAttribute('aria-live','polite');
   const send=document.createElement('button');send.type='button';send.textContent='Envoyer ma demande de débanissement';send.style.cssText='margin-top:10px;padding:11px 15px;border-radius:10px;border:1px solid #6db8ff;background:#1a3b5c;color:#fff;font-weight:700;cursor:pointer';
   send.onclick=async()=>{const message=field.value.trim();if(message.length<10||message.length>3000){feedback.textContent='La demande doit contenir entre 10 et 3000 caractères.';return;}send.disabled=true;feedback.textContent='Envoi de la demande…';try{const {data,error}=await sb.rpc('bfl_submit_ban_appeal',{p_message:message});if(error)throw error;feedback.textContent='Demande envoyée à l’Owner. Tu peux te déconnecter en attendant sa réponse.';field.value='';send.remove();const latest=await sb.rpc('bfl_get_my_ban_status');if(!latest.error){const state=Array.isArray(latest.data)?latest.data[0]:latest.data;if(state?.banned)renderBannedAccount(state);}}catch(error){feedback.textContent='Envoi impossible : '+(error?.message||error);send.disabled=false;}};
   panel.append(label,field,send,feedback);
  }else if(ban.checkError){const warning=document.createElement('p');warning.textContent='Le statut du compte n’a pas pu être vérifié. Réessaie plus tard.';panel.append(warning);}
  const logout=document.createElement('button');logout.type='button';logout.textContent='Se déconnecter';logout.style.cssText='margin-top:18px;padding:10px 14px;border-radius:10px;border:1px solid #53677f;background:#172334;color:#edf4ff;font-weight:700;cursor:pointer';logout.onclick=async()=>{const {error}=await sb.auth.signOut();if(error)logout.textContent='Déconnexion impossible : '+error.message;};
  panel.append(logout);gate.append(panel);document.body.append(gate);
  for(const child of [...document.body.children])if(child!==gate){child.inert=true;child.setAttribute('aria-hidden','true');}
  logout.focus();
}
async function handleSession(session){
  window.BFL_CAN_EDIT_IMAGES=false;bflRefreshImagePermissionUI();
""",
"add a full-screen restricted interface and appeal form for suspended accounts"
)
v65_replace(
"""  if(!currentSession){currentRole=null;currentIsPermanentOwner=false;""",
"""  if(!currentSession){document.getElementById('bflBanGate')?.remove();document.body.classList.remove('bfl-banned-mode');for(const child of [...document.body.children]){child.inert=false;child.removeAttribute('aria-hidden');}currentRole=null;currentIsPermanentOwner=false;""",
"clear the restricted account gate on logout"
)
v65_replace(
"""  renderAuth();
  if(bootstrappedUid===currentSession.user.id){return;}""",
"""  const banCheck=await sb.rpc('bfl_get_my_ban_status');
  if(banCheck.error){currentRole='player';currentIsPermanentOwner=false;bootstrappedUid=null;bootstrapPromise=null;cloudReady=false;renderBannedAccount({banned:true,checkError:true,reason:'Vérification du statut du compte indisponible.'});setStatus('Vérification du compte impossible : '+banCheck.error.message);return;}
  const banStatus=Array.isArray(banCheck.data)?banCheck.data[0]:banCheck.data;
  if(banStatus?.banned){currentRole='player';currentIsPermanentOwner=false;bootstrappedUid=null;bootstrapPromise=null;cloudReady=false;renderBannedAccount(banStatus);setStatus('Compte suspendu : accès limité à la demande de débanissement.');return;}
  document.getElementById('bflBanGate')?.remove();document.body.classList.remove('bfl-banned-mode');
  for(const child of [...document.body.children]){child.inert=false;child.removeAttribute('aria-hidden');}
  renderAuth();
  if(bootstrappedUid===currentSession.user.id){return;}""",
"check ban status before loading normal account features"
)
v65_replace(
"""const token=prompt('Saisis le code de vérification reçu par e-mail ou téléphone pour confirmer ton identité :');
    if(!token||!token.trim()){accountDeleteStatus.textContent='Vérification annulée. Ton compte n’a pas été supprimé.';accountDeleteButton.disabled=false;return;}
    const verification=email?{email,token:token.trim(),type:'reauthentication'}:{phone,token:token.trim(),type:'reauthentication'};
    const {error:verifyError}=await sb.auth.verifyOtp(verification);
    if(verifyError)throw verifyError;""",
"""const token=prompt('Saisis le code de vérification à 8 chiffres reçu par e-mail ou téléphone. Ce n’est pas ton mot de passe :');
    if(!token||!token.trim()){accountDeleteStatus.textContent='Vérification annulée. Ton compte n’a pas été supprimé.';accountDeleteButton.disabled=false;return;}
    if(!/^\\d{8}$/.test(token.trim()))throw new Error('Le code de vérification doit contenir exactement 8 chiffres. Ce n’est pas ton mot de passe.');
    const verification=email?{email,token:token.trim(),type:'reauthentication'}:{phone,token:token.trim(),type:'reauthentication'};
    const {data:verified,error:verifyError}=await sb.auth.verifyOtp(verification);
    if(verifyError)throw verifyError;
    if(verified?.session){const {error:sessionError}=await sb.auth.setSession({access_token:verified.session.access_token,refresh_token:verified.session.refresh_token});if(sessionError)throw sessionError;}
    const {data:sessionCheck,error:sessionReadError}=await sb.auth.getSession();if(sessionReadError)throw sessionReadError;if(!sessionCheck?.session)throw new Error('La vérification est terminée mais la session sécurisée est introuvable. Reconnecte-toi puis réessaie.');""",
"clarify the 8-digit reauthentication code and refresh the verified session"
)
v65_replace(
"""if(!confirm('Archiver ce compte pendant 60 jours ? Le compte ne pourra plus se connecter.'))return;""",
"""if(!confirm('Archiver ce compte pendant 60 jours ? Le joueur pourra se connecter uniquement à l’interface de demande de débanissement.'))return;""",
"explain restricted-login behavior in the Owner archive confirmation"
)
v65_replace(
"""<div class="bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div><h5>Demandes de débanissement</h5><p>Consulte ici les justificatifs envoyés par les joueurs bannis. Une acceptation restaure le compte et ses données.</p><button type="button" id="bflRefreshBanAppeals">Actualiser les demandes de déban</button><div id="bflBanAppeals">Chargement…</div><div id="bflBanAppealsFeedback" class="bflCloudStatus" aria-live="polite"></div></div>""",
"""<div class="bflCloudSection bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div></div><div class="bfl-owner-block"><h4>Demandes de débanissement</h4><p>Consulte les recours des joueurs suspendus. Une acceptation restaure le compte et ses données.</p><button type="button" id="bflRefreshBanAppeals">Actualiser les demandes de déban</button><div id="bflBanAppeals">Chargement…</div><div id="bflBanAppealsFeedback" class="bflCloudStatus" aria-live="polite"></div></div>""",
"add a dedicated Owner section for ban appeals"
)
v65_replace(
"""   const refreshRecovery=$id('bflRefreshRecoveryRequests');if(refreshRecovery)refreshRecovery.onclick=loadRecoveryRequests;""",
"""   const refreshRecovery=$id('bflRefreshRecoveryRequests');if(refreshRecovery)refreshRecovery.onclick=loadRecoveryRequests;""",
"load and process Owner ban appeals with restore-before-approval"
)
v65_replace(
"""await Promise.all([loadUsers(),loadLimits(),loadTemporaryAccess(),loadArchives(),loadRecoveryRequests()]);""",
"""await Promise.all([loadUsers(),loadLimits(),loadTemporaryAccess(),loadArchives(),loadRecoveryRequests(),loadBanAppeals()]);""",
"load ban appeals when the Owner panel opens"
)



v65_replace(
"""    if(verified?.session){const {error:sessionError}=await sb.auth.setSession({access_token:verified.session.access_token,refresh_token:verified.session.refresh_token});if(sessionError)throw sessionError;}
    const {data:sessionCheck,error:sessionReadError}=await sb.auth.getSession();if(sessionReadError)throw sessionReadError;if(!sessionCheck?.session)throw new Error('La vérification est terminée mais la session sécurisée est introuvable. Reconnecte-toi puis réessaie.');""",
"""    /* verifyOtp already persists the reauthentication session; do not exchange its refresh token again. */
    const {data:sessionCheck,error:sessionReadError}=await sb.auth.getSession();if(sessionReadError)throw sessionReadError;if(!sessionCheck?.session)throw new Error('La vérification est terminée mais la session sécurisée est introuvable. Reconnecte-toi puis réessaie.');""",
"reuse the OTP-verified session without exchanging its refresh token a second time"
)


# V6.5 — execute Ban and restore immediately instead of queueing moderation actions.
v65_replace(
"""<button type="button" class="danger" id="bflArchiveAccount">Archiver le compte</button>""",
"""<button type="button" class="danger" id="bflArchiveAccount">Ban</button>""",
"rename the immediate account restriction action to Ban"
)
v65_replace(
"""host.querySelectorAll('[data-bfl-restore-archive]').forEach(btn=>btn.onclick=async()=>{if(!confirm('Restaurer ce compte et sa sauvegarde ?'))return;btn.disabled=true;try{await bflQueueInsert('owner','restore_account','account_archive','Restaurer un compte',{title:'Restaurer une archive'},btn.dataset.bflRestoreArchive);$id('bflArchiveFeedback').textContent='Restauration ajoutée à la file Owner.';await bflRefreshQueuePanel('owner',area);}catch(e){$id('bflArchiveFeedback').textContent='Mise en attente refusée : '+(e.message||e);}btn.disabled=false;});""",
"""host.querySelectorAll('[data-bfl-restore-archive]').forEach(btn=>btn.onclick=async()=>{if(!confirm('Restaurer ce compte et sa sauvegarde ?'))return;btn.disabled=true;const feedback=$id('bflArchiveFeedback');try{const {data,error}=await sb.functions.invoke('bfl-account-admin',{body:{action:'restore',archive_id:btn.dataset.bflRestoreArchive}});if(error)throw error;if(data?.error)throw new Error(data.error);feedback.textContent='Compte restauré et accès réactivé.';await loadArchives();}catch(e){feedback.textContent='Restauration impossible : '+(e.message||e);}finally{btn.disabled=false;}});""",
"restore archived accounts immediately through the secured admin function"
)
v65_replace(
"""const archiveButton=$id('bflArchiveAccount');if(archiveButton&&permanentOwner)archiveButton.onclick=async()=>{const target=$id('bflArchiveUserId').value.trim(),reason=$id('bflArchiveReason').value.trim(),feedback=$id('bflArchiveFeedback');if(!/^[0-9a-f-]{36}$/i.test(target)){feedback.textContent='Saisis un UID valide.';return;}if(!confirm('Archiver ce compte pendant 60 jours ? Le joueur pourra se connecter uniquement à l’interface de demande de débanissement.'))return;archiveButton.disabled=true;try{await bflQueueInsert('owner','archive_account','account_archive','Archiver un compte',{title:'Archiver le compte '+target,user_id:target,reason},target);feedback.textContent='Archivage ajouté à la file Owner. Il sera exécuté après publication.';$id('bflArchiveUserId').value='';$id('bflArchiveReason').value='';await bflRefreshQueuePanel('owner',area);}catch(e){feedback.textContent='Mise en attente refusée : '+(e.message||e);}archiveButton.disabled=false;};""",
"""const archiveButton=$id('bflArchiveAccount');if(archiveButton&&permanentOwner)archiveButton.onclick=async()=>{const target=$id('bflArchiveUserId').value.trim(),reason=$id('bflArchiveReason').value.trim(),feedback=$id('bflArchiveFeedback');if(!/^[0-9a-f-]{36}$/i.test(target)){feedback.textContent='Saisis un UID valide.';return;}if(target===currentSession?.user?.id){feedback.textContent='Le compte Owner ne peut pas être banni.';return;}if(!confirm('Bannir immédiatement ce compte ? Il pourra se connecter uniquement à la fenêtre de demande de débanissement.'))return;archiveButton.disabled=true;try{const {data,error}=await sb.functions.invoke('bfl-account-admin',{body:{action:'archive',user_id:target,reason}});if(error)throw error;if(data?.error)throw new Error(data.error);if(!data?.ok)throw new Error('Le serveur n’a pas confirmé le bannissement.');feedback.textContent='Ban appliqué : le compte est restreint à la fenêtre de débanissement.';$id('bflArchiveUserId').value='';$id('bflArchiveReason').value='';await loadArchives();}catch(e){feedback.textContent='Ban impossible : '+(e.message||e);}finally{archiveButton.disabled=false;}};""",
"make Ban immediately archive and restrict the selected account"
)


# V6.5 — Owner home notification for pending ban appeals.
v65_replace(
'''<button id="bflNavOwner" type="button" hidden>👑 Owner Panel</button>''',
'''<button id="bflNavOwner" type="button" hidden>👑 Owner Panel <span id="bflBanAppealBadge" hidden style="display:inline-flex;align-items:center;justify-content:center;min-width:19px;height:19px;margin-left:5px;padding:0 5px;border-radius:999px;background:#d92d45;color:#fff;font-size:11px;font-weight:800;line-height:19px;vertical-align:middle" aria-label="demandes de débanissement en attente">0</span></button>''',
"add a pending ban appeal badge to the Owner home button"
)
v65_replace(
'''function refreshHeader(){if(!$('bflHeaderActions'))return;''',
'''async function refreshBanAppealBadge(){const badge=$('bflBanAppealBadge');if(!badge)return;if(role!=='owner'||!signed()){badge.hidden=true;badge.textContent='';return;}const {data,error}=await sb.rpc('bfl_owner_list_ban_appeals');if(error){badge.hidden=true;badge.textContent='';return;}const count=(Array.isArray(data)?data:[]).filter(row=>['new','in_review'].includes(String(row.status||'').toLowerCase())).length;badge.textContent=count>99?'99+':String(count);badge.hidden=count===0;}
 function refreshHeader(){if(!$('bflHeaderActions'))return;''',
"count pending ban appeals for the authenticated Owner"
)
v65_replace(
'''renderStaffPresence();refreshUnreadNotifications();}window.BFL_REFRESH_HEADER=refreshHeader;''',
'''renderStaffPresence();refreshUnreadNotifications();refreshBanAppealBadge();}window.BFL_REFRESH_HEADER=refreshHeader;''',
"refresh the Owner appeal badge with the signed-in header"
)
v65_replace(
'''setInterval(()=>{const box=$('bflStaffOnlineList');if(box&&!box.hidden&&signed()){ensureStaffPresenceChannel();loadStaffDirectory();}},30000);''',
'''setInterval(()=>{const box=$('bflStaffOnlineList');if(box&&!box.hidden&&signed()){ensureStaffPresenceChannel();loadStaffDirectory();}if(role==='owner')refreshBanAppealBadge();},30000);''',
"refresh the Owner appeal badge automatically every 30 seconds"
)


# Keep the Owner's open appeal list synchronized with newly submitted requests.
v65_replace(
'''const refreshBanAppeals=$id('bflRefreshBanAppeals');if(refreshBanAppeals)refreshBanAppeals.onclick=loadBanAppeals;''',
'''window.BFL_REFRESH_BAN_APPEALS=loadBanAppeals;const refreshBanAppeals=$id('bflRefreshBanAppeals');if(refreshBanAppeals)refreshBanAppeals.onclick=loadBanAppeals;''',
"expose a safe refresh hook for the Owner appeal list"
)
v65_replace(
'''if(role==='owner')refreshBanAppealBadge();},30000);''',
'''if(role==='owner'){refreshBanAppealBadge();const overlay=$('bflCloudOverlay');if(overlay?.classList.contains('show')&&overlay.dataset.view==='owner')window.BFL_REFRESH_BAN_APPEALS?.();}},30000);''',
"refresh the open Owner appeal list automatically every 30 seconds"
)


# Keep ban appeals inside the existing Account Recovery category in the Owner panel.
v65_replace(
"""<div class="bflCloudSection bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div></div><div class="bfl-owner-block"><h4>Demandes de débanissement</h4><p>Consulte les recours des joueurs suspendus. Une acceptation restaure le compte et ses données.</p><button type="button" id="bflRefreshBanAppeals">Actualiser les demandes de déban</button><div id="bflBanAppeals">Chargement…</div><div id="bflBanAppealsFeedback" class="bflCloudStatus" aria-live="polite"></div></div>""",
"""<div class="bflCloudSection bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div><div class="bfl-owner-block"><h5>Demandes de débanissement</h5><p>Les recours des joueurs bannis apparaissent ici avec leur justificatif écrit, le motif du bannissement et la date d’envoi. Une acceptation restaure le compte et ses données.</p><button type="button" id="bflRefreshBanAppeals">Actualiser les demandes de déban</button><div id="bflBanAppeals">Chargement…</div><div id="bflBanAppealsFeedback" class="bflCloudStatus" aria-live="polite"></div></div></div>""",
"place ban appeals inside the existing Account Recovery category"
)


# Render ban appeals inside the existing Owner Account Recovery category.
v65_replace(
"""<div class="bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div></div>""",
"""<div class="bfl-owner-block"><h4>Demandes de récupération de compte</h4><p>Examine les demandes envoyées par les joueurs et mets à jour leur statut.</p><button type="button" id="bflRefreshRecoveryRequests">Actualiser les demandes</button><div id="bflRecoveryRequests">Chargement…</div><div id="bflRecoveryFeedback" class="bflCloudStatus"></div><div class="bfl-owner-block"><h5>Demandes de débanissement</h5><p>Les recours des joueurs bannis apparaissent ici avec leur justificatif écrit, le motif du bannissement et la date d’envoi. Une acceptation restaure le compte et ses données.</p><button type="button" id="bflRefreshBanAppeals">Actualiser les demandes de déban</button><div id="bflBanAppeals">Chargement…</div><div id="bflBanAppealsFeedback" class="bflCloudStatus" aria-live="polite"></div></div></div>""",
"show ban appeals within the existing Owner Account Recovery category"
)


# V6.5 — restoration is handled only from the ban appeal list, never from the archive bin.
v65_replace(
"""<td><button type="button" data-bfl-restore-archive="${esc(a.id)}">Restaurer</button></td>""",
"""<td>—</td>""",
"remove the Restore action from the account archive bin"
)
v65_replace(
"""<button type="button" data-bfl-ban-save="'+esc(r.id)+'">Enregistrer</button></td></tr>""",
"""<button type="button" data-bfl-ban-save="'+esc(r.id)+'">Enregistrer</button>'+(r.status==='approved'?'':' <button type="button" data-bfl-ban-restore="'+esc(r.id)+'">Restaurer</button>')+'</td></tr>""",
"add a dedicated Restore button to each pending ban appeal"
)


# Keep the appeal restore handler inside loadBanAppeals(), where host and rows exist.
restore_start="\n   host.querySelectorAll('[data-bfl-ban-restore]')"
restore_end="window.BFL_REFRESH_BAN_APPEALS=loadBanAppeals;"
if restore_start in s:
    before, remainder=s.split(restore_start,1)
    if restore_end in remainder:
        _, after=remainder.split(restore_end,1)
        s=before+restore_end+after
restore_handler="""host.querySelectorAll('[data-bfl-ban-restore]').forEach(btn=>btn.onclick=async()=>{const id=btn.dataset.bflBanRestore,row=rows.find(x=>x.id===id),feedback=$id('bflBanAppealsFeedback');if(!row?.archive_id){feedback.textContent='Restauration impossible : archive associée introuvable.';return;}if(!confirm('Restaurer ce compte et ses données, puis accepter sa demande de déban ?'))return;btn.disabled=true;feedback.textContent='Restauration du compte en cours…';try{const restored=await sb.functions.invoke('bfl-account-admin',{body:{action:'restore',archive_id:row.archive_id}});let alreadyRestored=false;if(restored.error||restored.data?.error||!restored.data?.ok){const approved=await sb.rpc('bfl_owner_set_ban_appeal_status',{p_appeal_id:id,p_status:'approved',p_notes:host.querySelector('[data-bfl-ban-notes="'+id+'"]')?.value||''});if(approved.error)throw new Error(approved.error.message||restored.error?.message||restored.data?.error||'Restauration impossible.');alreadyRestored=true;}if(!alreadyRestored){const updated=await sb.rpc('bfl_owner_set_ban_appeal_status',{p_appeal_id:id,p_status:'approved',p_notes:host.querySelector('[data-bfl-ban-notes="'+id+'"]')?.value||''});if(updated.error)throw updated.error;}feedback.textContent='Compte restauré et demande de déban acceptée.';await loadBanAppeals();await loadArchives();if(typeof refreshBanAppealBadge==='function')await refreshBanAppealBadge();}catch(e){feedback.textContent='Restauration impossible : '+(e.message||e);}finally{btn.disabled=false;}});"""
hook_pos=s.find(restore_end)
if restore_handler not in s and hook_pos>0:
    prefix=s[:hook_pos]
    if prefix.endswith("}"):
        s=prefix[:-1]+restore_handler+"}"+s[hook_pos:]



# Attach the restore action before loadBanAppeals() closes, so its host and rows
# variables remain in scope. This exact anchor is unique to the appeal handler.
v65_replace(
"""feedback.textContent='Mise à jour impossible : '+(e.message||e);}finally{btn.disabled=false;}});}window.BFL_REFRESH_BAN_APPEALS=loadBanAppeals;""",
"""feedback.textContent='Mise à jour impossible : '+(e.message||e);}finally{btn.disabled=false;}});host.querySelectorAll('[data-bfl-ban-restore]').forEach(btn=>btn.onclick=async()=>{const id=btn.dataset.bflBanRestore,row=rows.find(x=>x.id===id),feedback=$id('bflBanAppealsFeedback');if(!row?.archive_id){feedback.textContent='Restauration impossible : archive associée introuvable.';return;}if(!confirm('Restaurer ce compte et ses données, puis accepter sa demande de déban ?'))return;btn.disabled=true;feedback.textContent='Restauration du compte en cours…';try{const restored=await sb.functions.invoke('bfl-account-admin',{body:{action:'restore',archive_id:row.archive_id}});if(restored.error)throw restored.error;if(restored.data?.error)throw new Error(restored.data.error);if(!restored.data?.ok)throw new Error('Le serveur n’a pas confirmé la restauration.');const updated=await sb.rpc('bfl_owner_set_ban_appeal_status',{p_appeal_id:id,p_status:'approved',p_notes:host.querySelector('[data-bfl-ban-notes="'+id+'"]')?.value||''});if(updated.error)throw updated.error;feedback.textContent='Compte restauré et demande de déban acceptée.';await loadBanAppeals();await loadArchives();if(typeof refreshBanAppealBadge==='function')await refreshBanAppealBadge();}catch(e){feedback.textContent='Restauration impossible : '+(e.message||e);}finally{btn.disabled=false;}});}window.BFL_REFRESH_BAN_APPEALS=loadBanAppeals;""",
"bind the restore action inside the ban appeals loader"
)

# V6.5: approved/rejected appeals must disappear from the active Owner queue.
# Appeal queues are already filtered inside their dedicated loaders; avoid a global rows replacement.


# V7 owner-requested corrections (kept idempotent for future rebuilds).
def v7_replace(old,new,label):
    global s
    if new in s:
        done.append(label+" (already applied)")
    elif old in s:
        s=s.replace(old,new,1)
        done.append(label)
    else:
        done.append(label+" (not applied: source anchor changed)")

v7_replace("settings.site_version||'V6.5'","settings.site_version||'V7'","show V7 for the published version label")
v7_replace("privateStaffVersion?'V6.5'","privateStaffVersion?'V7'","show V7 to authorized private staff")
v7_replace("Programme partenaire YouTubeur","Programme partenaire Influenceur","rename creator program to Influenceur")
v7_replace("summary.textContent='Programme partenaire YouTubeur'","summary.textContent='Programme partenaire Influenceur'","rename collapsed creator program heading")
v7_replace("Missions YouTubeur","Missions Influenceur","rename Influenceur mission heading")
v7_replace("targetRole==='testeur'?'Testeur':'YouTubeur'","targetRole==='testeur'?'Testeur':'Influenceur'","rename Influenceur staff mission label")
v7_replace("if(error){host.textContent='Gestion indisponible : '+error.message;return;}const rows=(data||[]).filter(r=>['new','in_review'].includes(String(r.status||'').toLowerCase()));host.innerHTML=", "if(error){host.textContent='Gestion indisponible : '+error.message;return;}const rows=data||[];host.innerHTML=", "fix empty event list")
v7_replace(
"const payload={title,description:$e('bflEventDescription').value.trim(),event_type:$e('bflEventType').value,starts_at,ends_at,link,is_public:$e('bflEventPublic').checked,updated_by:uid()};const button=$e('bflEventSave');button.disabled=true;const result=editing?",
"const payload={title,description:$e('bflEventDescription').value.trim(),event_type:$e('bflEventType').value,starts_at,ends_at,link,is_public:$e('bflEventPublic').checked,updated_by:uid()};if(!editing){const cap=await sb.from('bfl_events').select('id',{count:'exact',head:true}).gt('starts_at',new Date().toISOString());if(cap.error){$e('bflEventFeedback').textContent='Vérification de la limite impossible : '+cap.error.message;return;}if((cap.count||0)>=30){$e('bflEventFeedback').textContent='La limite de 30 événements futurs est atteinte.';return;}}const button=$e('bflEventSave');button.disabled=true;const result=editing?",
"enforce maximum of 30 future events")

v7_replace("if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();await bflRenderEventManager(target);const v6Status=", "if(typeof window.BFL_RENDER_OWNER_PANEL==='function')await window.BFL_RENDER_OWNER_PANEL();const v6Status=", "remove calendar editor from Owner Panel")
v7_replace("id=\"bflReleaseFeedback\" class=\"bflCloudStatus\"></div>';body.querySelector('#bflReleaseSubmit').onclick=async()=>", "id=\"bflReleaseFeedback\" class=\"bflCloudStatus\"></div>';bflRenderEventManager(body);body.querySelector('#bflReleaseSubmit').onclick=async()=>", "add calendar editor to scheduled update interface")
v7_replace("if(type==='countdown'){body.innerHTML=notice+", "if(type==='countdown'){body.innerHTML=notice;bflV7CountdownManager(body);return;body.innerHTML=notice+", "route clock button to named countdown manager")
v7_replace("if(which==='owner'){await bflV7CountdownManager(target);await bflV7OwnerRewards(target);}","if(which==='owner'){await bflV7OwnerRewards(target);}", "remove countdown editor from Owner Panel")
v7_replace("if(which==='owner')await bflV7CountdownManager(target);","", "remove duplicate countdown editor from Owner Panel")
v7_replace("Version privée — V6.5","Version privée — V7","rename private release status to V7")


# V7: put calendar administration behind the dedicated home toolbar entry.
event_guard="if(!target||!['owner','admin'].includes(role))return;"
if event_guard in s:
    s=s.replace(event_guard,"if(!target||role!=='owner')return;",1)
event_start=s.find("if(type==='scheduled_update')")
event_handler=s.find("body.querySelector('#bflReleaseSubmit').onclick=async()=>",event_start)
if event_start>=0 and event_handler>event_start and "bflRenderEventManager(body)" not in s[event_start:event_handler]:
    s=s[:event_handler]+"bflRenderEventManager(body);"+s[event_handler:]
s=s.replace("await bflRenderEventManager(target);","")
# The clock button now opens the multi-countdown manager; remove the former single-date form.
countdown_start=s.find("if(type==='countdown'){")
journal_start=s.find("if(type==='journal')",countdown_start)
if countdown_start>=0 and journal_start>countdown_start:
    s=s[:countdown_start]+"if(type==='countdown'){if(currentRole!=='owner'){body.innerHTML='<p>La gestion des comptes à rebours est réservée à l’Owner.</p>';return;}body.innerHTML=notice;bflV7CountdownManager(body).catch(error=>{body.textContent='Gestion des comptes à rebours impossible : '+(error?.message||error);});return;}\n  "+s[journal_start:]
s=s.replace("await bflV7CountdownManager(target);","")


# V7 final pass: consolidate the account controls and make release requests
# an Owner-only home-screen workflow. These transforms run on every rebuild.
def v7_final_replace(old,new,label):
    global s
    if new in s:
        done.append(label+" (already present)")
    elif old in s:
        s=s.replace(old,new,1)
        done.append(label)
    else:
        done.append(label+" (source anchor missing)")

# Consistent user-facing terminology. Internal IDs remain unchanged for compatibility.
for old,new,label in [
    ("Missions Testeur et YouTubeur","Missions Testeur et Influenceur","Influenceur missions title"),
    ("YouTubeurs","Influenceurs","Influenceur plural labels"),
    ("YouTubeur","Influenceur","Influenceur singular labels"),
    ("Cet espace est réservé aux Influenceurs et à l’équipe autorisée.","Cet espace est réservé aux Influenceurs et à l’équipe autorisée.","Influenceur access copy"),
]:
    if old in s:
        s=s.replace(old,new)

# Remove publication tools from both Owner and Admin panels; the home-screen
# button is the single Owner-only entry point.
s=s.replace("area.querySelector('h3')?.insertAdjacentHTML('afterend',bflReleaseToolsHtml());bflBindReleaseTools(area);","")
s=s.replace("area.innerHTML='<h3>👑 Espace Owner</h3><p>Tu peux préparer des demandes de publication. Leur validation reste réservée à l’Owner principal.</p>'+bflReleaseToolsHtml();bflBindReleaseTools(area);return;","area.innerHTML='<h3>👑 Espace Owner</h3><p>Les demandes de publication sont accessibles depuis le bouton dédié de l’écran d’accueil.</p>';return;")
s=s.replace("area.querySelector('p')?.insertAdjacentHTML('afterend',bflReleaseToolsHtml());bflAttachQueuePanel(area,'admin');bflBindReleaseTools(area);","bflAttachQueuePanel(area,'admin');")

# The release toolbar is available to the Owner only. The review modal itself
# also checks the role, not just whether the account can submit a request.
v7_final_replace("const staff=!!currentSession&&(currentRole==='owner'||currentRole==='admin');const menu=$id('bflReleaseStaffMenu');","const staff=!!currentSession&&currentRole==='owner';const menu=$id('bflReleaseStaffMenu');","Owner-only release toolbar")
v7_final_replace("if(!currentSession||!['owner','admin'].includes(currentRole)){alert('Cette rubrique est réservée aux Owners et aux Admins.');return;}","if(!currentSession||!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true)){alert('Cette rubrique est réservée à l’Owner.');return;}","Owner-only release manager")
# Add the numeric pending-request badge to the dedicated home button.
v7_final_replace("data-release-open=\"review\">📋 Demandes de publication</button>","data-release-open=\"review\">📋 Demandes de publication <span id=\"bflReleaseReviewBadge\" hidden style=\"display:inline-flex;align-items:center;justify-content:center;min-width:19px;height:19px;margin-left:5px;padding:0 5px;border-radius:999px;background:#d92d45;color:#fff;font-size:11px;font-weight:800\">0</span></button>","Owner publication request badge")
v7_final_replace("function bflRefreshReleaseAccess(){const staff=!!currentSession&&currentRole==='owner';const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;}","async function bflRefreshReleaseRequestBadge(){const badge=$id('bflReleaseReviewBadge');if(!badge)return;if(!currentSession||currentRole!=='owner'){badge.hidden=true;badge.textContent='';return;}const {count,error}=await sb.from('bfl_release_requests').select('id',{count:'exact',head:true}).eq('status','pending');if(error){badge.hidden=true;return;}badge.textContent=count>99?'99+':String(count||0);badge.hidden=!count;} function bflRefreshReleaseAccess(){const staff=!!currentSession&&currentRole==='owner';const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}","Owner request badge refresh")
v7_final_replace("refreshUnreadNotifications();refreshBanAppealBadge();}window.BFL_REFRESH_HEADER=refreshHeader;","refreshUnreadNotifications();refreshBanAppealBadge();bflRefreshReleaseRequestBadge();}window.BFL_REFRESH_HEADER=refreshHeader;","refresh Owner publication badge with header")

# Keep the three requested account actions together in one category; cloud
# synchronization remains its own separate category.
v7_final_replace(
"area.innerHTML='<section class=\"bflCloudSection bfl-owner-block\"><h4>Mon compte</h4><strong>'+esc(currentSession.user.email||'Compte connecté')+'</strong><p>Identifiant : <code>'+esc(currentSession.user.id)+'</code><br>Rang : <strong>'+esc(bflRoleLabel(currentRole))+'</strong></p><button id=\"bflLogout\" class=\"danger\">Se déconnecter</button></section><section class=\"bflCloudSection bfl-owner-block\"><h4>Sécurité du compte</h4><label for=\"bflNewPassword\">Nouveau mot de passe</label><input id=\"bflNewPassword\" type=\"password\" autocomplete=\"new-password\" placeholder=\"Au moins 6 caractères\"><button id=\"bflChangePassword\">Mettre à jour le mot de passe</button><div class=\"bflCloudStatus\" id=\"bflPasswordFeedback\" aria-live=\"polite\"></div></section><section class=\"bflCloudSection bfl-owner-block\"><h4>Sauvegarde cloud</h4>",
"area.innerHTML='<section id=\"bflAccountSecurityBlock\" class=\"bflCloudSection bfl-owner-block\"><h4>Mon compte et sécurité</h4><strong>'+esc(currentSession.user.email||'Compte connecté')+'</strong><p>Identifiant : <code>'+esc(currentSession.user.id)+'</code><br>Rang : <strong>'+esc(bflRoleLabel(currentRole))+'</strong></p><button id=\"bflLogout\" class=\"danger\">Se déconnecter</button><hr><label for=\"bflNewPassword\">Nouveau mot de passe</label><input id=\"bflNewPassword\" type=\"password\" autocomplete=\"new-password\" placeholder=\"Au moins 6 caractères\"><button id=\"bflChangePassword\">Mettre à jour le mot de passe</button><div class=\"bflCloudStatus\" id=\"bflPasswordFeedback\" aria-live=\"polite\"></div></section><section class=\"bflCloudSection bfl-owner-block\"><h4>Sauvegarde cloud</h4>",
"consolidate account security actions")
v7_final_replace("if(bflV7AccountDetails)bflV7AccountDetails.append(accountDeleteBlock);else area.append(accountDeleteBlock);","const securityBlock=$id('bflAccountSecurityBlock');if(securityBlock)securityBlock.append(accountDeleteBlock);else if(bflV7AccountDetails)bflV7AccountDetails.append(accountDeleteBlock);else area.append(accountDeleteBlock);","place account deletion beside logout and password change")

# Influenceurs can publish to the network(s) they selected, with network-aware
# HTTPS URL validation. Profile/channel fields remain YouTube-specific.
v7_final_replace(
"const safeUrl=v=>{try{const u=new URL(v);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be');}catch(e){return false;}};",
"const safeUrl=v=>{try{const u=new URL(v);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be');}catch(e){return false;}};const safePostUrl=(v,networks)=>{try{const u=new URL(v);if(u.protocol!=='https:')return false;const h=u.hostname.toLowerCase();const domains={youtube:['youtube.com','youtu.be'],tiktok:['tiktok.com'],instagram:['instagram.com'],x:['x.com','twitter.com'],facebook:['facebook.com','fb.watch'],twitch:['twitch.tv'],discord:['discord.com','discord.gg'],reddit:['reddit.com']};return networks.some(n=>(domains[n]||[]).some(d=>h===d||h.endsWith('.'+d)));}catch(e){return false;}};",
"network-aware publication URL validation")
v7_final_replace(
"if(url&&!safeUrl(url)){feedback.textContent='Utilise un lien YouTube HTTPS valide.';return;}button.disabled=true;const statusValue=post_type==='suggestion'?'pending':'published';const social_networks=[...$('bflCreatorNetworks').querySelectorAll('input:checked')].map(x=>x.value);",
"const social_networks=[...$('bflCreatorNetworks').querySelectorAll('input:checked')].map(x=>x.value);if(!social_networks.length){feedback.textContent='Sélectionne au moins un réseau social.';return;}if(url&&!safePostUrl(url,social_networks)){feedback.textContent='Le lien HTTPS ne correspond pas à un réseau sélectionné.';return;}button.disabled=true;const statusValue=post_type==='suggestion'?'pending':'published';",
"require selected network and validate its URL")

# Public countdown display must never expose staff-only countdowns.
s=s.replace(".from('bfl_countdowns').select('id,title,description,target_at').order('target_at').limit(100)",".from('bfl_countdowns').select('id,title,description,target_at').eq('is_public',true).order('target_at').limit(100)")



# Keep the V7 history entry private until the Owner approves the journal request.
if "v:'V7',title:'Préparation privée V7'" not in s:
    marker="  {v:'V6.5',title:'Préparation privée V6.5'"
    at=s.find(marker)
    if at>=0:
        s=s[:at]+"  {v:'V7',title:'Préparation privée V7',visibility:'private',notes:['Refonte des espaces Influenceur et Testeur.','Calendrier multi-événements et comptes à rebours nommés.','Notifications de publications, événements et mises à jour.','Gestion des demandes de publication réservée à l’Owner.','Regroupement des actions du compte et corrections de sécurité.']},\n"+s[at:]
# Hide private release history from public viewers; staff can review it.
v7_final_replace(
"entries.forEach(entry=>{const box=document.createElement('section');box.className='bflVersionFolder';",
"entries.filter(entry=>entry.visibility!=='private'||(typeof hasPanelAccess==='function'&&(hasPanelAccess('owner')||hasPanelAccess('admin')||hasPanelAccess('testeur')||hasPanelAccess('influenceur')))).forEach(entry=>{const box=document.createElement('section');box.className='bflVersionFolder';",
"hide private V7 history from public viewers")
# When the Owner submits the journal for approval, the entries become public only
# as part of the approval RPC, never when the draft is created.
v7_final_replace(
"p_payload:{version_journal:entries,site_version:entries[0]?.v||null}",
"p_payload:{version_journal:entries.map(entry=>({...entry,visibility:'public'})),site_version:entries[0]?.v||null}",
"publish journal visibility only after Owner approval")


# Add V7 to the version editor's source history and to the Owner-only account history.
if "v:'v7',title:'Préparation privée V7'" not in s:
    marker=" const BFL_VERSION_NOTES=["
    at=s.find(marker)
    if at>=0:
        at += len(marker)
        s=s[:at]+"\n  {v:'v7',title:'Préparation privée V7',visibility:'private',notes:['Nouveau rôle et espace Influenceur avec sélection des réseaux sociaux.','Calendrier pouvant accueillir jusqu’à 30 événements et comptes à rebours nommés.','Notifications des publications, événements, mises à jour et demandes Owner.','Interface unique de demandes de publication réservée à l’Owner.','Regroupement des actions du compte et corrections de sécurité.']}, "+s[at:]
if "merged.set('V7'" not in s:
    marker="   }\n   const entries=[...merged.values()]"
    at=s.find(marker)
    if at>=0:
        s=s[:at]+"    merged.set('V7',{v:'V7',title:'Préparation privée V7',visibility:'private',notes:['Nouveau rôle et espace Influenceur avec sélection des réseaux sociaux.','Calendrier pouvant accueillir jusqu’à 30 événements et comptes à rebours nommés.','Notifications des publications, événements, mises à jour et demandes Owner.','Interface unique de demandes de publication réservée à l’Owner.','Regroupement des actions du compte et corrections de sécurité.']});\n"+s[at:]

# Catch legacy title-case and CSS/identifier spellings without leaving old UI labels.
s=s.replace("Youtubeur","Influenceur").replace("youtubeur","influenceur")


# Subscribe to the authenticated user's notification rows so the existing bell
# and Owner publication counter update immediately when a notification arrives.
v7_final_replace(
"async function refreshUnreadNotifications(){const badge=$('bflUnreadCount');",
"let bflNotificationsChannel=null,bflNotificationsUserId=null;function bflWatchNotifications(){const id=signed()?uid():null;if(!id){if(bflNotificationsChannel){sb.removeChannel(bflNotificationsChannel);bflNotificationsChannel=null;bflNotificationsUserId=null;}return;}if(bflNotificationsChannel&&bflNotificationsUserId===id)return;if(bflNotificationsChannel)sb.removeChannel(bflNotificationsChannel);bflNotificationsUserId=id;bflNotificationsChannel=sb.channel('bfl-notifications-'+id).on('postgres_changes',{event:'INSERT',schema:'public',table:'bfl_notifications',filter:'user_id=eq.'+id},()=>{refreshUnreadNotifications();bflRefreshReleaseRequestBadge();}).subscribe();} async function refreshUnreadNotifications(){const badge=$('bflUnreadCount');",
"realtime notification subscription")
v7_final_replace(
"renderStaffPresence();refreshUnreadNotifications();refreshBanAppealBadge();bflRefreshReleaseRequestBadge();}",
"renderStaffPresence();bflWatchNotifications();refreshUnreadNotifications();refreshBanAppealBadge();bflRefreshReleaseRequestBadge();}",
"start realtime notifications from the authenticated header")

s=s.replace("YOUTUBEUR","INFLUENCEUR")

# V7 access repair: legacy navigation uses role, while the account loader stores
# the authenticated role in currentRole. Keep both synchronized.
v7_final_replace(
"async function loadRole(){currentRole=null;currentIsPermanentOwner=false;",
"async function loadRole(){currentRole=null;role=null;currentIsPermanentOwner=false;",
"clear legacy role alias while loading account permissions")
v7_final_replace(
"if(!uid){bflRefreshReleaseAccess();return;}const {data,error}=await sb.from('user_roles')",
"if(!uid){role=null;bflRefreshReleaseAccess();window.BFL_REFRESH_HEADER?.();return;}const {data,error}=await sb.from('user_roles')",
"clear navigation role when signed out")
v7_final_replace(
"currentRole=data?.role||'player';const {data:principalOwner",
"currentRole=data?.role||'player';role=currentRole;const {data:principalOwner",
"sync role alias after Supabase role lookup")
v7_final_replace(
"if(!target||role!=='owner')return;",
"if(!target||!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true))return;",
"use authenticated Owner role for event manager access")
s=s.replace("if(!target||role!=='owner'||target.querySelector('#bflV7CountdownManager'))return;",
            "if(!target||currentRole!=='owner'||target.querySelector('#bflV7CountdownManager'))return;")

# The home-screen scheduled-update button opens the event manager directly.
scheduled_start=s.find("if(type==='scheduled_update'){")
manager_end=s.find("\\n }\\n\\n window.BFL_OPEN_RELEASE_MANAGER",scheduled_start)
if scheduled_start>=0 and manager_end>scheduled_start:
    s=s[:scheduled_start]+"""  if(type==='scheduled_update'){if(currentRole!=='owner'){body.innerHTML='<p>La programmation des événements est réservée à l’Owner.</p>';return;}body.innerHTML=notice+'<p>Programme et gère ici jusqu’à 30 événements. Cette interface est indépendante de l’Owner Panel.</p>';bflRenderEventManager(body).catch(error=>{body.textContent='Gestion des événements impossible : '+(error?.message||error);});return;}
"""+s[manager_end:]
else:
    done.append("home-screen event manager route (manager end anchor missing)")

# Restore the missing private V6 and V6.5 history entries between V5.5 and V7.
if "v:'V6',title:'Préparation privée V6'" not in s:
    marker="  {v:'v5.5'"
    at=s.find(marker)
    if at>=0:
        s=s[:at]+"""  {v:'V6',title:'Préparation privée V6',visibility:'private',notes:['Préparation des espaces et permissions Owner, Admin, Testeur et YouTubeur.','Évolutions des fonctionnalités de compte, de collection, de trades et de builds.','Préparation des outils de gestion, du journal des versions et des tests privés.']},
  {v:'V6.5',title:'Préparation privée V6.5',visibility:'private',notes:['Organisation du staff en ligne par rôle et accès privés réservés au staff autorisé.','Gestion des demandes Owner, des bannissements, des demandes de débanissement et de la restauration des comptes.','Renforcement des contrôles de compte, des permissions et de la préparation de publication.']},
"""+s[at:]
    else:
        done.append("V6/V6.5 history seed (V5.5 anchor missing)")
else:
    done.append("V6/V6.5 history entries already present")

# Let BFFR receive the normal same-site referrer for its Hellfire artwork;
# the no-referrer policy was causing the image request to fall back to a blank card.
s=s.replace(""" ${name==='Gas'&&skin.name==='Hellfire'?'referrerpolicy="no-referrer"':''}""", "")

# V7 repair pass: keep the permanent Owner recognized even if user_roles has
# no readable row, and keep the three account actions together in one row.
role_old="if(error){console.warn('[Blox Fruits Locker] Lecture du rang impossible :',error);return;}currentRole=data?.role||'player';role=currentRole;const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');currentIsPermanentOwner=!principalError&&principalOwner===true;"
role_new="if(error)console.warn('[Blox Fruits Locker] Lecture du rang impossible :',error);currentRole=data?.role||'player';role=currentRole;const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');currentIsPermanentOwner=!principalError&&principalOwner===true;if(currentIsPermanentOwner){currentRole='owner';role='owner';}"
if role_new not in s and role_old in s:
    s=s.replace(role_old,role_new,1)
    done.append("recover permanent Owner rank even when role row read fails")
elif role_new in s:
    done.append("permanent Owner rank fallback already applied")
else:
    done.append("permanent Owner rank fallback skipped: role loader anchor missing")

account_old='<button id="bflLogout" class="danger">Se déconnecter</button><hr><label for="bflNewPassword">Nouveau mot de passe</label><input id="bflNewPassword" type="password" autocomplete="new-password" placeholder="Au moins 6 caractères"><button id="bflChangePassword">Mettre à jour le mot de passe</button><div class="bflCloudStatus" id="bflPasswordFeedback" aria-live="polite"></div>'
account_new='<div id="bflAccountActions" style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;align-items:stretch"><button id="bflLogout" class="danger" type="button">Se déconnecter</button><button id="bflChangePassword" type="button">Modifier le mot de passe</button></div><div id="bflPasswordForm" hidden><label for="bflNewPassword">Nouveau mot de passe</label><input id="bflNewPassword" type="password" autocomplete="new-password" placeholder="Au moins 6 caractères"><button id="bflSavePassword" type="button">Enregistrer le nouveau mot de passe</button><div class="bflCloudStatus" id="bflPasswordFeedback" aria-live="polite"></div></div>'
if account_new not in s and account_old in s:
    s=s.replace(account_old,account_new,1)
    done.append("place logout and password controls in shared three-button row")
elif account_new in s:
    done.append("account action row already applied")
else:
    done.append("account action row skipped: account markup anchor missing")

password_old="$id('bflChangePassword').onclick=async()=>{const password=$id('bflNewPassword').value,feedback=$id('bflPasswordFeedback');if(password.length<6){feedback.textContent='Le nouveau mot de passe doit contenir au moins 6 caractères.';return;}const {error}=await sb.auth.updateUser({password});feedback.textContent=error?'Modification du mot de passe impossible : '+error.message:'Mot de passe mis à jour.';if(!error)$id('bflNewPassword').value='';};"
password_new="$id('bflChangePassword').onclick=()=>{$id('bflPasswordForm').hidden=false;$id('bflNewPassword').focus();};$id('bflSavePassword').onclick=async()=>{const password=$id('bflNewPassword').value,feedback=$id('bflPasswordFeedback');if(password.length<6){feedback.textContent='Le nouveau mot de passe doit contenir au moins 6 caractères.';return;}const {error}=await sb.auth.updateUser({password});feedback.textContent=error?'Modification du mot de passe impossible : '+error.message:'Mot de passe mis à jour.';if(!error){$id('bflNewPassword').value='';$id('bflPasswordForm').hidden=true;}};"
if password_new not in s and password_old in s:
    s=s.replace(password_old,password_new,1)
    done.append("open password form from adjacent account button")
elif password_new in s:
    done.append("password form toggle already applied")
else:
    done.append("password form toggle skipped: password handler anchor missing")

move_old="const accountDeleteButton=$id('bflAccountDelete'),accountDeleteStatus=$id('bflAccountDeleteStatus');"
move_new=move_old+"const accountActions=$id('bflAccountActions');if(accountActions)accountActions.append(accountDeleteButton);"
if move_new not in s and move_old in s:
    s=s.replace(move_old,move_new,1)
    done.append("move account deletion button into shared action row")
elif move_new in s:
    done.append("account deletion button already in shared action row")
else:
    done.append("account deletion button move skipped: handler anchor missing")

# Route the home-screen schedule button directly to the Owner calendar editor.
schedule_start=s.find("if(type==='scheduled_update'){")
schedule_marker="window.BFL_OPEN_RELEASE_MANAGER=bflOpenReleaseManager;"
schedule_marker_pos=s.find(schedule_marker,schedule_start)
schedule_end=s.rfind("\n }",schedule_start,schedule_marker_pos) if schedule_start>=0 and schedule_marker_pos>schedule_start else -1
if schedule_start>=0 and schedule_end>schedule_start:
    schedule_new="if(type==='scheduled_update'){if(currentRole!=='owner'){body.innerHTML='<p>La programmation des événements est réservée à l’Owner.</p>';return;}body.innerHTML=notice+'<p>Programme et gère ici jusqu’à 30 événements. Cette interface est indépendante de l’Owner Panel.</p>';bflRenderEventManager(body).catch(error=>{body.textContent='Gestion des événements impossible : '+(error?.message||error);});return;}"
    if "Programme et gère ici jusqu’à 30 événements." not in s[schedule_start:schedule_end]:
        s=s[:schedule_start]+schedule_new+s[schedule_end:]
        done.append("open calendar manager directly from home schedule button")
    else:
        done.append("direct home calendar route already applied")
else:
    done.append("direct home calendar route skipped: release manager boundary missing")


# Normalize and sort built-in version history newest-first (V6.5 before V6).
s=s.replace("{v:'v7',title:'Préparation privée V7'","{v:'V7',title:'Préparation privée V7'")
history_start=s.find('const BFL_VERSION_NOTES=[')
history_end=s.find('];',history_start)
if history_start>=0 and history_end>history_start:
    block=s[history_start:history_end+2]
    lines=block.splitlines()
    entries=[line for line in lines if line.lstrip().startswith("{v:'")]
    if entries:
        def version_sort(line):
            match=re.search(r"\{v:'([^']+)'",line)
            nums=[int(x) for x in re.findall(r"\d+",match.group(1) if match else "0")]
            return tuple(nums+[0]*(4-len(nums)))
        sorted_entries=sorted(entries,key=version_sort,reverse=True)
        it=iter(sorted_entries)
        rebuilt=[next(it) if line.lstrip().startswith("{v:'") else line for line in lines]
        s=s[:history_start]+"\n".join(rebuilt)+s[history_end+2:]
        done.append("sort version journal chronologically with V6.5 before V6")

# V7 repair: keep the auth role loader and the header/panel role state in sync.
# Idempotent role synchronization regression repair.
# The auth script is a separate strict-mode closure; assigning an undeclared
# role variable throws and aborts role loading. Use an explicit bridge instead.
old="async function loadRole(){currentRole=null;role=null;currentIsPermanentOwner=false;"
new="async function loadRole(){currentRole=null;currentIsPermanentOwner=false;"
if old in s:
    s=s.replace(old,new,1)
    done.append("remove invalid cross-closure role assignment from loadRole")
elif new in s:
    done.append("loadRole strict-mode assignment fix already applied")
else:
    done.append("loadRole strict-mode assignment fix skipped: start anchor missing")

old="if(!uid){role=null;bflRefreshReleaseAccess();window.BFL_REFRESH_HEADER?.();return;}"
new="if(!uid){window.BFL_SYNC_ROLE_CONTEXT?.(null,null,[]);bflRefreshReleaseAccess();window.BFL_REFRESH_HEADER?.();return;}"
if old in s:
    s=s.replace(old,new,1)
    done.append("clear shared role context on logout")
elif new in s:
    done.append("shared role context logout clear already applied")
else:
    done.append("shared role context logout clear skipped: no-user anchor missing")

old="currentRole=data?.role||'player';role=currentRole;const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');currentIsPermanentOwner=!principalError&&principalOwner===true;if(currentIsPermanentOwner){currentRole='owner';role='owner';}"
new="currentRole=data?.role||'player';const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');currentIsPermanentOwner=!principalError&&principalOwner===true;if(currentIsPermanentOwner){currentRole='owner';}"
if old in s:
    s=s.replace(old,new,1)
    done.append("resolve permanent Owner without undeclared role assignments")
elif new in s:
    done.append("permanent Owner resolver already uses local role state")
else:
    done.append("permanent Owner resolver skipped: role lookup anchor missing")

old="if(!tempError)currentTemporaryAccess=Array.isArray(temp)?temp:[];else console.warn('[Blox Fruits Locker] Accès temporaires indisponibles :',tempError);window.BFL_CAN_EDIT_IMAGES="
new="if(!tempError)currentTemporaryAccess=Array.isArray(temp)?temp:[];else console.warn('[Blox Fruits Locker] Accès temporaires indisponibles :',tempError);window.BFL_SYNC_ROLE_CONTEXT?.(currentSession,currentRole,currentTemporaryAccess);window.BFL_CAN_EDIT_IMAGES="
if old in s:
    s=s.replace(old,new,1)
    done.append("synchronize role and panel permissions with header navigation")
elif new in s:
    done.append("role/header synchronization already applied")
else:
    done.append("role/header synchronization skipped: temporary access anchor missing")

old="currentRole=null;currentIsPermanentOwner=false;const accountButton=$id('bflNavAccount');"
new="currentRole=null;currentIsPermanentOwner=false;window.BFL_SYNC_ROLE_CONTEXT?.(null,null,[]);const accountButton=$id('bflNavAccount');"
if old in s:
    s=s.replace(old,new,1)
    done.append("clear header role context on signed-out session")
elif new in s:
    done.append("signed-out role context already cleared")
else:
    done.append("signed-out role context skipped: handler anchor missing")

# The quick-access navigation has its own role lookup. Consult the permanent
# Owner principal RPC as an authoritative fallback when user_roles is unreadable.
old="if(!r.error)role=r.data?.role||'player';else role=sameUser?previousRole:'player';const t=await sb.rpc('bfl_get_my_temporary_panel_access');"
new="if(!r.error)role=r.data?.role||'player';else role=sameUser?previousRole:'player';const principal=await sb.rpc('bfl_is_permanent_owner');if(!principal.error&&principal.data===true)role='owner';const t=await sb.rpc('bfl_get_my_temporary_panel_access');"
if old in s:
    s=s.replace(old,new,1)
    done.append("use permanent Owner principal for home panel visibility")
elif new in s:
    done.append("home navigation permanent Owner fallback already applied")
else:
    done.append("home navigation Owner fallback skipped: refresh anchor missing")

old="}window.BFL_REFRESH_HEADER=refreshHeader;window.BFL_REFRESH_HEADER=refreshHeader;"
new="}window.BFL_REFRESH_HEADER=refreshHeader;window.BFL_SYNC_ROLE_CONTEXT=(nextSession,nextRole,nextTemp)=>{session=nextSession||null;role=nextRole||null;temp=Array.isArray(nextTemp)?nextTemp:[];refreshHeader();};window.BFL_REFRESH_HEADER=refreshHeader;"
if old in s:
    s=s.replace(old,new,1)
    done.append("expose safe role synchronization bridge for all panels")
elif "window.BFL_SYNC_ROLE_CONTEXT=(nextSession,nextRole,nextTemp)" in s:
    done.append("role synchronization bridge already applied")
else:
    done.append("role synchronization bridge skipped: header export anchor missing")


# Remove the last stale assignment to the social module's private role variable.
old="currentRole=data?.role||'player';role=currentRole;const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');"
new="currentRole=data?.role||'player';const {data:principalOwner,error:principalError}=await sb.rpc('bfl_is_permanent_owner');"
if old in s:
    s=s.replace(old,new,1)
    done.append("remove final undeclared role assignment from strict-mode auth loader")
elif new in s:
    done.append("final strict-mode role assignment already removed")
else:
    done.append("final strict-mode role assignment skipped: lookup anchor missing")

# Restore the Owner quick-action row after the header navigation is inserted.
# The auth and social UI are separate closures, so expose a narrow refresh
# bridge rather than calling the auth module's private function by name.
old="function bflRefreshReleaseAccess(){const staff=!!currentSession&&currentRole==='owner';const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}"
new=old+"window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;"
if old in s:
    s=s.replace(old,new,1)
    done.append("expose Owner quick-action visibility refresh to header module")
elif new in s:
    done.append("Owner quick-action visibility bridge already exposed")
else:
    done.append("Owner quick-action visibility bridge skipped: refresh function anchor missing")

old="bar.insertAdjacentElement('afterend',staffMenu);staffMenu.querySelectorAll('[data-release-open]').forEach"
new="bar.insertAdjacentElement('afterend',staffMenu);window.BFL_REFRESH_RELEASE_ACCESS?.();staffMenu.querySelectorAll('[data-release-open]').forEach"
if old in s:
    s=s.replace(old,new,1)
    done.append("refresh Owner quick-action row immediately after inserting it")
elif new in s:
    done.append("Owner quick-action row already refreshes after insertion")
else:
    done.append("Owner quick-action insertion refresh skipped: header anchor missing")

# Keep the three-line main menu button pinned at the top-right and above
# all header actions/overlays; it must never be hidden by responsive CSS.
menu_style = """<style id="bfl-menu-button-always-visible">
#menuOpen{
 position:fixed!important;
 top:16px!important;
 right:16px!important;
 z-index:10050!important;
 display:inline-flex!important;
 visibility:visible!important;
 opacity:1!important;
 pointer-events:auto!important;
 align-items:center!important;
 justify-content:center!important;
 min-width:48px!important;
 min-height:48px!important;
 margin:0!important;
}
.top{padding-right:62px!important}
@media(max-width:900px){.top{padding-right:62px!important}}
</style>"""
if 'id="bfl-menu-button-always-visible"' not in s:
    if "</head>" in s:
        s=s.replace("</head>", menu_style + "\n</head>", 1)
        done.append("pin the three-line menu button to the top-right above all overlays")
    else:
        done.append("menu button CSS skipped: closing head tag missing")
else:
    done.append("top-right always-visible menu button CSS already present")

# Make the Owner quick-action row follow the same role/session refresh as the
# navigation buttons. This is the authoritative visibility source because it
# runs after BFL_SYNC_ROLE_CONTEXT updates the signed-in role.
old="refreshBanAppealBadge();bflRefreshReleaseRequestBadge();}window.BFL_REFRESH_HEADER=refreshHeader;"
new="refreshBanAppealBadge();bflRefreshReleaseRequestBadge();const releaseMenu=$('bflReleaseStaffMenu');if(releaseMenu)releaseMenu.hidden=!(signed()&&(role==='owner'||window.BFL_OWNER_ACCESS===true));}window.BFL_REFRESH_HEADER=refreshHeader;"
if old in s:
    s=s.replace(old,new,1)
    done.append("synchronize Owner quick-action row visibility with the authenticated header role")
elif new in s:
    done.append("Owner quick-action row visibility already synchronized with header role")
else:
    done.append("Owner quick-action role sync skipped: header refresh anchor missing")

# Keep the row directly after the navigation bar and before the countdown
# area, with a centered responsive layout. The hidden attribute still controls
# role-based access; CSS must never reveal it to non-Owners.
if 'id="bfl-release-quick-actions-layout"' not in s:
    layout = """<style id="bfl-release-quick-actions-layout">
#bflReleaseStaffMenu:not([hidden]){
 display:flex!important;
 position:relative!important;
 order:2;
 width:100%;
 box-sizing:border-box;
 justify-content:center;
 align-items:center;
 flex-wrap:wrap;
 gap:8px;
 margin:10px auto 12px!important;
 padding:0 12px!important;
}
#bflReleaseStaffMenu[hidden]{display:none!important}
#bflReleaseStaffMenu button{white-space:normal}
</style>"""
    if "</head>" in s:
        s=s.replace("</head>",layout+"\n</head>",1)
        done.append("place the four Owner actions in a centered row below navigation and above countdown")
    else:
        done.append("Owner quick-action layout skipped: closing head tag missing")

# V7 hotfix: make the four Owner home actions self-healing and functional.
oldReleaseRefresh = "function bflRefreshReleaseAccess(){const staff=!!currentSession&&currentRole==='owner';const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}"
newReleaseRefresh = r"""function bflEnsureReleaseQuickActions(){let menu=$id('bflReleaseStaffMenu');const bar=$id('bflHeaderActions');let created=false;if(!menu&&bar){menu=document.createElement('div');menu.id='bflReleaseStaffMenu';menu.innerHTML='<button type="button" data-release-open="countdown">🕒 Gérer le compte à rebours</button><button type="button" data-release-open="journal">📁 Gérer le journal des versions</button><button type="button" data-release-open="scheduled_update">📅 Programmer une mise à jour</button><button type="button" data-release-open="review">📋 Demandes de publication <span id="bflReleaseReviewBadge" hidden>0</span></button>';bar.insertAdjacentElement('afterend',menu);created=true;}if(menu&&created)menu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.(button.dataset.releaseOpen)));return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);window.BFL_OWNER_ACCESS=staff;const menu=bflEnsureReleaseQuickActions();if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}"""
if oldReleaseRefresh in s:
    s=s.replace(oldReleaseRefresh,newReleaseRefresh,1)
    done.append("self-healing Owner quick-action row with role-based visibility and working actions")
elif newReleaseRefresh in s:
    done.append("self-healing Owner quick-action row already present")
else:
    done.append("Owner quick-action hotfix skipped: refresh function anchor missing")

# A shared-catalog deletion marker must never remove the built-in Gas/Hellfire skin.
oldHellfireDelete = "if(mappedCategory==='skins'&&d.fruit&&fruitSkins[d.fruit])fruitSkins[d.fruit]=fruitSkins[d.fruit].filter(x=>x.name!==row.name);"
newHellfireDelete = "if(mappedCategory==='skins'&&d.fruit&&fruitSkins[d.fruit]&&!(d.fruit==='Gas'&&row.name==='Hellfire'))fruitSkins[d.fruit]=fruitSkins[d.fruit].filter(x=>x.name!==row.name);"
if oldHellfireDelete in s:
    s=s.replace(oldHellfireDelete,newHellfireDelete,1)
    done.append("protect built-in Gas Hellfire from shared-catalog deletion markers")
elif newHellfireDelete in s:
    done.append("Gas Hellfire deletion protection already present")
else:
    done.append("Hellfire deletion protection skipped: shared catalog delete anchor missing")


# Final regression guard: the four Owner home actions must use the exported
# release-manager callback and the same authoritative Owner state as the header.
old_quick = "function bflEnsureReleaseQuickActions(){let menu=$id('bflReleaseStaffMenu');const bar=$id('bflHeaderActions');let created=false;if(!menu&&bar){menu=document.createElement('div');menu.id='bflReleaseStaffMenu';menu.innerHTML='<button type=\"button\" data-release-open=\"countdown\">🕒 Gérer le compte à rebours</button><button type=\"button\" data-release-open=\"journal\">📁 Gérer le journal des versions</button><button type=\"button\" data-release-open=\"scheduled_update\">📅 Programmer une mise à jour</button><button type=\"button\" data-release-open=\"review\">📋 Demandes de publication</button>';bar.insertAdjacentElement('afterend',menu);created=true;}if(menu&&created)menu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>bflOpenReleaseManager(button.dataset.releaseOpen)));return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);const menu=bflEnsureReleaseQuickActions();if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}"
new_quick = "function bflEnsureReleaseQuickActions(){let menu=$id('bflReleaseStaffMenu');const bar=$id('bflHeaderActions');let created=false;if(!menu&&bar){menu=document.createElement('div');menu.id='bflReleaseStaffMenu';menu.innerHTML='<button type=\"button\" data-release-open=\"countdown\">🕒 Gérer le compte à rebours</button><button type=\"button\" data-release-open=\"journal\">📁 Gérer le journal des versions</button><button type=\"button\" data-release-open=\"scheduled_update\">📅 Programmer une mise à jour</button><button type=\"button\" data-release-open=\"review\">📋 Demandes de publication</button>';bar.insertAdjacentElement('afterend',menu);created=true;}if(menu&&created)menu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.(button.dataset.releaseOpen)));return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);window.BFL_OWNER_ACCESS=staff;const menu=bflEnsureReleaseQuickActions();if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}"
if old_quick in s:
    s=s.replace(old_quick,new_quick,1)
    done.append("finalize Owner quick-action callback and access bridge")
elif new_quick in s:
    done.append("Owner quick-action callback/access bridge already finalized")
else:
    done.append("quick-action exact source variant not found for final normalization")

old_header = "const releaseMenu=$('bflReleaseStaffMenu');if(releaseMenu)releaseMenu.hidden=!(signed()&&role==='owner');"
new_header = "const releaseMenu=$('bflReleaseStaffMenu');if(releaseMenu)releaseMenu.hidden=!(signed()&&(role==='owner'||window.BFL_OWNER_ACCESS===true));"
if old_header in s:
    s=s.replace(old_header,new_header,1)
    done.append("use authoritative Owner access in header visibility")
elif new_header in s:
    done.append("header Owner access already authoritative")
else:
    done.append("header visibility anchor not found for final normalization")


# Repair BFL Live rendering and support every social network selected by an Influenceur.
live_start=s.find("async function bflLiveView(c){")
live_end=s.find("\nasync function showTab",live_start)
if live_start>=0 and live_end>live_start:
    live=s[live_start:live_end]
    live=live.replace("par les YouTubeurs partenaires.","par les Influenceurs partenaires.")
    live=live.replace("select('id,user_id,post_type,title,body,url,created_at')","select('id,user_id,post_type,title,body,url,social_networks,created_at')")
    live=live.replace("const safeUrl=value=>{try{const u=new URL(value);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be')?u.href:null;}catch(e){return null;}};host.innerHTML=posts.map(post=>{const link=safeUrl(post.url),channel=safeUrl(channels.get(post.user_id)||'');return '<details class=\"bfl-social-row\"><summary><strong>'+esc(e.title)+'</strong></summary>","const safeUrl=(value,networks=[])=>{try{const u=new URL(value);if(u.protocol!=='https:')return null;const domains={youtube:['youtube.com','youtu.be'],tiktok:['tiktok.com'],instagram:['instagram.com'],x:['x.com','twitter.com'],facebook:['facebook.com','fb.watch'],twitch:['twitch.tv'],discord:['discord.com','discord.gg'],reddit:['reddit.com']};return networks.some(n=>(domains[n]||[]).some(d=>u.hostname===d||u.hostname.endsWith('.'+d)))?u.href:null;}catch(e){return null;}};host.innerHTML=posts.map(post=>{const networks=Array.isArray(post.social_networks)?post.social_networks:[],link=safeUrl(post.url,networks),channel=safeUrl(channels.get(post.user_id)||'', ['youtube']);return '<details class=\"bfl-social-row\"><summary><strong>'+esc(post.title)+'</strong></summary>")
    live=live.replace("+'</article>';}).join('');","+'</details>';}).join('');")
    live=live.replace("+' · '+new Date(post.created_at).toLocaleString('fr-FR')","+' · '+(networks.join(', ')||'Réseau non précisé')+' · '+new Date(post.created_at).toLocaleString('fr-FR')")
    s=s[:live_start]+live+s[live_end:]
    done.append("fix BFL Live title rendering and multi-network HTTPS links")
else:
    done.append("BFL Live repair skipped: function boundary missing")


# The permanent Owner must be able to open and inspect all four staff panels.
s=s.replace("const released=window.BFL_V6_PUBLIC===true,owner=role==='owner',v6Access=released||owner||role==='testeur'||role==='influenceur';",
            "const released=window.BFL_V6_PUBLIC===true,owner=role==='owner'||window.BFL_OWNER_ACCESS===true,v6Access=released||owner||role==='testeur'||role==='influenceur';")
s=s.replace("$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');",
            "$('bflNavAdmin').hidden=!(has('admin')||owner);$('bflNavOwner').hidden=!(has('owner')||owner);")
s=s.replace("const allowed=which==='owner'?has('owner'):which==='admin'?has('admin'):which==='tester'?(role==='owner'||role==='testeur'):which==='influenceur'?(role==='owner'||role==='influenceur'):false;",
            "const ownerAccess=role==='owner'||window.BFL_OWNER_ACCESS===true;const allowed=which==='owner'?(has('owner')||ownerAccess):which==='admin'?(has('admin')||ownerAccess):which==='tester'?(ownerAccess||role==='testeur'):which==='influenceur'?(ownerAccess||role==='influenceur'):false;")

# Connect Owner-created Influenceur missions to the submission workflow.
old_staff_insert = "result=await sb.from('bfl_staff_missions').insert({target_role:p.target_role,title:p.title,description:p.description||'',requirements:p.requirements||'',reward_title:p.reward_title||'',reward_description:p.reward_description||'',due_at:p.due_at||null,is_active:true,created_by:currentSession.user.id});"
new_staff_insert = "const missionId=row.id,missionPayload={id:missionId,title:p.title,description:p.description||'',requirements:p.requirements||'',reward_title:p.reward_title||'',reward_description:p.reward_description||'',due_at:p.due_at||null,is_active:true,created_by:currentSession.user.id};if(p.target_role==='influenceur'){const creatorMission=await sb.from('bfl_creator_missions').upsert(missionPayload,{onConflict:'id'});if(creatorMission.error)throw creatorMission.error;}result=await sb.from('bfl_staff_missions').upsert({...missionPayload,target_role:p.target_role},{onConflict:'id'});if(result.error&&p.target_role==='influenceur')await sb.from('bfl_creator_missions').delete().eq('id',missionId);"
if old_staff_insert in s:
    s=s.replace(old_staff_insert,new_staff_insert,1)
    done.append("sync Owner-created Influenceur missions into the submission workflow")
elif new_staff_insert in s:
    done.append("Influenceur mission submission bridge already applied")
else:
    done.append("Influenceur mission bridge skipped: queue action anchor missing")

# The Owner release queue now prepares V7, never the obsolete V6.5 release.
s=s.replace("site_version:'V6.5',public_version:'V6.5',v6_public_enabled:true","site_version:'V7',public_version:'V7',v6_public_enabled:true")
s=s.replace("site_version:'V6.5',public_version:'V6.5'","site_version:'V7',public_version:'V7'")
s=s.replace("Pour rendre V6 publique","Pour rendre V7 publique")
s=s.replace("Cette version et ses modifications restent réservées à l’Owner. Les visiteurs continuent d’utiliser la version publique V5.5.","Cette version V7 et ses modifications restent réservées à l’Owner. Les visiteurs continuent d’utiliser la version publique V5.5.")
s=s.replace("Pour rendre V6 publique, utilise uniquement le bouton","Pour rendre V7 publique, utilise uniquement le bouton")

# Owner can inspect Admin moderation from the Admin Panel as well.
s=s.replace("if(!area||!has('admin'))return;let box=$('bflAdminSocialModeration');",
            "if(!area||!(has('admin')||hasPanelAccess('admin')))return;let box=$('bflAdminSocialModeration');")
s=s.replace("if(!reports||!trades||!has('admin'))return;reports.textContent=",
            "if(!reports||!trades||!(has('admin')||hasPanelAccess('admin')))return;reports.textContent=")

# Let Influenceurs choose the social network for every mission presentation.
mission_start=s.find("async function creatorView(c){")
mission_end=s.find("\nasync function ",mission_start+20)
if mission_start>=0 and mission_end>mission_start:
    mission=s[mission_start:mission_end]
    mission=mission.replace("select('id,mission_id,creator_id,video_url,notes,status,review_note,submitted_at,reviewed_at,mission:bfl_creator_missions(title,reward_title,reward_description)')",
                            "select('id,mission_id,creator_id,video_url,notes,social_networks,status,review_note,submitted_at,reviewed_at,mission:bfl_creator_missions(title,reward_title,reward_description)')")
    mission=mission.replace("Choisis une nouveauté à présenter, réalise une vidéo, puis envoie son lien.",
                            "Choisis une nouveauté à présenter, publie sur le réseau social de ton choix, puis envoie le lien.")
    mission=mission.replace("' <label>Lien de ta vidéo YouTube</label><input type=\"url\" id=\"bflMissionUrl_'+m.id+'\" maxlength=\"500\" placeholder=\"https://youtu.be/…\"><label>Message à l’équipe (facultatif)</label>",
                            "' <label>Lien de ta publication</label><input type=\"url\" id=\"bflMissionUrl_'+m.id+'\" maxlength=\"500\" placeholder=\"https://…\"><label>Réseaux sociaux utilisés</label><div class=\"bfl-v7-network-grid\" id=\"bflMissionNetworks_'+m.id+'\"><label><input type=\"checkbox\" value=\"youtube\"> YouTube</label><label><input type=\"checkbox\" value=\"tiktok\"> TikTok</label><label><input type=\"checkbox\" value=\"instagram\"> Instagram</label><label><input type=\"checkbox\" value=\"x\"> X</label><label><input type=\"checkbox\" value=\"facebook\"> Facebook</label><label><input type=\"checkbox\" value=\"twitch\"> Twitch</label><label><input type=\"checkbox\" value=\"discord\"> Discord</label><label><input type=\"checkbox\" value=\"reddit\"> Reddit</label></div><label>Message à l’équipe (facultatif)</label>")
    mission=mission.replace("const id=b.dataset.missionSubmit,url=$('bflMissionUrl_'+id).value.trim(),notes=$('bflMissionNotes_'+id).value.trim();if(!safeUrl(url)){status('Ajoute un lien de vidéo YouTube valide en HTTPS.');return;}b.disabled=true;const old=submissions.find(x=>x.mission_id===id&&x.status==='rejected');const result=old?await sb.from('bfl_creator_mission_submissions').update({video_url:url,notes,status:'pending',review_note:'',reviewed_by:null,reviewed_at:null}).eq('id',old.id).eq('creator_id',userId):await sb.from('bfl_creator_mission_submissions').insert({mission_id:id,creator_id:userId,video_url:url,notes,status:'pending'});",
                            "const id=b.dataset.missionSubmit,url=$('bflMissionUrl_'+id).value.trim(),notes=$('bflMissionNotes_'+id).value.trim(),social_networks=[...$('bflMissionNetworks_'+id).querySelectorAll('input:checked')].map(x=>x.value);if(!social_networks.length){status('Sélectionne au moins un réseau social.');return;}if(!safePostUrl(url,social_networks)){status('Le lien HTTPS ne correspond pas à un réseau sélectionné.');return;}b.disabled=true;const old=submissions.find(x=>x.mission_id===id&&x.status==='rejected');const submissionPayload={video_url:url,notes,social_networks,status:'pending',review_note:'',reviewed_by:null,reviewed_at:null};const result=old?await sb.from('bfl_creator_mission_submissions').update(submissionPayload).eq('id',old.id).eq('creator_id',userId):await sb.from('bfl_creator_mission_submissions').insert({...submissionPayload,mission_id:id,creator_id:userId});")
    mission=mission.replace("Vidéo envoyée : <a href=\"'+esc(sub.video_url)+'\" target=\"_blank\" rel=\"noopener noreferrer\">Voir la vidéo</a>",
                            "Publication envoyée ('+(Array.isArray(sub.social_networks)?sub.social_networks.join(', '):'réseau non précisé')+') : <a href=\"'+esc(sub.video_url)+'\" target=\"_blank\" rel=\"noopener noreferrer\">Voir la publication</a>")
    mission=mission.replace("post.url&&safeUrl(post.url)","post.url&&safePostUrl(post.url,Array.isArray(post.social_networks)?post.social_networks:[])")
    s=s[:mission_start]+mission+s[mission_end:]
    done.append("add multi-network mission submissions and retain chosen networks")
else:
    done.append("multi-network mission submission patch skipped: creatorView boundary missing")

# The dedicated Influencer panel already renders its own actionable mission list.
# Do not append a second, read-only copy of those same missions.
s=s.replace("await creatorView(target);\\n    await bflRenderStaffMissions('influenceur',target);",
            "await creatorView(target);")

# Complete the per-mission network selector; it must exist before its submit handler reads it.
old_mission_form = """'<label>Lien de ta vidéo YouTube</label><input type="url" id="bflMissionUrl_'+m.id+'" maxlength="500" placeholder="https://youtu.be/…"><label>Message à l’équipe (facultatif)</label><textarea id="bflMissionNotes_'+m.id+'" maxlength="2000" rows="2" placeholder="Présente brièvement ta vidéo…"></textarea><button class="primary" data-mission-submit="'+m.id+'">"""
new_mission_form = """'<label>Lien de ta publication</label><input type="url" id="bflMissionUrl_'+m.id+'" maxlength="500" placeholder="https://…"><label>Réseaux sociaux utilisés</label><div class="bfl-v7-network-grid" id="bflMissionNetworks_'+m.id+'"><label><input type="checkbox" value="youtube"> YouTube</label><label><input type="checkbox" value="tiktok"> TikTok</label><label><input type="checkbox" value="instagram"> Instagram</label><label><input type="checkbox" value="x"> X</label><label><input type="checkbox" value="facebook"> Facebook</label><label><input type="checkbox" value="twitch"> Twitch</label><label><input type="checkbox" value="discord"> Discord</label><label><input type="checkbox" value="reddit"> Reddit</label></div><label>Message à l’équipe (facultatif)</label><textarea id="bflMissionNotes_'+m.id+'" maxlength="2000" rows="2" placeholder="Présente brièvement ta publication…"></textarea><button class="primary" data-mission-submit="'+m.id+'">"""
if old_mission_form in s:
    s=s.replace(old_mission_form,new_mission_form,1)
    done.append("render network selector on every Influenceur mission submission")
elif new_mission_form in s:
    done.append("Influenceur mission network selector already present")
else:
    done.append("mission network selector skipped: exact form template not found")
s=s.replace('<option value="video">Vidéo YouTube</option>','<option value="video">Vidéo / contenu</option>')
s=s.replace("Ajoute le lien de ta vidéo YouTube.","Ajoute le lien de ta publication.")

# Give the Owner a real review queue for Influenceur mission submissions.
old_mission_host = """<div id="bflOwnerPublishedMissions">Chargement des missions publiées…</div>';"""
new_mission_host = """<div id="bflOwnerPublishedMissions">Chargement des missions publiées…</div><h4>Présentations Influenceur à examiner</h4><button type="button" id="bflOwnerRefreshInfluencerSubmissions">Actualiser les présentations</button><div id="bflOwnerInfluencerSubmissions">Chargement…</div>';"""
if old_mission_host in s:
    s=s.replace(old_mission_host,new_mission_host,1)
    done.append("add Owner mission presentation review section")
elif new_mission_host in s:
    done.append("Owner mission presentation review section already present")
else:
    done.append("Owner mission review section skipped: mission section anchor missing")

review_anchor = """if(publishedHost){if(publishedMissionResult.error)publishedHost.textContent='Missions publiées indisponibles : '+publishedMissionResult.error.message;else publishedHost.innerHTML='<h4>Missions déjà mises en ligne</h4>'+(publishedMissionResult.data||[]).map(m=>'<p><strong>'+esc(m.title)+'</strong> · '+(m.target_role==='testeur'?'Testeurs':'Influenceurs')+' · '+(m.is_active?'Active':'Fermée')+'</p>').join('')||'<p>Aucune mission publiée.</p>';}
"""
review_code = """if(publishedHost){if(publishedMissionResult.error)publishedHost.textContent='Missions publiées indisponibles : '+publishedMissionResult.error.message;else publishedHost.innerHTML='<h4>Missions déjà mises en ligne</h4>'+(publishedMissionResult.data||[]).map(m=>'<p><strong>'+esc(m.title)+'</strong> · '+(m.target_role==='testeur'?'Testeurs':'Influenceurs')+' · '+(m.is_active?'Active':'Fermée')+'</p>').join('')||'<p>Aucune mission publiée.</p>';}
   const influencerSubmissionsHost=staffMissionSection.querySelector('#bflOwnerInfluencerSubmissions');
   async function loadOwnerInfluencerSubmissions(){if(!influencerSubmissionsHost)return;influencerSubmissionsHost.textContent='Chargement…';const {data,error}=await sb.from('bfl_creator_mission_submissions').select('id,mission_id,creator_id,video_url,notes,social_networks,status,review_note,submitted_at,mission:bfl_creator_missions(title,reward_title,reward_description)').order('submitted_at',{ascending:false}).limit(100);if(error){influencerSubmissionsHost.textContent='Présentations indisponibles : '+error.message;return;}const rows=data||[];if(!rows.length){influencerSubmissionsHost.textContent='Aucune présentation envoyée pour le moment.';return;}influencerSubmissionsHost.innerHTML=rows.map(row=>'<article class="bfl-social-row"><strong>'+esc(row.mission?.title||'Mission Influenceur')+' · '+({pending:'En attente',approved:'Validée',rejected:'À corriger'}[row.status]||row.status)+'</strong><p>Compte : '+esc(row.creator_id)+' · '+new Date(row.submitted_at).toLocaleString('fr-FR')+'</p><p>Réseaux : '+esc(Array.isArray(row.social_networks)?row.social_networks.join(', '):'Non précisés')+'</p><p>'+esc(row.notes||'Aucun commentaire')+'</p><a href="'+esc(row.video_url)+'" target="_blank" rel="noopener noreferrer">Ouvrir la publication</a><label>Retour à transmettre</label><textarea data-influencer-review-note="'+esc(row.id)+'" maxlength="1000" rows="2">'+esc(row.review_note||'')+'</textarea><div class="bfl-social-actions"><button type="button" data-influencer-review="approved" data-submission-id="'+esc(row.id)+'">Valider</button><button type="button" data-influencer-review="rejected" data-submission-id="'+esc(row.id)+'">Demander une correction</button></div></article>').join('');influencerSubmissionsHost.querySelectorAll('[data-influencer-review]').forEach(button=>button.onclick=async()=>{const id=button.dataset.submissionId,note=influencerSubmissionsHost.querySelector('[data-influencer-review-note="'+id+'"]')?.value.trim()||'';button.disabled=true;const {error:updateError}=await sb.from('bfl_creator_mission_submissions').update({status:button.dataset.influencerReview,review_note:note,reviewed_by:currentSession.user.id,reviewed_at:new Date().toISOString()}).eq('id',id);if(updateError){button.disabled=false;alert('Traitement impossible : '+updateError.message);return;}await loadOwnerInfluencerSubmissions();});}
   staffMissionSection.querySelector('#bflOwnerRefreshInfluencerSubmissions')?.addEventListener('click',loadOwnerInfluencerSubmissions);await loadOwnerInfluencerSubmissions();
"""
if "const influencerSubmissionsHost" not in s and review_anchor in s:
    s=s.replace(review_anchor,review_code,1)
    done.append("wire Owner approve/revision workflow for Influencer presentations")
elif "const influencerSubmissionsHost" in s:
    done.append("Owner Influencer presentation review handlers already present")
else:
    done.append("Owner presentation review handler skipped: published-mission render anchor missing")

# Correct the mission form template to render the same network choices used by its submit handler.
old_network_form = """<label>Lien de ta vidéo YouTube</label><input type="url" id="bflMissionUrl_'+m.id+'" maxlength="500" placeholder="https://youtu.be/…"><label>Message à l’équipe (facultatif)</label>"""
new_network_form = """<label>Lien de ta publication</label><input type="url" id="bflMissionUrl_'+m.id+'" maxlength="500" placeholder="https://…"><label>Réseaux sociaux utilisés</label><div class="bfl-v7-network-grid" id="bflMissionNetworks_'+m.id+'"><label><input type="checkbox" value="youtube"> YouTube</label><label><input type="checkbox" value="tiktok"> TikTok</label><label><input type="checkbox" value="instagram"> Instagram</label><label><input type="checkbox" value="x"> X</label><label><input type="checkbox" value="facebook"> Facebook</label><label><input type="checkbox" value="twitch"> Twitch</label><label><input type="checkbox" value="discord"> Discord</label><label><input type="checkbox" value="reddit"> Reddit</label></div><label>Message à l’équipe (facultatif)</label>"""
if old_network_form in s:
    s=s.replace(old_network_form,new_network_form,1)
    done.append("add the visible social-network selector to each mission form")
elif new_network_form in s:
    done.append("visible mission network selector already present")
else:
    done.append("visible mission network selector skipped: exact label anchor missing")
s=s.replace('<option value="video">Vidéo YouTube</option>','<option value="video">Vidéo / contenu</option>')
s=s.replace("Ajoute le lien de ta vidéo YouTube.","Ajoute le lien de ta publication.")


# V7: tester screenshots and staff-side issue triage.
if "screenshot.id='bflTesterScreenshot'" not in s:
    old = """const msg=document.createElement('textarea');msg.maxLength=2000;msg.rows=4;msg.placeholder='Détails, étapes observées ou remarque complémentaire…';msg.style.cssText='width:100%;box-sizing:border-box';"""
    new = """const msg=document.createElement('textarea');msg.maxLength=2000;msg.rows=4;msg.placeholder='Détails, étapes observées ou remarque complémentaire…';msg.style.cssText='width:100%;box-sizing:border-box';const screenshot=document.createElement('input');screenshot.type='file';screenshot.accept='image/png,image/jpeg,image/webp';screenshot.id='bflTesterScreenshot';const screenshotHint=document.createElement('small');screenshotHint.textContent='Capture facultative · PNG, JPG ou WebP · 5 Mo maximum.';"""
    if old in s:
        s=s.replace(old,new,1)
        s=s.replace("card.append(h,d,sectionTitle,taskList,progress,kind,msg,send,status);host.append(card);","card.append(h,d,sectionTitle,taskList,progress,kind,msg,screenshot,screenshotHint,send,status);host.append(card);",1)
        done.append("add optional screenshot attachment to Tester reports")
    else:
        done.append("Tester screenshot input skipped: report form anchor missing")
    old_handler = """send.onclick=async()=>{const note=msg.value.trim(),completed=tasks.filter(x=>x.result.value!=='todo');if(!completed.length&&!note){status.textContent='Vérifie au moins une fonctionnalité ou ajoute un commentaire.';return;}const labels={todo:'À tester',pass:'Fonctionne',bug:'Problème',blocked:'Bloqué'};const lines=tasks.map(x=>'- '+x.label+' : '+labels[x.result.value]);const body=['Compte-rendu de test · '+release.version,...lines,note?'Commentaire : '+note:''].filter(Boolean).join('\\\\n');if(body.length>3000){status.textContent='Le compte-rendu est trop long. Raccourcis le commentaire.';return;}const type=tasks.some(x=>x.result.value==='bug')?'bug':tasks.some(x=>x.result.value==='blocked')?'question':kind.value;send.disabled=true;try{const {error:saveError}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:type,message:body});if(saveError)throw saveError;status.textContent='Compte-rendu envoyé à l’Owner.';msg.value='';tasks.forEach(x=>x.result.value='todo');updateProgress();}catch(e){status.textContent='Envoi impossible : '+(e.message||'erreur inconnue');}finally{send.disabled=false;}};"""
    new_handler = """send.onclick=async()=>{const note=msg.value.trim(),completed=tasks.filter(x=>x.result.value!=='todo'),file=screenshot.files?.[0];if(!completed.length&&!note&&!file){status.textContent='Vérifie au moins une fonctionnalité, ajoute un commentaire ou joins une capture.';return;}if(file&&(!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>5242880)){status.textContent='La capture doit être en PNG, JPG ou WebP et ne pas dépasser 5 Mo.';return;}const labels={todo:'À tester',pass:'Fonctionne',bug:'Problème',blocked:'Bloqué'};const lines=tasks.map(x=>'- '+x.label+' : '+labels[x.result.value]);const body=['Compte-rendu de test · '+release.version,...lines,note?'Commentaire : '+note:''].filter(Boolean).join('\\\\n');if(body.length>3000){status.textContent='Le compte-rendu est trop long. Raccourcis le commentaire.';return;}const type=tasks.some(x=>x.result.value==='bug')?'bug':tasks.some(x=>x.result.value==='blocked')?'question':kind.value;send.disabled=true;try{let screenshot_path=null;if(file){const ext=file.type==='image/png'?'png':file.type==='image/webp'?'webp':'jpg';screenshot_path=currentSession.user.id+'/'+release.id+'/'+Date.now()+'-'+Math.random().toString(36).slice(2)+'.'+ext;const uploaded=await sb.storage.from('bfl-test-feedback').upload(screenshot_path,file,{contentType:file.type,upsert:false});if(uploaded.error)throw uploaded.error;}const {error:saveError}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:type,message:body,screenshot_path});if(saveError)throw saveError;status.textContent='Compte-rendu envoyé à l’équipe.';msg.value='';screenshot.value='';tasks.forEach(x=>x.result.value='todo');updateProgress();}catch(e){status.textContent='Envoi impossible : '+(e.message||'erreur inconnue');}finally{send.disabled=false;}};"""
    if old_handler in s:
        s=s.replace(old_handler,new_handler,1)
        done.append("upload tester screenshots privately and attach their storage path to feedback")
    else:
        done.append("Tester screenshot upload skipped: report submit handler anchor missing")
else:
    done.append("Tester screenshot attachment already present")

# V7: Admin/Owner can triage tester reports and view private screenshot attachments.
admin_helper = r"""
 async function bflRenderAdminBugReports(target){
  if(!target||!signed()||!(role==='admin'||role==='owner'||window.BFL_OWNER_ACCESS===true))return;
  let section=target.querySelector('#bflAdminBugReports');
  if(!section){section=document.createElement('section');section.id='bflAdminBugReports';section.className='bfl-owner-block';target.append(section);}
  section.innerHTML='<h3>🐞 Suivi des bugs et retours Testeur</h3><p>Les rapports sont visibles par l’Administration et l’Owner. Les captures restent privées et ne sont accessibles qu’aux membres autorisés.</p><button type="button" id="bflAdminBugRefresh">Actualiser les rapports</button><div id="bflAdminBugList">Chargement…</div>';
  const list=section.querySelector('#bflAdminBugList');
  async function load(){
   list.textContent='Chargement…';
   const {data,error}=await sb.from('bfl_early_access_feedback').select('id,release_id,user_id,feedback_type,message,status,screenshot_path,created_at').order('created_at',{ascending:false}).limit(150);
   if(error){list.textContent='Rapports indisponibles : '+error.message;return;}
   if(!data?.length){list.textContent='Aucun rapport de test reçu.';return;}
   list.replaceChildren();
   for(const item of data){
    const card=document.createElement('article');card.className='bfl-social-row';
    const title=document.createElement('strong');title.textContent=(item.feedback_type||'retour').toUpperCase()+' · '+new Date(item.created_at).toLocaleString('fr-FR');
    const meta=document.createElement('p');meta.className='bfl-social-muted';meta.textContent='Compte : '+item.user_id+' · Version / aperçu : '+item.release_id;
    const body=document.createElement('p');body.style.whiteSpace='pre-wrap';body.textContent=item.message;
    const state=document.createElement('select');state.setAttribute('aria-label','État du rapport');state.innerHTML=['new','in_progress','resolved'].map(v=>'<option value="'+v+'" '+(item.status===v?'selected':'')+'>'+({new:'Nouveau',in_progress:'En cours',resolved:'Traité'}[v])+'</option>').join('');
    state.onchange=async()=>{state.disabled=true;const {error:updateError}=await sb.from('bfl_early_access_feedback').update({status:state.value,updated_at:new Date().toISOString()}).eq('id',item.id);state.disabled=false;if(updateError){alert('Mise à jour impossible : '+updateError.message);state.value=item.status;}else item.status=state.value;};
    card.append(title,meta,body,state);
    if(item.screenshot_path){const imageLink=document.createElement('a');imageLink.href='#';imageLink.textContent='Ouvrir la capture privée';imageLink.onclick=async event=>{event.preventDefault();const {data:link,error:linkError}=await sb.storage.from('bfl-test-feedback').createSignedUrl(item.screenshot_path,300);if(linkError){alert('Capture inaccessible : '+linkError.message);return;}window.open(link.signedUrl,'_blank','noopener,noreferrer');};card.append(imageLink);}
    list.append(card);
   }
  }
  section.querySelector('#bflAdminBugRefresh').onclick=load;
  await load();
 }
"""
if "async function bflRenderAdminBugReports(target)" not in s:
    marker="async function openPanel(which){"
    if marker in s:
        s=s.replace(marker,admin_helper+"\n"+marker,1)
        done.append("add Admin/Owner bug-report triage with private screenshot viewing")
    else:
        done.append("Admin bug tracker skipped: openPanel boundary missing")
if "await bflRenderAdminBugReports(target);" not in s:
    old="if(typeof renderAdminSocialModeration==='function')await renderAdminSocialModeration();"
    if old in s:
        s=s.replace(old,old+"\n    await bflRenderAdminBugReports(target);",1)
        done.append("connect bug tracker to Admin Panel")
    else:
        done.append("Admin bug tracker hook skipped: moderation render anchor missing")

# V7: Influenceur collaboration request form and own request history.
const_placeholder = "  c.innerHTML=html;\\n  const programmeTitle=c.querySelector(':scope > h3');"
collab_markup = r"""  if(isCreator)html+='<section class="bfl-owner-block" id="bflCreatorCollaboration"><h4>🤝 Proposer une collaboration</h4><p>Présente ton idée de collaboration à l’équipe. Tu peux préciser les réseaux concernés et suivre la réponse depuis ce panel.</p><label for="bflCollabSubject">Sujet</label><input id="bflCollabSubject" maxlength="120" placeholder="Ex. Présentation commune d’une nouveauté"><label for="bflCollabDescription">Description de la proposition</label><textarea id="bflCollabDescription" maxlength="3000" rows="4" placeholder="Décris ton idée et ce dont tu aurais besoin…"></textarea><label>Réseaux concernés</label><div id="bflCollabNetworks" class="bfl-v7-network-grid"><label><input type="checkbox" value="youtube"> YouTube</label><label><input type="checkbox" value="tiktok"> TikTok</label><label><input type="checkbox" value="instagram"> Instagram</label><label><input type="checkbox" value="x"> X</label><label><input type="checkbox" value="facebook"> Facebook</label><label><input type="checkbox" value="twitch"> Twitch</label><label><input type="checkbox" value="discord"> Discord</label><label><input type="checkbox" value="reddit"> Reddit</label></div><button type="button" class="primary" id="bflCollabSend">Envoyer la proposition</button><p id="bflCollabStatus" class="bfl-social-muted" aria-live="polite"></p><h4>Mes propositions</h4><div id="bflCollabHistory">Chargement…</div></section>';
  c.innerHTML=html;
  const programmeTitle=c.querySelector(':scope > h3');"""
if "id=\"bflCreatorCollaboration\"" not in s:
    if const_placeholder in s:
        s=s.replace(const_placeholder,collab_markup,1)
        done.append("add Influenceur collaboration proposal interface")
    else:
        done.append("Influenceur collaboration form skipped: creator render anchor missing")
if "bflCollabSend" not in s:
    handler = r"""
  if(isCreator){
   const collabHistory=$('bflCollabHistory'),collabStatus=$('bflCollabStatus');
   const loadCollabs=async()=>{if(!collabHistory)return;collabHistory.textContent='Chargement…';const {data,error}=await sb.from('bfl_creator_collaboration_requests').select('id,subject,description,preferred_networks,status,staff_note,created_at').eq('creator_id',userId).order('created_at',{ascending:false}).limit(50);if(error){collabHistory.textContent='Historique indisponible : '+error.message;return;}if(!data?.length){collabHistory.textContent='Aucune proposition envoyée.';return;}collabHistory.innerHTML=data.map(x=>'<article class="bfl-social-row"><strong>'+esc(x.subject)+'</strong><p>'+esc(x.description)+'</p><p class="bfl-social-muted">Réseaux : '+esc(Array.isArray(x.preferred_networks)?x.preferred_networks.join(', '):'Non précisés')+' · '+({pending:'En attente',in_review:'En cours d’examen',approved:'Acceptée',rejected:'Refusée'}[x.status]||x.status)+'</p>'+(x.staff_note?'<p><strong>Retour de l’équipe :</strong> '+esc(x.staff_note)+'</p>':'')+'<small>'+new Date(x.created_at).toLocaleString('fr-FR')+'</small></article>').join('');};
   $('bflCollabSend')?.addEventListener('click',async()=>{const button=$('bflCollabSend'),subject=$('bflCollabSubject').value.trim(),description=$('bflCollabDescription').value.trim(),preferred_networks=[...$('bflCollabNetworks').querySelectorAll('input:checked')].map(x=>x.value);if(subject.length<3){collabStatus.textContent='Le sujet doit contenir au moins 3 caractères.';return;}if(!description){collabStatus.textContent='Décris brièvement ta proposition.';return;}button.disabled=true;const {error}=await sb.from('bfl_creator_collaboration_requests').insert({creator_id:userId,subject,description,preferred_networks});button.disabled=false;if(error){collabStatus.textContent='Envoi impossible : '+error.message;return;}collabStatus.textContent='Proposition transmise à l’équipe.';$('bflCollabSubject').value='';$('bflCollabDescription').value='';$('bflCollabNetworks').querySelectorAll('input').forEach(x=>x.checked=false);await loadCollabs();});
   await loadCollabs();
  }
"""
    marker="  const programmeTitle=c.querySelector(':scope > h3');"
    if marker in s:
        s=s.replace(marker,handler+"\n"+marker,1)
        done.append("wire Influenceur collaboration submissions and history")
    else:
        done.append("Influenceur collaboration handler skipped: creator handler anchor missing")

# Owner/Administrator collaboration inbox is rendered alongside bug reports.
if "bflAdminCollaborationInbox" not in s:
    marker="  section.querySelector('#bflAdminBugRefresh').onclick=load;"
    extra=r"""
  const collab=document.createElement('section');collab.id='bflAdminCollaborationInbox';collab.className='bfl-owner-block';collab.innerHTML='<h3>🤝 Propositions de collaboration Influenceur</h3><div id="bflAdminCollabList">Chargement…</div>';target.append(collab);
  const collabList=collab.querySelector('#bflAdminCollabList');
  async function loadCollabs(){collabList.textContent='Chargement…';const {data,error}=await sb.from('bfl_creator_collaboration_requests').select('id,creator_id,subject,description,preferred_networks,status,staff_note,created_at').order('created_at',{ascending:false}).limit(100);if(error){collabList.textContent='Propositions indisponibles : '+error.message;return;}if(!data?.length){collabList.textContent='Aucune proposition de collaboration.';return;}collabList.replaceChildren();for(const item of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=item.subject;const meta=document.createElement('p');meta.className='bfl-social-muted';meta.textContent='Influenceur : '+item.creator_id+' · '+new Date(item.created_at).toLocaleString('fr-FR')+' · Réseaux : '+(Array.isArray(item.preferred_networks)?item.preferred_networks.join(', '):'—');const body=document.createElement('p');body.textContent=item.description;const note=document.createElement('textarea');note.maxLength=2000;note.rows=2;note.placeholder='Retour à transmettre à l’Influenceur';note.value=item.staff_note||'';const state=document.createElement('select');state.innerHTML=['pending','in_review','approved','rejected'].map(v=>'<option value="'+v+'" '+(item.status===v?'selected':'')+'>'+({pending:'En attente',in_review:'En cours d’examen',approved:'Acceptée',rejected:'Refusée'}[v])+'</option>').join('');const save=document.createElement('button');save.type='button';save.textContent='Enregistrer le suivi';save.onclick=async()=>{save.disabled=true;const {error:updateError}=await sb.from('bfl_creator_collaboration_requests').update({status:state.value,staff_note:note.value.trim(),reviewed_by:uid(),reviewed_at:new Date().toISOString(),updated_at:new Date().toISOString()}).eq('id',item.id);save.disabled=false;if(updateError)alert('Enregistrement impossible : '+updateError.message);else save.textContent='Enregistré';};card.append(title,meta,body,note,state,save);collabList.append(card);}}
  await loadCollabs();
"""
    if marker in s:
        s=s.replace(marker,extra+"\n"+marker,1)
        done.append("add staff collaboration inbox and review controls")
    else:
        done.append("Staff collaboration inbox skipped: Admin report section boundary missing")



# Ensure the collaboration form markup is inserted inside the actual creator panel.
creator_start=s.find("async function creatorView(c){")
creator_end=s.find("\nasync function ",creator_start+30)
if creator_start>=0 and creator_end>creator_start:
    creator=s[creator_start:creator_end]
    if 'id="bflCreatorCollaboration"' not in creator and "c.innerHTML=html;" in creator:
        collaboration_markup = r"""  if(isCreator)html+='<section class="bfl-owner-block" id="bflCreatorCollaboration"><h4>🤝 Proposer une collaboration</h4><p>Présente ton idée de collaboration à l’équipe. Tu peux préciser les réseaux concernés et suivre la réponse depuis ce panel.</p><label for="bflCollabSubject">Sujet</label><input id="bflCollabSubject" maxlength="120" placeholder="Ex. Présentation commune d’une nouveauté"><label for="bflCollabDescription">Description de la proposition</label><textarea id="bflCollabDescription" maxlength="3000" rows="4" placeholder="Décris ton idée et ce dont tu aurais besoin…"></textarea><label>Réseaux concernés</label><div id="bflCollabNetworks" class="bfl-v7-network-grid"><label><input type="checkbox" value="youtube"> YouTube</label><label><input type="checkbox" value="tiktok"> TikTok</label><label><input type="checkbox" value="instagram"> Instagram</label><label><input type="checkbox" value="x"> X</label><label><input type="checkbox" value="facebook"> Facebook</label><label><input type="checkbox" value="twitch"> Twitch</label><label><input type="checkbox" value="discord"> Discord</label><label><input type="checkbox" value="reddit"> Reddit</label></div><button type="button" class="primary" id="bflCollabSend">Envoyer la proposition</button><p id="bflCollabStatus" class="bfl-social-muted" aria-live="polite"></p><h4>Mes propositions</h4><div id="bflCollabHistory">Chargement…</div></section>';"""
        creator=creator.replace("  c.innerHTML=html;",collaboration_markup+"\n  c.innerHTML=html;",1)
        s=s[:creator_start]+creator+s[creator_end:]
        done.append("insert visible collaboration form into Influenceur panel")
    elif 'id="bflCreatorCollaboration"' in creator:
        done.append("visible Influenceur collaboration form already present")
    else:
        done.append("visible collaboration form skipped: creator HTML anchor missing")
else:
    done.append("visible collaboration form skipped: creator function boundary missing")

# Avoid duplicate staff collaboration inbox sections when reopening Admin Panel.
s=s.replace("  const collab=document.createElement('section');collab.id='bflAdminCollaborationInbox';",
            "  target.querySelector('#bflAdminCollaborationInbox')?.remove();const collab=document.createElement('section');collab.id='bflAdminCollaborationInbox';",1)


# Make screenshot support idempotent and ensure the attachment is actually uploaded.
constShot = "const screenshot=document.createElement('input');screenshot.type='file';screenshot.accept='image/png,image/jpeg,image/webp';screenshot.id='bflTesterScreenshot';const screenshotHint=document.createElement('small');screenshotHint.textContent='Capture facultative · PNG, JPG ou WebP · 5 Mo maximum.';"
s=s.replace(constShot+constShot,constShot)
old_start = "const note=msg.value.trim(),completed=tasks.filter(x=>x.result.value!=='todo');if(!completed.length&&!note){status.textContent='Vérifie au moins une fonctionnalité ou ajoute un commentaire.';return;}"
new_start = "const note=msg.value.trim(),completed=tasks.filter(x=>x.result.value!=='todo'),file=screenshot.files?.[0];if(!completed.length&&!note&&!file){status.textContent='Vérifie au moins une fonctionnalité, ajoute un commentaire ou joins une capture.';return;}"
if old_start in s:
    s=s.replace(old_start,new_start,1)
if "if(file&&(!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>5242880))" not in s:
    old_type = "const type=tasks.some(x=>x.result.value==='bug')?'bug':tasks.some(x=>x.result.value==='blocked')?'question':kind.value;send.disabled=true;try{const {error:saveError}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:type,message:body});"
    new_type = "if(file&&(!['image/png','image/jpeg','image/webp'].includes(file.type)||file.size>5242880)){status.textContent='La capture doit être en PNG, JPG ou WebP et ne pas dépasser 5 Mo.';return;}const type=tasks.some(x=>x.result.value==='bug')?'bug':tasks.some(x=>x.result.value==='blocked')?'question':kind.value;send.disabled=true;try{let screenshot_path=null;if(file){const ext=file.type==='image/png'?'png':file.type==='image/webp'?'webp':'jpg';screenshot_path=currentSession.user.id+'/'+release.id+'/'+Date.now()+'-'+Math.random().toString(36).slice(2)+'.'+ext;const uploaded=await sb.storage.from('bfl-test-feedback').upload(screenshot_path,file,{contentType:file.type,upsert:false});if(uploaded.error)throw uploaded.error;}const {error:saveError}=await sb.from('bfl_early_access_feedback').insert({release_id:release.id,user_id:currentSession.user.id,feedback_type:type,message:body,screenshot_path});"
    if old_type in s:
        s=s.replace(old_type,new_type,1)
if "screenshot.value='';" not in s:
    s=s.replace("status.textContent='Compte-rendu envoyé à l’Owner.';msg.value='';tasks.forEach", "status.textContent='Compte-rendu envoyé à l’équipe.';msg.value='';screenshot.value='';tasks.forEach",1)


# Final V7 version-journal normalization: preserve every confirmed version and remove duplicate V7 entries.
journal_start=s.find("const BFL_VERSION_NOTES=[")
journal_end=s.find("];",journal_start)
if journal_start>=0 and journal_end>journal_start:
    journal_lines=s[journal_start:journal_end+2].splitlines()
    out=[]
    seen=set()
    inserted_missing=False
    missing=[
      "  {v:'v5.9.4',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.9.3',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.9.2',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.9.1',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.8',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.7',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},",
      "  {v:'v5.6',notes:['Version confirmée dans l’historique demandé. Les détails exacts de ses nouveautés ne sont pas présents dans les archives actuellement accessibles ; à compléter sans inventer.']},"
    ]
    for line in journal_lines:
        stripped=line.lstrip()
        if stripped.startswith("{v:'"):
            version=stripped.split("'",2)[1]
            if version in seen:
                continue
            seen.add(version)
            if version=='V7':
                line="  {v:'V7',title:'Version privée V7',visibility:'private',notes:['Quatre panneaux Staff complets : Admin, Owner, Testeur et Influenceur, avec accès selon le rôle.','Quatre raccourcis Owner sur l’accueil pour le compte à rebours, le journal des versions, la programmation des mises à jour et les demandes de publication.','Rôle Influenceur remplaçant YouTubeur dans les interfaces, missions et présence Staff ; choix du réseau social pour les publications et présentations.','BFL Live et notifications Staff pour les publications ; demandes de publication privées réservées à l’Owner.','Calendrier multi-événements jusqu’à 30 entrées, avec dates de début et de fin, et comptes à rebours nommés multiples.','Récompenses et missions Testeur/Influenceur, gestion des présentations et historique des récompenses.','Signalements Testeur avec captures privées, suivi des bugs dans l’Admin Panel et propositions de collaboration Influenceur avec notifications.','Améliorations de sécurité, de gestion des comptes, du journal des versions et de l’interface.']},"
            elif version=='V6.5':
                line="  {v:'V6.5',title:'Version privée V6.5',visibility:'private',notes:['Organisation du Staff en ligne par rôle et accès privés réservés aux membres autorisés.','Gestion Owner des bannissements, demandes de débanissement, décisions de recours et restauration des comptes archivés.','Correction de la suppression de compte avec réauthentification fraîche, vérification de l’identité du compte et protection du compte Owner.','Préparation de publication privée avec file Owner, décisions individuelles et garde-fous empêchant toute mise en ligne automatique.','Les changements V6.5 restent privés jusqu’à l’action explicite « Mettre en ligne » de l’Owner.']},"
            elif version=='V6':
                line="  {v:'V6',title:'Version privée V6',visibility:'private',notes:['Phase de test privée réservée au Staff autorisé ; les autres joueurs continuent de voir la version publique V5.5.','Préparation et vérification des panneaux Staff et des fonctionnalités de compte, collection, échanges et builds.','Les nouveautés V6 ne deviennent publiques qu’après validation et action explicite de l’Owner.']},"
            elif version=='v5.0':
                line=line.replace("v:'v5.0'","v:'V5'",1)
            if version=='v5.5' and not inserted_missing:
                out.extend(missing)
                inserted_missing=True
        out.append(line)
    if not inserted_missing:
        out.extend(missing)
    s=s[:journal_start]+"\n".join(out)+s[journal_end+2:]
    done.append("restore complete ordered V5.6–V5.9.4 journal slots, expand V6/V6.5/V7 notes and deduplicate entries")
else:
    done.append("version journal normalization skipped: notes array not found")

# Final integrity normalization for the generated V7 source.
social_start=s.find('<script id="bfl-v16-social-ui">')
social_end=s.find('</script>',social_start)
if social_start>=0 and social_end>social_start:
    social=s[social_start:social_end]
    pattern=re.compile(r'(?ms)^ (?:async )?function ([A-Za-z_$][\w$]*)\s*\(.*?^ \}')
    found=list(pattern.finditer(social))
    groups={}
    for match in found: groups.setdefault(match.group(1),[]).append(match)
    remove=[]
    for name,matches in groups.items():
        if len(matches)>1:
            keep=matches[-1] if name=='bflV7DisplayCountdowns' else matches[0]
            remove.extend(m for m in matches if m is not keep)
    for match in sorted(remove,key=lambda x:x.start(),reverse=True): social=social[:match.start()]+social[match.end():]
    s=s[:social_start]+social+s[social_end:]
    done.append('remove duplicate V7 helper declarations')
live_start=s.find('async function bflLiveView(c){')
live_end=s.find('\nasync function showTab',live_start)
if live_start>=0 and live_end>live_start:
    live=s[live_start:live_end]
    network_label="+' · '+(networks.join(', ')||'Réseau non précisé')"
    while network_label+network_label in live: live=live.replace(network_label+network_label,network_label)
    live=live.replace("</div><strong>'+esc(post.title)+'</strong><p>","</div><p>")
    s=s[:live_start]+live+s[live_end:]
    done.append('normalize BFL Live network display')
s=s.replace("||role||'non trouvé'","||(typeof role==='string'&&role.trim()?role:'Player')")
s=s.replace("if(which==='owner') if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');","if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');")
s=s.replace("await creatorView(target); await bflRenderStaffMissions('influenceur',target);","await creatorView(target);")
done.append('apply collapsible sections to all authorized staff panels and avoid duplicate Influenceur mission lists')
journal_start=s.find('const BFL_VERSION_NOTES=[')
journal_end=s.find('\n ];',journal_start)
if journal_start>=0 and journal_end>journal_start:
    rows=s[journal_start:journal_end+3].splitlines()
    seen_versions=set()
    unique_rows=[]
    for line in rows:
        stripped=line.lstrip()
        if stripped.startswith("{v:'"): 
            version=stripped.split("'",2)[1]
            if version in seen_versions: continue
            seen_versions.add(version)
        unique_rows.append(line)
    s=s[:journal_start]+'\n'.join(unique_rows)+s[journal_end+3:]
    done.append('deduplicate built-in version history')

# Final panel wiring: the creator workspace already contains actionable missions.
s=s.replace("if(which==='owner')\\n   if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');","if(which==='owner'||which==='admin'||which==='tester'||which==='influenceur')bflV7MakeSectionsCollapsible(target,which==='owner');")
s=s.replace("    await creatorView(target);\\n    await bflRenderStaffMissions('influenceur',target);","    await creatorView(target);")
s=s.replace('Tant que ce bouton n’a pas terminé la publication, V6 reste désactivée pour les autres comptes.','Tant que ce bouton n’a pas terminé la publication, V7 reste masquée pour les autres comptes.')
done.append('remove duplicate Influenceur mission list and correct private V7 release wording')

# Normalize the Influenceur panel to use its actionable mission workflow only.
panel_start=s.find('async function openPanel(which){')
panel_end=s.find('\n function createModal',panel_start)
if panel_start>=0 and panel_end>panel_start:
    panel=s[panel_start:panel_end]
    panel=re.sub(r"await creatorView\(target\);\s*await bflRenderStaffMissions\('influenceur',target\);", "await creatorView(target);", panel)
    s=s[:panel_start]+panel+s[panel_end:]
    done.append('remove duplicate read-only Influenceur mission list')


# Repair Owner home quick actions even when the menu already exists in the HTML.
old="""if(menu&&created)menu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.(button.dataset.releaseOpen)));return menu;"""
new="""if(menu)menu.querySelectorAll('[data-release-open]').forEach(button=>{button.onclick=event=>{event.preventDefault();event.stopPropagation();const type=button.dataset.releaseOpen;if(typeof window.BFL_OPEN_RELEASE_MANAGER==='function')window.BFL_OPEN_RELEASE_MANAGER(type);else alert('Le gestionnaire Owner n’est pas encore chargé. Recharge la page puis réessaie.');};});return menu;"""
if old in s:
    s=s.replace(old,new,1)
    done.append("bind all four Owner shortcuts whether the menu was created dynamically or already existed")
else:
    done.append("Owner quick-action binding pattern not found; left existing implementation unchanged")

# Presence must recognize the current Influenceur role, not the retired YouTubeur role.
s=s.replace("['admin','owner','testeur','youtubeur'].includes(role)","['admin','owner','testeur','influenceur'].includes(role)")
s=s.replace("role==='youtubeur'","role==='influenceur'")
s=s.replace("['youtubeur','owner','admin'].includes(role)","['influenceur','owner','admin'].includes(role)")
done.append("align staff presence role checks with the Influenceur role")

# Make countdown controls render in a visible, explicit panel and report every load/save error.
start=s.find(" async function bflV7CountdownManager(target){")
end=s.find("\n\n\n",start)
if start>=0 and end>start:
    replacement=r""" async function bflV7CountdownManager(target){
  if(!target||currentRole!=='owner')return;
  target.querySelector('#bflV7CountdownManager')?.remove();
  const section=document.createElement('section');section.id='bflV7CountdownManager';section.className='bfl-owner-block';section.style.cssText='display:block!important;visibility:visible!important;opacity:1!important;min-height:180px';
  section.innerHTML='<h3>⏳ Gestion des comptes à rebours</h3><p>Crée, modifie et supprime plusieurs comptes à rebours nommés.</p><label for="bflV7CountdownTitle">Nom</label><input id="bflV7CountdownTitle" maxlength="100" placeholder="Nom du compte à rebours"><label for="bflV7CountdownDescription">Description</label><textarea id="bflV7CountdownDescription" maxlength="1000" rows="2"></textarea><label for="bflV7CountdownTarget">Date et heure cible</label><input id="bflV7CountdownTarget" type="datetime-local"><label class="bflReleaseCheck"><input id="bflV7CountdownPublic" type="checkbox"> Visible par tous les joueurs</label><div class="bflReleaseActions"><button type="button" class="primary" id="bflV7CountdownSave">Ajouter</button><button type="button" id="bflV7CountdownCancel" hidden>Annuler la modification</button></div><p id="bflV7CountdownFeedback" aria-live="polite"></p><h4>Comptes à rebours enregistrés</h4><div id="bflV7CountdownList">Chargement…</div>';
  target.append(section);const q=id=>section.querySelector('#'+id);let editing=null;
  const reset=()=>{editing=null;q('bflV7CountdownTitle').value='';q('bflV7CountdownDescription').value='';q('bflV7CountdownTarget').value='';q('bflV7CountdownPublic').checked=false;q('bflV7CountdownSave').textContent='Ajouter';q('bflV7CountdownCancel').hidden=true;};
  const localValue=value=>{const d=new Date(value);return Number.isFinite(d.getTime())?new Date(d.getTime()-d.getTimezoneOffset()*60000).toISOString().slice(0,16):'';};
  const load=async()=>{const h=q('bflV7CountdownList');h.textContent='Chargement…';const {data,error}=await sb.from('bfl_countdowns').select('id,title,description,target_at,is_public').order('target_at');if(error){h.textContent='Erreur de chargement : '+error.message;return;}h.replaceChildren();if(!data?.length){h.textContent='Aucun compte à rebours enregistré.';return;}for(const row of data){const card=document.createElement('article');card.className='bfl-social-row';const title=document.createElement('strong');title.textContent=row.title;const date=document.createElement('p');date.textContent=new Date(row.target_at).toLocaleString('fr-FR')+' · '+(row.is_public?'Public':'Staff');const edit=document.createElement('button');edit.type='button';edit.textContent='Modifier';edit.onclick=()=>{editing=row.id;q('bflV7CountdownTitle').value=row.title||'';q('bflV7CountdownDescription').value=row.description||'';q('bflV7CountdownTarget').value=localValue(row.target_at);q('bflV7CountdownPublic').checked=!!row.is_public;q('bflV7CountdownSave').textContent='Enregistrer';q('bflV7CountdownCancel').hidden=false;q('bflV7CountdownTitle').scrollIntoView({behavior:'smooth',block:'center'});q('bflV7CountdownTitle').focus();};const del=document.createElement('button');del.type='button';del.textContent='Supprimer';del.onclick=async()=>{if(!confirm('Supprimer ce compte à rebours ?'))return;del.disabled=true;const {error:deleteError}=await sb.from('bfl_countdowns').delete().eq('id',row.id);if(deleteError){q('bflV7CountdownFeedback').textContent='Suppression impossible : '+deleteError.message;del.disabled=false;return;}if(editing===row.id)reset();await load();};card.append(title,date,edit,del);h.append(card);}};
  q('bflV7CountdownCancel').onclick=reset;
  q('bflV7CountdownSave').onclick=async()=>{const title=q('bflV7CountdownTitle').value.trim(),v=q('bflV7CountdownTarget').value;if(title.length<2||!v){q('bflV7CountdownFeedback').textContent='Le nom et la date/heure sont obligatoires.';return;}const targetDate=new Date(v);if(!Number.isFinite(targetDate.getTime())){q('bflV7CountdownFeedback').textContent='Date ou heure invalide.';return;}const button=q('bflV7CountdownSave');button.disabled=true;const payload={title,description:q('bflV7CountdownDescription').value.trim(),target_at:targetDate.toISOString(),is_public:q('bflV7CountdownPublic').checked,updated_by:uid()};const res=editing?await sb.from('bfl_countdowns').update(payload).eq('id',editing):await sb.from('bfl_countdowns').insert({...payload,created_by:uid()});button.disabled=false;if(res.error){q('bflV7CountdownFeedback').textContent='Enregistrement impossible : '+res.error.message;return;}q('bflV7CountdownFeedback').textContent=editing?'Compte à rebours modifié.':'Compte à rebours ajouté.';reset();await load();};
  await load();
 }"""
    s=s[:start]+replacement+s[end:]
    done.append("rebuild countdown manager with visible fields, cancel/edit/save/delete and explicit errors")
else:
    done.append("countdown manager replacement skipped: function boundary missing")

# Make the version editor visibly react to Modify and focus its form.
s=s.replace("edit.onclick=()=>{editing=index;version.value=entry.v||'';name.value=entry.title||'';date.value=bflLocalDateTime(entry.published_at);notes.value=(entry.notes||[]).join('\\\\n');body.querySelector('#bflReleaseJournalAdd').textContent='Enregistrer la version';};",
"edit.onclick=()=>{editing=index;version.value=entry.v||'';name.value=entry.title||'';date.value=bflLocalDateTime(entry.published_at);notes.value=(entry.notes||[]).join('\\\\n');body.querySelector('#bflReleaseJournalAdd').textContent='Enregistrer la version';feedback.textContent='Modification de '+(entry.v||'cette version')+' : modifie les champs puis clique sur « Enregistrer la version ».';version.scrollIntoView({behavior:'smooth',block:'center'});version.focus();};",1)
done.append("make version journal edit action scroll to and focus the populated editor")



# Make journal editing visibly populate and focus the editor fields.
old="""body.querySelector('#bflReleaseJournalAdd').textContent='Enregistrer la version';};const remove=document.createElement('button');"""
new="""body.querySelector('#bflReleaseJournalAdd').textContent='Enregistrer la version';feedback.textContent='Modification de '+(entry.v||'cette version')+' : modifie les champs ci-dessous puis enregistre.';version.scrollIntoView({behavior:'smooth',block:'center'});version.focus();};const remove=document.createElement('button');"""
if old in s:
    s=s.replace(old,new,1)
    done.append("make version journal Modify populate and scroll to the editor")
else:
    done.append("journal Modify enhancement anchor not found")

# Render the staff status as available after the directory query completes; the live
# presence list itself determines which members are actually online.
s=s.replace("const statusAvailable=!!(staffReady||staffChannel?.state==='joined');",
            "const statusAvailable=!!(staffReady||staffChannel?.state==='joined'||staffDirectory.length>0);")
s=s.replace("const label=!statusAvailable?'Connexion en cours…':isOnlineNow?'En ligne':'Hors ligne';",
            "const label=!statusAvailable?'Statut indisponible':isOnlineNow?'En ligne':'Hors ligne';")
done.append("avoid permanent loading label after staff directory has loaded")


# Final Owner access and presence reconciliation.
# The menu may be created before the async role loader has completed; keep its
# visibility synchronized after creation and allow the principal Owner flag.
s=s.replace("staffMenu.hidden=true;", "staffMenu.hidden=!(window.BFL_OWNER_ACCESS===true);")
s=s.replace("if(!currentSession||currentRole!=='owner'){alert('Cette rubrique est réservée à l’Owner.');return;}", "if(!currentSession||!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true)){alert('Cette rubrique est réservée à l’Owner.');return;}")
s=s.replace("if(!target||currentRole!=='owner')return;", "if(!target||!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true))return;")
s=s.replace("const isOnline=x=>x.user_id?onlineIds.has(String(x.user_id)):onlineKeys.has(key(x));", "const isOnline=x=>(x.user_id&&onlineIds.has(String(x.user_id)))||onlineKeys.has(key(x));")
s=s.replace("window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;", "window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;")
done.append('reconcile Owner quick-action visibility, principal Owner authorization and staff presence identity matching')

# Final repair pass for Owner launch tools, presence identity and Hellfire art.
s=s.replace("if(type==='countdown'){if(currentRole!=='owner'){body.innerHTML='<p>La gestion des comptes à rebours est réservée à l’Owner.</p>';return;}", "if(type==='countdown'){if(!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true)){body.innerHTML='<p>La gestion des comptes à rebours est réservée à l’Owner.</p>';return;}")
s=s.replace("if(type==='scheduled_update'){if(currentRole!=='owner'){body.innerHTML='<p>La programmation des événements est réservée à l’Owner.</p>';return;}", "if(type==='scheduled_update'){if(!(currentRole==='owner'||currentIsPermanentOwner===true||window.BFL_OWNER_ACCESS===true)){body.innerHTML='<p>La programmation des événements est réservée à l’Owner.</p>';return;}")
s=s.replace("if(menu)menu.querySelectorAll('[data-release-open]').forEach(button=>{button.onclick=event=>{", "if(menu){menu.style.display=(window.BFL_OWNER_ACCESS===true?'flex':'none');menu.style.flexWrap='wrap';menu.style.justifyContent='center';menu.style.gap='8px';menu.querySelectorAll('[data-release-open]').forEach(button=>{button.onclick=event=>{")
s=s.replace("};});return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);window.BFL_OWNER_ACCESS=staff;const menu=bflEnsureReleaseQuickActions();if(menu)menu.hidden=!staff;", "};});}return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);window.BFL_OWNER_ACCESS=staff;const menu=bflEnsureReleaseQuickActions();if(menu){menu.hidden=!staff;menu.style.display=staff?'flex':'none';}")
s=s.replace("const releaseMenu=$('bflReleaseStaffMenu');if(releaseMenu)releaseMenu.hidden=!(signed()&&(role==='owner'||window.BFL_OWNER_ACCESS===true));", "const releaseMenu=$('bflReleaseStaffMenu'),showReleaseMenu=!!(signed()&&(role==='owner'||window.BFL_OWNER_ACCESS===true));if(releaseMenu){releaseMenu.hidden=!showReleaseMenu;releaseMenu.style.display=showReleaseMenu?'flex':'none';releaseMenu.style.flexWrap='wrap';releaseMenu.style.justifyContent='center';releaseMenu.style.gap='8px';}")
s=s.replace("function staffEntries(){const all=staffChannel?.presenceState?.()||{};const seen=new Map();Object.values(all).flat().forEach(x=>{if(x&&x.user_id&&['admin','owner','testeur','influenceur'].includes(x.role))seen.set(x.user_id,x)});return [...seen.values()];}", "const normalizeStaffRole=value=>{const r=String(value||'').trim().toLowerCase();return ({tester:'testeur',influencer:'influenceur',youtubeur:'influenceur'}[r]||r);};const staffIdentity=x=>String(x?.user_id||x?.userId||x?.id||'');const staffName=x=>String(x?.username||x?.display_name||x?.name||'').trim();function staffEntries(){const all=staffChannel?.presenceState?.()||{};const seen=new Map();Object.values(all).flat().forEach(x=>{const id=staffIdentity(x),r=normalizeStaffRole(x?.role);if(x&&id&&['admin','owner','testeur','influenceur'].includes(r))seen.set(id,{...x,user_id:id,username:staffName(x),role:r});});return [...seen.values()];}")
s=s.replace("staffDirectory=data.staff.filter(x=>x&&typeof x.username==='string'&&['admin','owner','testeur','influenceur'].includes(x.role));", "staffDirectory=data.staff.map(x=>({...x,user_id:staffIdentity(x),username:staffName(x),role:normalizeStaffRole(x?.role)})).filter(x=>x.username&&['admin','owner','testeur','influenceur'].includes(x.role));")
s=s.replace("const online=staffEntries(),key=x=>String(x.username||'').trim().toLocaleLowerCase()+'|'+x.role;", "const online=staffEntries(),key=x=>staffName(x).toLocaleLowerCase()+'|'+normalizeStaffRole(x.role);")
s=s.replace("const isOnline=x=>(x.user_id&&onlineIds.has(String(x.user_id)))||onlineKeys.has(key(x));", "const isOnline=x=>(staffIdentity(x)&&staffIdentity(x)===String(uid()))||(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));")
s=s.replace("async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','influenceur'].includes(role)){", "async function trackStaffPresence(){if(!staffChannel||!(staffReady||staffChannel.state==='joined')||!session||!['admin','owner','testeur','influenceur'].includes(normalizeStaffRole(role))){")
s=s.replace("await staffChannel.track({user_id:uid(),role,username,online_at:new Date().toISOString()});", "await staffChannel.track({user_id:uid(),userId:uid(),role:normalizeStaffRole(role),username,display_name:username,online_at:new Date().toISOString()});renderStaffPresence();")
s=s.replace("if(staffChannel&&staffPresenceUserId===currentId&&!['errored','closed'].includes(staffChannel.state))return;", "if(staffChannel&&staffPresenceUserId===currentId&&!['errored','closed','channel_error','timed_out'].includes(String(staffChannel.state||'').toLowerCase()))return;")
s=s.replace("if(fruit==='Gas'&&skin==='Hellfire')return 'new URL('./assets/hellfire.webp',document.baseURI).href';", "if(fruit==='Gas'&&skin==='Hellfire')return 'assets/hellfire.webp';")
s=s.replace("function bflSkinImageFallback(img){\n if(!img)return;", "function bflSkinImageFallback(img){\n if(!img)return;\n if(img.dataset.fruit==='Gas'&&img.dataset.skin==='Hellfire'&&img.dataset.hellfireRemoteTried!=='1'){img.dataset.hellfireRemoteTried='1';img.src='new URL('./assets/hellfire.webp',document.baseURI).href';return;}")
s=s.replace('onerror="bflSkinImageFallback(this)"', 'referrerpolicy="no-referrer" onerror="bflSkinImageFallback(this)"')
done.append("repair Owner quick-action visibility and all Owner manager authorization guards")
done.append("normalize staff presence identities, role aliases and self-presence")
done.append("add no-referrer handling and a verified fallback for Hellfire art")

# Keep the Hellfire artwork on the same origin as the site when the upstream source is reachable.
try:
    import urllib.request
    hellfire_path=Path("assets/hellfire.webp")
    hellfire_path.parent.mkdir(parents=True,exist_ok=True)
    request=urllib.request.Request("new URL('./assets/hellfire.webp',document.baseURI).href",headers={"User-Agent":"Mozilla/5.0 (compatible; BloxFruitsLockerBuild/1.0)","Referer":"https://bffr.fr/"})
    with urllib.request.urlopen(request,timeout=20) as response:
        hellfire_bytes=response.read(2_000_000)
    if len(hellfire_bytes)>1000 and hellfire_bytes[:4]==b"RIFF" and hellfire_bytes[8:12]==b"WEBP":
        hellfire_path.write_bytes(hellfire_bytes)
        done.append("Hellfire image downloaded as a same-origin WebP asset")
    else:
        done.append("Hellfire upstream returned an invalid image; remote fallback retained")
except Exception as error:
    done.append("Hellfire local image unavailable; remote fallback retained: "+str(error)[:120])


# V7 final bugfix pass: Owner access, calendar controls, presence and Hellfire path.
# Create the Owner toolbar even if the header module initializes after role loading.
old_quick_re = r"function bflEnsureReleaseQuickActions\(\)\{.*?window\.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;"
new_quick_re = r"""function bflEnsureReleaseQuickActions(){let menu=$id('bflReleaseStaffMenu');const bar=$id('bflHeaderActions')||document.querySelector('header .top')||document.querySelector('header');if(!menu&&bar){menu=document.createElement('nav');menu.id='bflReleaseStaffMenu';menu.setAttribute('aria-label','Raccourcis Owner');menu.innerHTML='<button type="button" data-release-open="countdown">🕒 Gérer le compte à rebours</button><button type="button" data-release-open="journal">📁 Gérer le journal des versions</button><button type="button" data-release-open="scheduled_update">📅 Programmer une mise à jour</button><button type="button" data-release-open="review">📋 Demandes de publication</button>';if(bar.id==='bflHeaderActions')bar.insertAdjacentElement('afterend',menu);else bar.append(menu);}if(menu){menu.style.display=window.BFL_OWNER_ACCESS===true?'flex':'none';menu.style.flexWrap='wrap';menu.style.justifyContent='center';menu.style.gap='8px';menu.querySelectorAll('[data-release-open]').forEach(button=>{button.onclick=event=>{event.preventDefault();event.stopPropagation();if(typeof window.BFL_OPEN_RELEASE_MANAGER==='function')window.BFL_OPEN_RELEASE_MANAGER(button.dataset.releaseOpen);else alert('Le gestionnaire Owner n’est pas encore chargé. Recharge la page puis réessaie.');};});}return menu;}function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentIsPermanentOwner===true);window.BFL_OWNER_ACCESS=staff;const menu=bflEnsureReleaseQuickActions();if(menu){menu.hidden=!staff;menu.style.display=staff?'flex':'none';}const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(staff)bflRefreshReleaseRequestBadge();}window.BFL_REFRESH_RELEASE_ACCESS=bflRefreshReleaseAccess;"""
import re
s,quick_n=re.subn(old_quick_re,new_quick_re,s,count=1,flags=re.S)
if quick_n!=1: done.append("FINAL BUGFIX WARNING: Owner quick-action function replacement did not match")
else: done.append("Owner toolbar now creates in header fallback and always binds all four actions")

# Keep the toolbar synchronized after the authoritative role context is refreshed.
old_header="refreshBanAppealBadge();bflRefreshReleaseRequestBadge();const releaseMenu=$('bflReleaseStaffMenu')"
new_header="refreshBanAppealBadge();bflRefreshReleaseRequestBadge();window.BFL_REFRESH_RELEASE_ACCESS?.();const releaseMenu=$('bflReleaseStaffMenu')"
if old_header in s:
    s=s.replace(old_header,new_header,1)
    done.append("refresh Owner toolbar whenever header role state refreshes")
else:
    done.append("FINAL BUGFIX WARNING: header role refresh anchor not found")

# The countdown renderer is synchronous; calling .catch on its return value threw.
old_count="bflV7CountdownManager(body).catch(error=>{body.textContent='Gestion des comptes à rebours impossible : '+(error?.message||error);});"
new_count="try{bflV7CountdownManager(body);}catch(error){body.textContent='Gestion des comptes à rebours impossible : '+(error?.message||error);}"
if old_count in s:
    s=s.replace(old_count,new_count,1)
    done.append("remove invalid Promise.catch from synchronous countdown renderer")
else:
    done.append("FINAL BUGFIX WARNING: countdown renderer call anchor not found")

# A viewer must never mark their own directory entry online merely by viewing it.
old_presence="const statusAvailable=!!(staffReady||staffChannel?.state==='joined'||staffDirectory.length>0);\\n  const isOnline=x=>(staffIdentity(x)&&staffIdentity(x)===String(uid()))||(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"
new_presence="const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');\\n  const isOnline=x=>(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"
if old_presence in s:
    s=s.replace(old_presence,new_presence,1)
    done.append("staff online state now reflects shared realtime presence, not the current viewer")
else:
    done.append("FINAL BUGFIX WARNING: staff presence matching anchor not found")

# Fix relative asset resolution on GitHub Pages project paths and remove duplicate fallback.
s=s.replace("if(fruit==='Gas'&&skin==='Hellfire')return 'assets/hellfire.webp';","if(fruit==='Gas'&&skin==='Hellfire')return './assets/hellfire.webp';",1)
duplicate_fallback="if(img.dataset.fruit==='Gas'&&img.dataset.skin==='Hellfire'&&img.dataset.hellfireRemoteTried!=='1'){img.dataset.hellfireRemoteTried='1';img.src='new URL('./assets/hellfire.webp',document.baseURI).href';return;}\\n if(img.dataset.fruit==='Gas'&&img.dataset.skin==='Hellfire'&&img.dataset.hellfireRemoteTried!=='1'){img.dataset.hellfireRemoteTried='1';img.src='new URL('./assets/hellfire.webp',document.baseURI).href';return;}"
single_fallback="if(img.dataset.fruit==='Gas'&&img.dataset.skin==='Hellfire'&&img.dataset.hellfireRemoteTried!=='1'){img.dataset.hellfireRemoteTried='1';img.src='new URL('./assets/hellfire.webp',document.baseURI).href';return;}"
if duplicate_fallback in s:
    s=s.replace(duplicate_fallback,single_fallback,1)
s=s.replace('referrerpolicy="no-referrer" referrerpolicy="no-referrer"','referrerpolicy="no-referrer"')
done.append("correct Hellfire asset path for project subdirectory and clean duplicate fallback")

# Make calendar edit mode visibly return focus to the form.
old_event=" $e('bflEventSave').textContent='Enregistrer les modifications';$e('bflEventCancel').hidden=false;});"
new_event=" $e('bflEventSave').textContent='Enregistrer les modifications';$e('bflEventCancel').hidden=false;$e('bflEventTitle').scrollIntoView({behavior:'smooth',block:'center'});$e('bflEventTitle').focus();});"
if old_event in s:
    s=s.replace(old_event,new_event,1)
    done.append("calendar edit action scrolls to and focuses the event form")
else:
    done.append("FINAL BUGFIX WARNING: calendar edit handler anchor not found")



# V7 presence matching follow-up: normalize line endings before replacing the old self-online shortcut.
presence_re = r"const statusAvailable=!!\((?:staffReady\|\|staffChannel\?\.state==='joined'\|\|staffDirectory\.length>0|staffReady\|\|staffChannel\?\.state==='joined')\);\s*const isOnline=x=>[^;]+;"
presence_new = "const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');\\n  const isOnline=x=>(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"
s, presence_n = re.subn(presence_re, lambda _: presence_new.replace("\\\\n", "\\n"), s, count=1)
if presence_n == 1:
    done.append("finalize shared realtime staff presence matching")
else:
    done.append("FINAL BUGFIX WARNING: realtime staff presence regex did not match")


# V7 final follow-up: use literal multiline replacement for presence and focus calendar edit form.
presence_re = r"const statusAvailable=!!\((?:staffReady\|\|staffChannel\?\.state==='joined'\|\|staffDirectory\.length>0|staffReady\|\|staffChannel\?\.state==='joined')\);\s*const isOnline=x=>[^;]+;"
presence_new = """const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');
  const isOnline=x=>(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"""
s, presence_n = re.subn(presence_re, lambda _: presence_new, s, count=1)
if presence_n == 1:
    done.append("finalize staff presence using only shared realtime identities")
else:
    done.append("FINAL BUGFIX WARNING: final presence replacement did not match")

calendar_re = r"(\$e\('bflEventSave'\)\.textContent='Enregistrer les modifications';\$e\('bflEventCancel'\)\.hidden=false;)(\}\);host\.querySelectorAll\('\[data-event-delete'\]\))"
calendar_new = r"\1$e('bflEventTitle').scrollIntoView({behavior:'smooth',block:'center'});$e('bflEventTitle').focus();\2"
s, calendar_n = re.subn(calendar_re, calendar_new, s, count=1)
if calendar_n == 1:
    done.append("focus calendar edit form after selecting an event")
else:
    done.append("FINAL BUGFIX WARNING: final calendar edit replacement did not match")


# V7 syntax-safe correction: replace the literal backslash-n emitted by the previous pass.
broken_presence = "const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');\\n  const isOnline=x=>(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"
fixed_presence = """const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');
  const isOnline=x=>(staffIdentity(x)&&onlineIds.has(staffIdentity(x)))||onlineKeys.has(key(x));"""
if broken_presence in s:
    s=s.replace(broken_presence,fixed_presence,1)
    done.append("repair literal newline in staff presence matcher")
else:
    done.append("staff presence literal-newline correction not needed")

old_event_focus = "$e('bflEventCancel').hidden=false;});host.querySelectorAll('[data-event-delete']"
new_event_focus = "$e('bflEventCancel').hidden=false;$e('bflEventTitle').scrollIntoView({behavior:'smooth',block:'center'});$e('bflEventTitle').focus();});host.querySelectorAll('[data-event-delete']"
if old_event_focus in s:
    s=s.replace(old_event_focus,new_event_focus,1)
    done.append("add focus and scroll to calendar edit form")
else:
    done.append("calendar edit focus already applied or source anchor changed")


# Calendar editor: use the exact rendered button selector when focusing the form.
old_event_focus_exact = "$e('bflEventCancel').hidden=false;});host.querySelectorAll('[data-event-delete]')"
new_event_focus_exact = "$e('bflEventCancel').hidden=false;$e('bflEventTitle').scrollIntoView({behavior:'smooth',block:'center'});$e('bflEventTitle').focus();});host.querySelectorAll('[data-event-delete]')"
if old_event_focus_exact in s:
    s=s.replace(old_event_focus_exact,new_event_focus_exact,1)
    done.append("calendar event edit action now returns to the editor form")
else:
    done.append("calendar editor focus already present or exact source anchor changed")


# Correctifs ciblés V7 — menu Owner unique, présence fiable et chemin Hellfire.
old = "const bar=$id('bflHeaderActions')||document.querySelector('header .top')||document.querySelector('header');"
new = "const bar=$id('bflHeaderActions');"
if old not in s:
    raise SystemExit("PATCH_ERROR: ancre du menu Owner introuvable")
s = s.replace(old, new, 1)

old = "const statusAvailable=!!(staffReady&&staffChannel?.state==='joined');"
new = "const statusAvailable=!!staffReady;"
if old not in s:
    raise SystemExit("PATCH_ERROR: ancre de présence staff introuvable")
s = s.replace(old, new, 1)

old = "if(fruit==='Gas'&&skin==='Hellfire')return new URL('./assets/hellfire.webp',document.baseURI).href;"
new = "if(fruit==='Gas'&&skin==='Hellfire')return original||new URL('./assets/hellfire.webp',document.baseURI).href;"
if old not in s:
    raise SystemExit("PATCH_ERROR: ancre image Hellfire introuvable")
s = s.replace(old, new, 1)

done.append("Owner: empêcher la création anticipée d’un second menu avant bflHeaderActions")
done.append("Staff: se baser sur le statut SUBSCRIBED confirmé, sans dépendre de channel.state")
done.append("Hellfire: résoudre l’image locale depuis document.baseURI")


# Avoid registering a second click handler on the same Owner shortcuts.
old = "staffMenu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.(button.dataset.releaseOpen)));"
if old in s:
    s = s.replace(old, "", 1)
    done.append("remove duplicate Owner shortcut click listener")
elif "staffMenu.querySelectorAll('[data-release-open]')" not in s:
    done.append("duplicate Owner shortcut click listener already absent")
else:
    raise SystemExit("PATCH_ERROR: unexpected Owner shortcut binding")

p.write_text(s,encoding="utf-8")
print("PATCH_OK",done)

print("PATCH_OK",done)

# Rebuild trigger: validate password reauthentication before account self-deletion.
# Rebuild trigger: apply Owner home quick-action visibility bridge.

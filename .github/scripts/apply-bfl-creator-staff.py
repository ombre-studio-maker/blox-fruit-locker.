from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
done=[]

def rep(old,new,label):
    global s
    if old in s:
        s=s.replace(old,new,1)
        done.append(label)
    elif new in s:
        done.append(label+" (already applied)")
    else:
        raise SystemExit(label+": pattern not found")

# Dedicated quick-access buttons; each opens its own panel in the cloud overlay.
rep(
'''<button id="bflNavAdmin" type="button" hidden>🛡️ Admin Panel</button><button id="bflNavOwner" type="button" hidden>👑 Owner Panel</button>''',
'''<button id="bflNavAdmin" type="button" hidden>🛡️ Admin Panel</button><button id="bflNavOwner" type="button" hidden>👑 Owner Panel</button><button id="bflNavTester" type="button" hidden>🧪 Panel Testeur</button><button id="bflNavYouTubeur" type="button" hidden>🎬 Panel YouTubeur</button>''',
"add independent tester and YouTubeur navigation buttons"
)

rep(
'''$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');''',
'''$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');$('bflNavTester').hidden=!(role==='testeur'||role==='owner');$('bflNavYouTubeur').hidden=!(role==='youtubeur'||role==='owner'||role==='admin');''',
"show panels only to their authorized roles"
)

rep(
'''$('bflNavAdmin').onclick=()=>openPanel('admin');$('bflNavOwner').onclick=()=>openPanel('owner');''',
'''$('bflNavAdmin').onclick=()=>openPanel('admin');$('bflNavOwner').onclick=()=>openPanel('owner');$('bflNavTester').onclick=()=>openPanel('tester');$('bflNavYouTubeur').onclick=()=>openPanel('youtubeur');''',
"connect dedicated panel buttons"
)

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
 if(fruit==='Gas'&&skin==='Hellfire')return 'https://bffr.fr/wiki/assets/img/hellfire/card-400.webp';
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

p.write_text(s,encoding="utf-8")
print("PATCH_OK",done)

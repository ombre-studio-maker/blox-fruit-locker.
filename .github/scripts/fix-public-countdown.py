from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

# 1) Countdown: live seconds, initial settings load, and staff access refresh.
old_timer = """const tickCountdown=()=>{const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=settings.countdown_enabled!==false&&Number.isFinite(target)&&target>Date.now();let days=0,hours=0,minutes=0;if(active){let ms=target-Date.now();days=Math.floor(ms/86400000);ms%=86400000;hours=Math.floor(ms/3600000);ms%=3600000;minutes=Math.floor(ms/60000);}countdown.querySelector('[data-countdown-value]').textContent='Mise à jour dans '+days+' jour '+hours+' heure '+minutes+' minute';countdown.querySelector('[data-countdown-date]').textContent=active?'Publication prévue le '+new Date(target).toLocaleString('fr-FR'):'Aucune mise à jour programmée';};tickCountdown();setInterval(tickCountdown,1000);$('bflCountdownSettingsButton').addEventListener('click',()=>bflOpenReleaseManager('countdown'));setInterval(()=>{if(typeof loadPublicSettings==='function')loadPublicSettings();},30000);"""
new_timer = """countdown.setAttribute('role','timer');countdown.setAttribute('aria-live','off');const tickCountdown=()=>{const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=settings.countdown_enabled!==false&&Number.isFinite(target)&&target>Date.now();let days=0,hours=0,minutes=0,seconds=0;if(active){let ms=target-Date.now();days=Math.floor(ms/86400000);ms%=86400000;hours=Math.floor(ms/3600000);ms%=3600000;minutes=Math.floor(ms/60000);ms%=60000;seconds=Math.floor(ms/1000);}countdown.querySelector('[data-countdown-value]').textContent=active?'Mise à jour dans '+days+' jour '+hours+' heure '+minutes+' minute '+seconds+' seconde':'Mise à jour dans 0 jour 0 heure 0 minute';countdown.querySelector('[data-countdown-date]').textContent=active?'Publication prévue le '+new Date(target).toLocaleString('fr-FR'):'Aucune mise à jour programmée';};if(typeof loadPublicSettings==='function')loadPublicSettings();tickCountdown();setInterval(tickCountdown,1000);$('bflCountdownSettingsButton').addEventListener('click',()=>bflOpenReleaseManager('countdown'));if(typeof bflRefreshReleaseAccess==='function')bflRefreshReleaseAccess();setInterval(()=>{if(typeof loadPublicSettings==='function')loadPublicSettings();},30000);"""
if old_timer in source:
    if source.count(old_timer) != 1:
        raise SystemExit("Countdown block is not unique; refusing to patch.")
    source = source.replace(old_timer, new_timer, 1)
elif "seconds=0" not in source or "countdown.setAttribute('role','timer')" not in source:
    raise SystemExit("Countdown source not recognized; refusing to patch.")

# 2) YouTuber mission reward wording: reflect the actual mission history.
old_copy = "Après vérification par l’équipe, la récompense prévue pour la mission sera ajoutée à tes récompenses."
new_copy = "Après vérification par l’équipe, la mission validée et sa récompense prévue apparaîtront dans ton historique."
if old_copy in source:
    source = source.replace(old_copy, new_copy, 1)
elif new_copy not in source:
    raise SystemExit("YouTuber mission text not found; refusing to patch.")

# 3) Foldable top header from the validated 10:30 staging tranche.
fold_style = """<style id="bfl-v6-header-fold-style">
header.bfl-v6-header-collapsed .top{display:none!important}
#bflV6HeaderToggle{display:block;margin:0 auto 8px;padding:7px 12px;border:1px solid #53677f;border-radius:10px;background:#17283b;color:#edf4ff;font:700 12px/1.2 inherit;cursor:pointer}
#bflV6HeaderToggle:hover{border-color:#f3bd55}
@media(max-width:600px){#bflV6HeaderToggle{width:100%;max-width:220px}}
</style>

"""
fold_script = """<script id="bfl-v6-header-fold">
(function(){
  function install(){
    const header=document.querySelector('header');
    const top=header&&header.querySelector('.top');
    if(!header||!top||document.getElementById('bflV6HeaderToggle'))return;
    const button=document.createElement('button');
    button.id='bflV6HeaderToggle';
    button.type='button';
    button.setAttribute('aria-controls','bflSiteHeaderTop');
    button.setAttribute('aria-expanded','true');
    button.textContent='⌃ Réduire la partie supérieure';
    top.id=top.id||'bflSiteHeaderTop';
    const apply=collapsed=>{
      header.classList.toggle('bfl-v6-header-collapsed',collapsed);
      button.setAttribute('aria-expanded',String(!collapsed));
      button.textContent=collapsed?'⌄ Déplier la partie supérieure':'⌃ Réduire la partie supérieure';
    };
    button.addEventListener('click',()=>apply(!header.classList.contains('bfl-v6-header-collapsed')));
    header.insertBefore(button,top);
    apply(false);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});
  else install();
})();
</script>

"""
if 'id="bfl-v6-header-fold-style"' not in source:
    marker = "</style>\n\n</head>"
    if marker not in source:
        raise SystemExit("Header style insertion point not found.")
    source = source.replace(marker, "</style>\n\n" + fold_style + "</head>", 1)
if 'id="bfl-v6-header-fold"' not in source:
    marker = "</body></html>"
    if marker not in source:
        raise SystemExit("Header script insertion point not found.")
    source = source.replace(marker, fold_script + "</body></html>", 1)


# 4) The header controls live in a separate script scope. Expose the manager
#    explicitly so the clock and staff shortcuts can open the existing panel.
export_marker = " function bflOpenVersionJournal(){"
export_line = " window.BFL_OPEN_RELEASE_MANAGER=bflOpenReleaseManager;\n"
if "window.BFL_OPEN_RELEASE_MANAGER=bflOpenReleaseManager;" not in source:
    if source.count(export_marker) != 1:
        raise SystemExit("Release-manager export point not found; refusing to patch.")
    source = source.replace(export_marker, export_line + export_marker, 1)

old_clock_handler = "$('bflCountdownSettingsButton').addEventListener('click',()=>bflOpenReleaseManager('countdown'));"
new_clock_handler = "$('bflCountdownSettingsButton').addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.('countdown'));"
if old_clock_handler in source:
    source = source.replace(old_clock_handler, new_clock_handler, 1)
elif new_clock_handler not in source:
    raise SystemExit("Countdown button handler not found; refusing to patch.")

old_staff_handler = "staffMenu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>bflOpenReleaseManager(button.dataset.releaseOpen)));"
new_staff_handler = "staffMenu.querySelectorAll('[data-release-open]').forEach(button=>button.addEventListener('click',()=>window.BFL_OPEN_RELEASE_MANAGER?.(button.dataset.releaseOpen)));"
if old_staff_handler in source:
    source = source.replace(old_staff_handler, new_staff_handler, 1)
elif new_staff_handler not in source:
    raise SystemExit("Staff release-button handler not found; refusing to patch.")



# 5) Community navigation: keep buttons available while logged out (openSocial
#    presents the sign-in prompt) and tolerate refresh/network errors.
old_nav = "$('bflNavMessages').onclick=()=>openSocial('messages');$('bflNavTrades').onclick=()=>openSocial('trades');$('bflNavPlayers').onclick=()=>openSocial('players');"
new_nav = "const openSocialSafely=async(tab)=>{try{await refresh();}catch(error){console.warn('Actualisation avant ouverture communautaire indisponible',error);}try{await openSocial(tab);}catch(error){console.error('Ouverture communautaire impossible',error);status('Impossible d’ouvrir cette rubrique. Réessaie dans un instant.');}};$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavPlayers').onclick=()=>openSocialSafely('players');"
if old_nav in source:
    if source.count(old_nav) != 1:
        raise SystemExit("Community navigation block is ambiguous; refusing to patch.")
    source = source.replace(old_nav, new_nav, 1)
elif "const openSocialSafely=async(tab)=>" not in source:
    raise SystemExit("Community navigation block not found; refusing to patch.")

old_disabled = "$('bflNavMessages').disabled=!signed();$('bflNavTrades').disabled=!signed();$('bflNavPlayers').disabled=!signed();"
new_disabled = "$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;"
if old_disabled in source:
    if source.count(old_disabled) != 1:
        raise SystemExit("Community button state is ambiguous; refusing to patch.")
    source = source.replace(old_disabled, new_disabled, 1)
elif new_disabled not in source:
    raise SystemExit("Community button state not found; refusing to patch.")

# 6) Owner may use the creator workspace; Admin is not implicitly granted.
old_tab = "if(creatorTab)creatorTab.hidden=!['youtubeur','owner','admin'].includes(role);"
new_tab = "if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);"
if old_tab in source:
    if source.count(old_tab) != 1:
        raise SystemExit("Creator tab visibility is ambiguous; refusing to patch.")
    source = source.replace(old_tab, new_tab, 1)
elif new_tab not in source:
    raise SystemExit("Creator tab visibility rule not found; refusing to patch.")

old_guard = "if(role!=='youtubeur')throw new Error('Cet espace est réservé au rang YouTubeur.');"
new_guard = "if(!['youtubeur','owner'].includes(role))throw new Error('Cet espace est réservé aux YouTubeurs et à l’Owner.');"
if old_guard in source:
    source = source.replace(old_guard, new_guard)
elif new_guard not in source:
    raise SystemExit("Creator workspace access guard not found; refusing to patch.")


path.write_text(source, encoding="utf-8")
print("Applied 10:30 header fold, YouTuber mission-history copy, and live countdown repair.")

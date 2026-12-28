from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")
old = """const tickCountdown=()=>{const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=settings.countdown_enabled!==false&&Number.isFinite(target)&&target>Date.now();let days=0,hours=0,minutes=0;if(active){let ms=target-Date.now();days=Math.floor(ms/86400000);ms%=86400000;hours=Math.floor(ms/3600000);ms%=3600000;minutes=Math.floor(ms/60000);}countdown.querySelector('[data-countdown-value]').textContent='Mise à jour dans '+days+' jour '+hours+' heure '+minutes+' minute';countdown.querySelector('[data-countdown-date]').textContent=active?'Publication prévue le '+new Date(target).toLocaleString('fr-FR'):'Aucune mise à jour programmée';};tickCountdown();setInterval(tickCountdown,1000);$('bflCountdownSettingsButton').addEventListener('click',()=>bflOpenReleaseManager('countdown'));setInterval(()=>{if(typeof loadPublicSettings==='function')loadPublicSettings();},30000);"""
new = """countdown.setAttribute('role','timer');countdown.setAttribute('aria-live','off');const tickCountdown=()=>{const settings=window.BFL_V32_SETTINGS||{},raw=settings.next_update_at,target=raw?new Date(raw).getTime():0,active=settings.countdown_enabled!==false&&Number.isFinite(target)&&target>Date.now();let days=0,hours=0,minutes=0,seconds=0;if(active){let ms=target-Date.now();days=Math.floor(ms/86400000);ms%=86400000;hours=Math.floor(ms/3600000);ms%=3600000;minutes=Math.floor(ms/60000);ms%=60000;seconds=Math.floor(ms/1000);}countdown.querySelector('[data-countdown-value]').textContent=active?'Mise à jour dans '+days+' jour '+hours+' heure '+minutes+' minute '+seconds+' seconde':'Mise à jour dans 0 jour 0 heure 0 minute';countdown.querySelector('[data-countdown-date]').textContent=active?'Publication prévue le '+new Date(target).toLocaleString('fr-FR'):'Aucune mise à jour programmée';};if(typeof loadPublicSettings==='function')loadPublicSettings();tickCountdown();setInterval(tickCountdown,1000);$('bflCountdownSettingsButton').addEventListener('click',()=>bflOpenReleaseManager('countdown'));if(typeof bflRefreshReleaseAccess==='function')bflRefreshReleaseAccess();setInterval(()=>{if(typeof loadPublicSettings==='function')loadPublicSettings();},30000);"""
if old not in source:
    if "seconds=0" in source and "countdown.setAttribute('role','timer')" in source:
        print("Countdown patch already present; no change needed.")
        raise SystemExit(0)
    raise SystemExit("Expected countdown block not found exactly once; refusing to alter the file.")
if source.count(old) != 1:
    raise SystemExit(f"Expected one countdown block, found {source.count(old)}.")
path.write_text(source.replace(old, new), encoding="utf-8")
print("Countdown updated: live seconds, initial settings load, timer semantics, and staff access refresh.")

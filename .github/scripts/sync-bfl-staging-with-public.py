from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

old = "$('bflNavMessages').onclick=()=>openSocial('messages');$('bflNavTrades').onclick=()=>openSocial('trades');$('bflNavPlayers').onclick=()=>openSocial('players');"
new = "const openSocialSafely=async(tab)=>{try{await refresh();}catch(error){console.warn('Actualisation avant ouverture communautaire indisponible',error);}try{await openSocial(tab);}catch(error){console.error('Ouverture communautaire impossible',error);status('Impossible d’ouvrir cette rubrique. Réessaie dans un instant.');}};$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavPlayers').onclick=()=>openSocialSafely('players');"
if old in source:
    source = source.replace(old, new, 1)
elif new not in source:
    raise SystemExit("Navigation communautaire : bloc attendu introuvable")

old_disabled = "$('bflNavMessages').disabled=!signed();$('bflNavTrades').disabled=!signed();$('bflNavPlayers').disabled=!signed();"
new_disabled = "$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;"
if old_disabled in source:
    source = source.replace(old_disabled, new_disabled, 1)

refresh_header = " function refreshHeader(){if(!$('bflHeaderActions'))return;$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;$('bflNavAdmin').hidden=!has('admin');$('bflNavOwner').hidden=!has('owner');const staffBtn=$('bflStaffOnlineBtn');if(staffBtn)staffBtn.hidden=!signed();if(staffBtn)staffBtn.textContent='🟢 Staff en ligne';renderStaffPresence();bflRefreshReleaseAccess();}\n"
if "function refreshHeader()" not in source:
    marker = " async function openPanel(which){"
    if source.count(marker) != 1:
        raise SystemExit("Insertion de refreshHeader impossible : point d’insertion ambigu")
    source = source.replace(marker, refresh_header + marker, 1)

if "openSocialSafely" not in source or "function refreshHeader()" not in source:
    raise SystemExit("Vérification navigation communautaire échouée")
if "$('bflNavTrades').disabled=false;" not in source:
    raise SystemExit("Vérification état du bouton Trades échouée")

path.write_text(source, encoding="utf-8")
print("PATCH_OK: navigation communautaire tolérante aux erreurs de refresh; boutons accessibles; refreshHeader restauré.")

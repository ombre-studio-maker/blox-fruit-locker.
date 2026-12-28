from pathlib import Path

path = Path("index.html")
html = path.read_text(encoding="utf-8")

old = """$('bflNavAccount').onclick=()=>$('bflCloudOpen')?.click();$('bflNavVersions').onclick=()=>window.BFL_OPEN_VERSION_JOURNAL?.();$('bflNavMessages').onclick=async()=>{await refresh();await openSocial('messages');};$('bflNavTrades').onclick=async()=>{await refresh();await openSocial('trades');};$('bflNavPlayers').onclick=async()=>{await refresh();await openSocial('players');};$('bflNavAdmin').onclick=()=>openPanel('admin');"""
new = """$('bflNavAccount').onclick=()=>$('bflCloudOpen')?.click();$('bflNavVersions').onclick=()=>window.BFL_OPEN_VERSION_JOURNAL?.();const openSocialSafely=async(tab)=>{try{await refresh();}catch(error){console.warn('Actualisation avant ouverture communautaire indisponible',error);}try{await openSocial(tab);}catch(error){console.error('Ouverture communautaire impossible',error);status('Impossible d’ouvrir cette rubrique. Réessaie dans un instant.');}};$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavPlayers').onclick=()=>openSocialSafely('players');$('bflNavAdmin').onclick=()=>openPanel('admin');"""

if old in html:
    html = html.replace(old, new, 1)
elif "const openSocialSafely=async(tab)=>" not in html:
    raise SystemExit("Navigation communautaire inconnue : arrêt sans modification.")

required = [
    "const openSocialSafely=async(tab)=>",
    "$('bflNavMessages').onclick=()=>openSocialSafely('messages')",
    "$('bflNavTrades').onclick=()=>openSocialSafely('trades')",
    "$('bflNavPlayers').onclick=()=>openSocialSafely('players')",
]
missing = [item for item in required if item not in html]
if missing:
    raise SystemExit("Vérification navigation échouée : " + ", ".join(missing))

if html != path.read_text(encoding="utf-8"):
    path.write_text(html, encoding="utf-8")
    print("PATCH_OK: navigation communautaire sécurisée.")
else:
    print("PATCH_OK: navigation communautaire déjà corrigée; aucune réécriture nécessaire.")

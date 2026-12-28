from pathlib import Path

path = Path("index.html")
html = path.read_text(encoding="utf-8")
old = """$('bflNavAccount').onclick=()=>$('bflCloudOpen')?.click();$('bflNavVersions').onclick=()=>window.BFL_OPEN_VERSION_JOURNAL?.();$('bflNavMessages').onclick=async()=>{await refresh();await openSocial('messages');};$('bflNavTrades').onclick=async()=>{await refresh();await openSocial('trades');};$('bflNavPlayers').onclick=async()=>{await refresh();await openSocial('players');};$('bflNavAdmin').onclick=()=>openPanel('admin');"""
new = """$('bflNavAccount').onclick=()=>$('bflCloudOpen')?.click();$('bflNavVersions').onclick=()=>window.BFL_OPEN_VERSION_JOURNAL?.();const openSocialSafely=async(tab)=>{try{await refresh();}catch(error){console.warn('Actualisation avant ouverture communautaire indisponible',error);}try{await openSocial(tab);}catch(error){console.error('Ouverture communautaire impossible',error);status('Impossible d’ouvrir cette rubrique. Réessaie dans un instant.');}};$('bflNavMessages').onclick=()=>openSocialSafely('messages');$('bflNavTrades').onclick=()=>openSocialSafely('trades');$('bflNavPlayers').onclick=()=>openSocialSafely('players');$('bflNavAdmin').onclick=()=>openPanel('admin');"""
if html.count(old) != 1:
    raise SystemExit(f"Bloc attendu une seule fois; trouvé {html.count(old)}. Aucun changement appliqué.")
html = html.replace(old, new, 1)
path.write_text(html, encoding="utf-8")
print("Correctif appliqué : ouverture des 3 rubriques indépendante d'une erreur de refresh.")

# Trigger staging workflow.

from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

old = """$('bflNavMessages').onclick=()=>openSocial('messages');$('bflNavTrades').onclick=()=>openSocial('trades');$('bflNavPlayers').onclick=()=>openSocial('players');"""
new = """$('bflNavMessages').onclick=async()=>{await refresh();await openSocial('messages');};$('bflNavTrades').onclick=async()=>{await refresh();await openSocial('trades');};$('bflNavPlayers').onclick=async()=>{await refresh();await openSocial('players');};"""
if old in s:
    s = s.replace(old, new, 1)
elif new not in s:
    raise SystemExit("Social navigation handlers not found exactly; no change made")

old = """$('bflNavMessages').disabled=!signed();$('bflNavTrades').disabled=!signed();$('bflNavPlayers').disabled=!signed();"""
new = """$('bflNavMessages').disabled=false;$('bflNavTrades').disabled=false;$('bflNavPlayers').disabled=false;"""
if old in s:
    s = s.replace(old, new, 1)
elif new not in s:
    raise SystemExit("Social navigation disabled-state logic not found exactly; no change made")

if s.count("await refresh();await openSocial('trades');") != 1:
    raise SystemExit("Could not verify trade click handler after patch")
if "$('bflNavTrades').disabled=false;" not in s:
    raise SystemExit("Could not verify trade button enabled state after patch")

p.write_text(s, encoding="utf-8")
print("PATCH_OK: community buttons always open; refresh auth state before entering; RLS and login checks remain intact")

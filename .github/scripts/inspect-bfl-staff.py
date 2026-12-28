from pathlib import Path
import re
s=Path("index.html").read_text(encoding="utf-8")
terms=["bflStaffOnlineList","renderStaffPresence","staff-line","user_roles","roleOptions","roleSelect","youtubeur","testeur","owner","admin"]
for term in terms:
 print("\\n=== "+term+" ===")
 hits=[m.start() for m in re.finditer(re.escape(term),s,re.I)]
 print("count",len(hits))
 for p in hits[:6]:
  print(s[max(0,p-500):min(len(s),p+1200)].replace("\\n"," ")[:1700])

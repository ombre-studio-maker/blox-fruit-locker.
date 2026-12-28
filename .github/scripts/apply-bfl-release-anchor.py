from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
old="versionBlock.id='bflReleaseSettings';"
new=""
if s.count(old)!=1: raise SystemExit(f"owner section id: expected 1, found {s.count(old)}")
s=s.replace(old,new,1)
old="<h4>Journal des versions et prochaine mise à jour</h4>"
new='<h4 id="bflReleaseSettings">Journal des versions et prochaine mise à jour</h4>'
if s.count(old)!=1: raise SystemExit(f"owner heading: expected 1, found {s.count(old)}")
s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")
print("PATCH_OK owner settings heading remains addressable after panel folding")

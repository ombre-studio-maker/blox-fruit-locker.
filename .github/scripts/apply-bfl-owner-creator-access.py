from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

replacements = [
    (
        "if(creatorTab)creatorTab.hidden=!['youtubeur','owner','admin'].includes(role);",
        "if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);",
        "creator tab visibility"
    ),
    (
        "if(role!=='youtubeur')throw new Error('Cet espace est réservé au rang YouTubeur.');",
        "if(!['youtubeur','owner'].includes(role))throw new Error('Cet espace est réservé aux YouTubeurs et à l’Owner.');",
        "creator panel owner access"
    ),
]

for old, new, label in replacements:
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence for {label}, found {count}")
    source = source.replace(old, new, 1)

path.write_text(source, encoding="utf-8")
print("Owner can access the YouTubeur panel; non-YouTubeur Admins do not get the creator tab.")

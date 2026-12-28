from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

def ensure(old, new, label):
    old_count = source.count(old)
    new_count = source.count(new)
    if old_count == 1 and new_count == 0:
        return source.replace(old, new, 1)
    if old_count == 0 and new_count == 1:
        return source
    raise SystemExit(
        f"Expected exactly one old or desired occurrence for {label}; "
        f"old={old_count}, desired={new_count}"
    )

source = ensure(
    "if(creatorTab)creatorTab.hidden=!['youtubeur','owner','admin'].includes(role);",
    "if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);",
    "creator tab visibility"
)
source = ensure(
    "if(role!=='youtubeur')throw new Error('Cet espace est réservé au rang YouTubeur.');",
    "if(!['youtubeur','owner'].includes(role))throw new Error('Cet espace est réservé aux YouTubeurs et à l’Owner.');",
    "creator panel owner access"
)

path.write_text(source, encoding="utf-8")
print("PATCH_OK: Owner and YouTubeur can access the creator panel; Admin-only access is not added.")

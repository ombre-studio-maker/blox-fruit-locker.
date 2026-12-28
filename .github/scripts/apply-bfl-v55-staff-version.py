from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

start = source.find("function bflApplyAudienceVersion(){")
end = source.find("function bflRefreshReleaseAccess(){", start)
if start < 0 or end < 0 or source.find("function bflApplyAudienceVersion(){", start + 1) >= 0:
    raise SystemExit("Expected exactly one audience-version function followed by bflRefreshReleaseAccess; no change made")

helper = """function bflApplyAudienceVersion(){
 const version='V5.6';
 const pageTitle='Blox Fruits Locker '+version;
 const sub=document.querySelector('.brand .sub');
 if(sub)sub.textContent='COLLECTION · SUIVI · ÉCHANGES · '+version;
 document.title=pageTitle;
 const ogTitle=document.querySelector('meta[property="og:title"]');
 if(ogTitle)ogTitle.setAttribute('content',pageTitle);
 const twitterTitle=document.querySelector('meta[name="twitter:title"]');
 if(twitterTitle)twitterTitle.setAttribute('content',pageTitle);
 window.BFL_AUDIENCE_VERSION=version;
}
"""
source = source[:start] + helper + source[end:]

old = "function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentRole==='admin');const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;}"
new = "function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentRole==='admin');const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(typeof bflApplyAudienceVersion==='function')bflApplyAudienceVersion();}"
if old in source:
    source = source.replace(old, new, 1)
elif new not in source:
    raise SystemExit("Could not safely update release access refresh function")

path.write_text(source, encoding="utf-8")
print("PATCH_OK: V5.6 version label is public for every visitor, independent of role.")

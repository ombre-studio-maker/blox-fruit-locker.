from pathlib import Path

path = Path("index.html")
source = path.read_text(encoding="utf-8")

helper = """function bflApplyAudienceVersion(){
   const role=String(currentRole||'').toLowerCase();
   const staff=!!currentSession&&['owner','admin','testeur','premium_tester','youtubeur'].includes(role);
   const version=staff?'V5.5':'V5.4';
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

if "function bflApplyAudienceVersion()" not in source:
    marker = "  function bflRefreshReleaseAccess(){"
    if source.count(marker) != 1:
        raise SystemExit("Expected exactly one bflRefreshReleaseAccess function; no change made")
    source = source.replace(marker, "  " + helper + marker, 1)

old_refresh = "function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentRole==='admin');const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;}"
new_refresh = "function bflRefreshReleaseAccess(){const staff=!!currentSession&&(currentRole==='owner'||currentRole==='admin');const menu=$id('bflReleaseStaffMenu');if(menu)menu.hidden=!staff;const clock=$id('bflCountdownSettingsButton');if(clock)clock.hidden=!staff;const gear=$id('bflVersionSettingsButton');if(gear)gear.hidden=!staff;if(typeof bflApplyAudienceVersion==='function')bflApplyAudienceVersion();}"
if old_refresh in source:
    source = source.replace(old_refresh, new_refresh, 1)
elif new_refresh not in source:
    raise SystemExit("Could not safely locate release access function; no change made")

marker = "   if(typeof bflRenderLiveCounters==='function')bflRenderLiveCounters();"
if "   if(typeof bflApplyAudienceVersion==='function')bflApplyAudienceVersion();\n" not in source:
    if source.count(marker) != 1:
        raise SystemExit("Expected exactly one settings render marker; no change made")
    source = source.replace(marker, "   if(typeof bflApplyAudienceVersion==='function')bflApplyAudienceVersion();\n" + marker, 1)

path.write_text(source, encoding="utf-8")
print("Applied staff-only V5.5 label; public/player label remains V5.4.")

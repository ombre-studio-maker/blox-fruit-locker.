from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")
style = """
<style id="bfl-v6-header-fold-style">
header.bfl-v6-header-collapsed .top{display:none!important}
#bflV6HeaderToggle{display:block;margin:0 auto 8px;padding:7px 12px;border:1px solid #53677f;border-radius:10px;background:#17283b;color:#edf4ff;font:700 12px/1.2 inherit;cursor:pointer}
#bflV6HeaderToggle:hover{border-color:#f3bd55}
@media(max-width:600px){#bflV6HeaderToggle{width:100%;max-width:220px}}
</style>
"""
if 'id="bfl-v6-header-fold-style"' not in s:
    if s.count("</head>") != 1:
        raise SystemExit("V6 header fold: closing head not found exactly once")
    s = s.replace("</head>", style + "\n</head>", 1)

script = r"""
<script id="bfl-v6-header-fold">
(function(){
  function install(){
    const header=document.querySelector('header');
    const top=header&&header.querySelector('.top');
    if(!header||!top||document.getElementById('bflV6HeaderToggle'))return;
    const button=document.createElement('button');
    button.id='bflV6HeaderToggle';
    button.type='button';
    button.setAttribute('aria-controls','bflSiteHeaderTop');
    button.setAttribute('aria-expanded','true');
    button.textContent='⌃ Réduire la partie supérieure';
    top.id=top.id||'bflSiteHeaderTop';
    const apply=collapsed=>{
      header.classList.toggle('bfl-v6-header-collapsed',collapsed);
      button.setAttribute('aria-expanded',String(!collapsed));
      button.textContent=collapsed?'⌄ Déplier la partie supérieure':'⌃ Réduire la partie supérieure';
    };
    button.addEventListener('click',()=>apply(!header.classList.contains('bfl-v6-header-collapsed')));
    header.insertBefore(button,top);
    apply(false);
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',install,{once:true});
  else install();
})();
</script>
"""
if 'id="bfl-v6-header-fold"' not in s:
    if s.count("</body>") != 1:
        raise SystemExit("V6 header fold: closing body not found exactly once")
    s = s.replace("</body>", script + "\n</body>", 1)

p.write_text(s,encoding="utf-8")
print("PATCH_OK: upper header can be collapsed and expanded; countdown remains outside .top")

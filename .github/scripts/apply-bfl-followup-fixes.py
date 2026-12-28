from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")
done = []

def rep(old, new, label):
    global s
    n = s.count(old)
    if n != 1:
        raise SystemExit(f"{label}: expected exactly one match, found {n}")
    s = s.replace(old, new, 1)
    done.append(label)

rep(
    '<meta property="og:title" content="Blox Fruits Locker v5.3">',
    '<meta property="og:title" content="Blox Fruits Locker v5.4">',
    "update Open Graph title to v5.4")
rep(
    '<meta name="twitter:title" content="Blox Fruits Locker v5.3">',
    '<meta name="twitter:title" content="Blox Fruits Locker v5.4">',
    "update Twitter title to v5.4")
rep(
    '<title>Blox Fruits Locker v5.3</title>',
    '<title>Blox Fruits Locker v5.4</title>',
    "update HTML title to v5.4")
rep(
    'COLLECTION · SUIVI · ÉCHANGES · v5.3',
    'COLLECTION · SUIVI · ÉCHANGES · v5.4',
    "update visible version label to v5.4")

rep(
"""const BFL_VERSION_NOTES=[
  {v:'v5.3',notes:[""",
"""const BFL_VERSION_NOTES=[
  {v:'v5.4',notes:['Ajout de l’éditeur Owner pour créer et modifier le journal des versions.','Ajout du compte à rebours public de la prochaine mise à jour.','La file Owner affiche le pseudonyme, le rôle et la date des demandes.']},
  {v:'v5.3',notes:[""",
    "add v5.4 to the default public version journal")

rep(
"""if(settings.site_version){const sub=document.querySelector('.brand .sub');if(sub)sub.textContent='COLLECTION · SUIVI · ÉCHANGES · '+String(settings.site_version);}""",
"""if(settings.site_version){const rawVersion=String(settings.site_version),versionMatch=rawVersion.match(/v\\s*\\d+(?:\\.\\d+)*/i),version=versionMatch?versionMatch[0].replace(/\\s+/g,''):rawVersion.trim(),pageTitle='Blox Fruits Locker '+version;const sub=document.querySelector('.brand .sub');if(sub)sub.textContent='COLLECTION · SUIVI · ÉCHANGES · '+version;document.title=pageTitle;const ogTitle=document.querySelector('meta[property="og:title"]');if(ogTitle)ogTitle.setAttribute('content',pageTitle);const twitterTitle=document.querySelector('meta[name="twitter:title"]');if(twitterTitle)twitterTitle.setAttribute('content',pageTitle);}""",
    "synchronize page and sharing titles with the published site version")

rep(
"""const journal=Array.isArray(settings.version_journal)?settings.version_journal.slice():[];""",
"""const journal=Array.isArray(settings.version_journal)&&settings.version_journal.length?settings.version_journal.map(entry=>({...entry,notes:Array.isArray(entry.notes)?entry.notes.slice():[]})):BFL_VERSION_NOTES.map(entry=>({...entry,notes:Array.isArray(entry.notes)?entry.notes.slice():[]}));""",
    "populate the Owner editor with the existing public version history")

rep(
"""const releaseDateInput=versionBlock.querySelector('#bflReleaseDate');releaseDateInput.value=new Date().toISOString().slice(0,10);const nextDate=versionBlock.querySelector('#bflNextUpdateDate');if(settings.next_update_at){const dt=new Date(settings.next_update_at);nextDate.value=new Date(dt.getTime()-dt.getTimezoneOffset()*60000).toISOString().slice(0,16);}versionBlock.querySelector('#bflCountdownEnabled').checked=settings.countdown_enabled!==false;""",
"""const releaseDateInput=versionBlock.querySelector('#bflReleaseDate');releaseDateInput.value=new Date().toISOString().slice(0,10);const releaseVersionInput=versionBlock.querySelector('#bflReleaseVersion');const defaultReleaseVersion=()=>{const match=String(settings.site_version||journal[0]?.v||'v5.4').match(/v\\s*\\d+(?:\\.\\d+)*/i);return match?match[0].replace(/\\s+/g,''):'v5.4';};releaseVersionInput.value=defaultReleaseVersion();const nextDate=versionBlock.querySelector('#bflNextUpdateDate');if(settings.next_update_at){const dt=new Date(settings.next_update_at);nextDate.value=new Date(dt.getTime()-dt.getTimezoneOffset()*60000).toISOString().slice(0,16);}const countdownEnabled=versionBlock.querySelector('#bflCountdownEnabled');countdownEnabled.checked=!!settings.next_update_at&&settings.countdown_enabled!==false;nextDate.addEventListener('input',()=>{if(nextDate.value)countdownEnabled.checked=true;});""",
    "prefill version number and make countdown activation follow its date")

rep(
"""versionBlock.querySelector('#bflReleaseNotes').value=(entry.notes||[]).join('\\\\n');""",
"""versionBlock.querySelector('#bflReleaseNotes').value=(entry.notes||[]).join('\\n');""",
    "restore real line breaks when editing version notes")

rep(
"""function clearReleaseForm(){editingVersion=null;versionBlock.querySelector('#bflReleaseVersion').value='';versionBlock.querySelector('#bflReleaseTitle').value='';releaseDateInput.value=new Date().toISOString().slice(0,10);versionBlock.querySelector('#bflReleaseNotes').value='';versionBlock.querySelector('#bflReleaseSave').textContent='Créer la version';}""",
"""function clearReleaseForm(){editingVersion=null;releaseVersionInput.value=defaultReleaseVersion();versionBlock.querySelector('#bflReleaseTitle').value='';releaseDateInput.value=new Date().toISOString().slice(0,10);versionBlock.querySelector('#bflReleaseNotes').value='';versionBlock.querySelector('#bflReleaseSave').textContent='Créer la version';}""",
    "keep the current version prefilled after each edit")

rep(
"""versionBlock.querySelector('#bflReleaseSave').onclick=async()=>{const v=versionBlock.querySelector('#bflReleaseVersion').value.trim(),title=versionBlock.querySelector('#bflReleaseTitle').value.trim(),published_at=releaseDateInput.value,notes=versionBlock.querySelector('#bflReleaseNotes').value.split('\\\\n').map(x=>x.trim()).filter(Boolean);if(!v||!title||!published_at){releaseFeedback.textContent='Renseigne le numéro, le nom et la date de publication.';return;}const entry={v,title,published_at,notes};const wasEditing=editingVersion;const previous=wasEditing===null?null:journal[wasEditing];if(wasEditing===null)journal.unshift(entry);else journal[wasEditing]=entry;const next={...settings,version_journal:journal.slice()};try{await bflQueueOwnerSettings(next,wasEditing===null?'Création d’une version du journal':'Modification d’une version du journal');settings=next;releaseFeedback.textContent='Version ajoutée à la file Owner. Elle sera visible après publication.';paintReleaseList();clearReleaseForm();await bflRefreshQueuePanel('owner',area);}catch(e){if(wasEditing===null)journal.shift();else journal[wasEditing]=previous;releaseFeedback.textContent='Impossible de mettre la version en attente : '+(e.message||e);}};""",
"""versionBlock.querySelector('#bflReleaseSave').onclick=async()=>{const v=releaseVersionInput.value.trim(),title=versionBlock.querySelector('#bflReleaseTitle').value.trim(),published_at=releaseDateInput.value,notes=versionBlock.querySelector('#bflReleaseNotes').value.split(/\\r?\\n/).map(x=>x.trim()).filter(Boolean);if(!v){releaseFeedback.textContent='Renseigne le numéro de version.';return;}const wasEditing=editingVersion,nextJournal=journal.map(entry=>({...entry,notes:Array.isArray(entry.notes)?entry.notes.slice():[]})),entry={v,title,published_at,notes};if(wasEditing===null)nextJournal.unshift(entry);else nextJournal[wasEditing]=entry;const next={...settings,version_journal:nextJournal},button=versionBlock.querySelector('#bflReleaseSave');button.disabled=true;try{const queueId=await bflQueueOwnerSettings(next,wasEditing===null?'Création de la version '+v+' dans le journal':'Modification de la version '+v+' dans le journal');journal.splice(0,journal.length,...nextJournal);settings=next;releaseFeedback.textContent='Demande #'+String(queueId).slice(0,8)+' enregistrée dans la file Owner. Elle sera visible après publication.';paintReleaseList();clearReleaseForm();await bflRefreshQueuePanel('owner',area);}catch(e){releaseFeedback.textContent='Impossible de mettre la version en attente : '+(e.message||e);}finally{button.disabled=false;}};""",
    "make version edits reliably enter the Owner approval queue")

rep(
"""versionBlock.querySelector('#bflCountdownSave').onclick=async()=>{const raw=nextDate.value,enabled=versionBlock.querySelector('#bflCountdownEnabled').checked;if(enabled&&!raw){releaseFeedback.textContent='Choisis une date et une heure ou désactive le compte à rebours.';return;}const next={...settings,next_update_at:raw?new Date(raw).toISOString():null,countdown_enabled:enabled};try{await bflQueueOwnerSettings(next,'Réglage du compte à rebours de la prochaine mise à jour');settings=next;releaseFeedback.textContent='Compte à rebours ajouté à la file Owner. Il sera visible après publication.';await bflRefreshQueuePanel('owner',area);}catch(e){releaseFeedback.textContent='Impossible de mettre le compte à rebours en attente : '+(e.message||e);}};""",
"""versionBlock.querySelector('#bflCountdownSave').onclick=async()=>{const raw=nextDate.value,enabled=countdownEnabled.checked;if(enabled&&!raw){releaseFeedback.textContent='Choisis une date et une heure, ou désactive le compte à rebours.';return;}let nextUpdateAt=null;if(raw){const timestamp=Date.parse(raw);if(!Number.isFinite(timestamp)){releaseFeedback.textContent='La date et l’heure saisies ne sont pas valides.';return;}nextUpdateAt=new Date(timestamp).toISOString();}const next={...settings,next_update_at:nextUpdateAt,countdown_enabled:enabled},button=versionBlock.querySelector('#bflCountdownSave');button.disabled=true;try{const queueId=await bflQueueOwnerSettings(next,'Réglage du compte à rebours de la prochaine mise à jour');settings=next;releaseFeedback.textContent='Demande #'+String(queueId).slice(0,8)+' enregistrée dans la file Owner. Le compte à rebours changera après publication.';await bflRefreshQueuePanel('owner',area);}catch(e){releaseFeedback.textContent='Impossible de mettre le compte à rebours en attente : '+(e.message||e);}finally{button.disabled=false;}};""",
    "make countdown changes reliably enter the Owner approval queue")

rep(
"""async function bflQueueOwnerSettings(settings,title){
  const payload={title,settings};
  const id=await bflQueueInsert('owner','settings_update','site_settings',title,payload,'site');
  return id;
 }""",
"""async function bflQueueOwnerSettings(settings,title){
  const payload={title,settings};
  const id=await bflQueueInsert('owner','settings_update','site_settings',title,payload,'site');
  const rows=await bflFetchQueue('owner');
  if(!rows.some(row=>row.id===id))throw new Error('La demande a été envoyée mais ne figure pas dans la file Owner.');
  return id;
 }""",
    "verify each Owner settings request is actually present in the pending queue")

old = " " + chr(36) + """{name==='Tiger'&&skin.name==='Werewolf'?'data-werewolf="1"':''} src=\"""" + chr(36) + """{skinVisual}\""""
new = " " + chr(36) + """{name==='Tiger'&&skin.name==='Werewolf'?'data-werewolf="1"':''} """ + chr(36) + """{name==='Gas'&&skin.name==='Hellfire'?'referrerpolicy="no-referrer"':''} src=\"""" + chr(36) + """{skinVisual}\""""
rep(old, new, "set no-referrer policy on the Hellfire skin image")

p.write_text(s, encoding="utf-8")
print("PATCH_OK", len(done), done)

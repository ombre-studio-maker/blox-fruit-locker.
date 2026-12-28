from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
done=[]

def rep(old,new,label):
    global s
    if old in s:
        s=s.replace(old,new,1)
        done.append(label)
    elif new in s:
        done.append(label+" (already applied)")
    else:
        raise SystemExit(label+": pattern not found")

rep(
"async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);",
"async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=!['youtubeur','owner'].includes(role);",
"preserve existing Owner and YouTubeur panel access"
)

rep(
"Programme partenaire YouTubeur</h3><p>Choisis une nouveauté à présenter, réalise une vidéo, puis envoie son lien. Après vérification par l’équipe, la récompense prévue pour la mission sera ajoutée à tes récompenses.",
"Programme partenaire YouTubeur</h3><p>Choisis une nouveauté à présenter, réalise une vidéo, puis envoie son lien. Après vérification par l’équipe, la mission validée et sa récompense prévue apparaîtront dans ton historique.",
"clarify that rewards are recorded in the mission history"
)

creator_fn = r"""
 async function creatorView(c){
  const isOwner=role==='owner',isStaff=['owner','admin'].includes(role),isCreator=role==='youtubeur'||isOwner;
  if(!isStaff&&!isCreator)throw new Error('Cet espace est réservé aux YouTubeurs et à l’équipe autorisée.');
  const userId=uid();if(!userId)throw new Error('Connecte-toi pour accéder aux missions.');
  const profileResult=isCreator?await sb.from('bfl_creator_profiles').select('channel_url,bio,featured_video_url').eq('user_id',userId).maybeSingle():{data:null,error:null};
  if(profileResult.error)throw profileResult.error;
  const [missionResult,submissionResult]=await Promise.all([
   sb.from('bfl_creator_missions').select('id,title,description,requirements,reward_title,reward_description,due_at,is_active,created_at').order('created_at',{ascending:false}).limit(100),
   sb.from('bfl_creator_mission_submissions').select('id,mission_id,creator_id,video_url,notes,status,review_note,submitted_at,reviewed_at,mission:bfl_creator_missions(title,reward_title,reward_description)').order('submitted_at',{ascending:false}).limit(200)
  ]);
  if(missionResult.error)throw missionResult.error;
  if(submissionResult.error)throw submissionResult.error;
  const missions=missionResult.data||[],allSubmissions=submissionResult.data||[];
  const submissions=isStaff?allSubmissions:allSubmissions.filter(x=>x.creator_id===userId);
  const profile=profileResult.data||{channel_url:'',bio:'',featured_video_url:''};
  const approved=submissions.filter(x=>x.status==='approved'),pending=submissions.filter(x=>x.status==='pending');
  const dateLabel=v=>v?new Date(v).toLocaleString('fr-FR'):'Aucune date limite';
  const statusLabel=v=>v==='approved'?'Validée':v==='rejected'?'À corriger':'En attente';
  const safeUrl=v=>{try{const u=new URL(v);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be');}catch(e){return false;}};
  let html='<h3>Programme partenaire YouTubeur</h3><p>Choisis une nouveauté à présenter, réalise une vidéo, puis envoie son lien. Après vérification par l’équipe, la mission validée et sa récompense prévue apparaîtront dans ton historique.</p>'+
   '<div class="bfl-social-grid"><div class="bfl-social-row"><strong>'+missions.filter(x=>x.is_active).length+'</strong><div class="bfl-social-muted">Missions disponibles</div></div><div class="bfl-social-row"><strong>'+pending.length+'</strong><div class="bfl-social-muted">En attente</div></div><div class="bfl-social-row"><strong>'+approved.length+'</strong><div class="bfl-social-muted">Missions validées</div></div></div>';
  if(isCreator)html+='<section class="bfl-owner-block"><h4>Mon profil partenaire</h4><label>Chaîne YouTube</label><input id="bflCreatorChannel" type="url" maxlength="300" placeholder="https://www.youtube.com/@MaChaine" value="'+esc(profile.channel_url)+'"><label>Présentation de ma chaîne</label><textarea id="bflCreatorBio" maxlength="500" rows="3" placeholder="Présente ta chaîne…">'+esc(profile.bio)+'</textarea><label>Vidéo mise en avant</label><input id="bflCreatorFeatured" type="url" maxlength="300" placeholder="https://youtu.be/…" value="'+esc(profile.featured_video_url)+'"><button class="primary" id="bflCreatorSave">Enregistrer mon profil</button><p id="bflCreatorProfileStatus" class="bfl-social-muted" aria-live="polite"></p></section>';
  if(isStaff)html+='<section class="bfl-owner-block"><h4>Créer une mission de présentation</h4><label>Titre de la nouveauté</label><input id="bflMissionTitle" maxlength="120" placeholder="Ex. Présenter la nouvelle collection"><label>Description</label><textarea id="bflMissionDescription" maxlength="2000" rows="3" placeholder="Explique ce qui vient de sortir…"></textarea><label>Éléments obligatoires à présenter</label><textarea id="bflMissionRequirements" maxlength="2000" rows="3" placeholder="Liste les points à montrer dans la vidéo…"></textarea><label>Récompense prévue</label><input id="bflMissionReward" maxlength="120" placeholder="Ex. Badge Créateur partenaire"><label>Détails de la récompense</label><textarea id="bflMissionRewardDetails" maxlength="1000" rows="2" placeholder="Décris la récompense…"></textarea><label>Date limite (facultative)</label><input id="bflMissionDue" type="datetime-local"><button class="primary" id="bflMissionCreate">Publier la mission</button><p id="bflMissionCreateStatus" class="bfl-social-muted" aria-live="polite"></p></section><section class="bfl-owner-block"><h4>Gestion des missions</h4><div id="bflMissionManager"></div></section><section class="bfl-owner-block"><h4>Vidéos envoyées à vérifier</h4><div id="bflMissionReviews"></div></section>';
  if(isCreator)html+='<section class="bfl-owner-block"><h4>Mes missions</h4><div id="bflMissionList"></div></section><section class="bfl-owner-block"><h4>Mes récompenses</h4><div id="bflMissionRewards"></div></section><section class="bfl-owner-block"><h4>Historique de mes présentations</h4><div id="bflMissionHistory"></div></section>';
  c.innerHTML=html;
  if(isCreator){
   $('bflCreatorSave').onclick=async()=>{const b=$('bflCreatorSave'),channel_url=$('bflCreatorChannel').value.trim(),bio=$('bflCreatorBio').value.trim(),featured_video_url=$('bflCreatorFeatured').value.trim(),f=$('bflCreatorProfileStatus');if(channel_url&&!safeUrl(channel_url)){f.textContent='Entre une adresse de chaîne YouTube valide en HTTPS.';return;}if(featured_video_url&&!safeUrl(featured_video_url)){f.textContent='Entre un lien YouTube valide en HTTPS.';return;}b.disabled=true;const {error}=await sb.from('bfl_creator_profiles').upsert({user_id:userId,channel_url,bio,featured_video_url,updated_at:new Date().toISOString()},{onConflict:'user_id'});b.disabled=false;f.textContent=error?'Enregistrement impossible : '+error.message:'Profil partenaire enregistré.';};
   const host=$('bflMissionList'),active=missions.filter(x=>x.is_active);
   host.innerHTML=active.length?active.map(m=>{const sub=submissions.find(x=>x.mission_id===m.id),form=!sub||sub.status==='rejected'?'<label>Lien de ta vidéo YouTube</label><input type="url" id="bflMissionUrl_'+m.id+'" maxlength="500" placeholder="https://youtu.be/…"><label>Message à l’équipe (facultatif)</label><textarea id="bflMissionNotes_'+m.id+'" maxlength="2000" rows="2" placeholder="Présente brièvement ta vidéo…"></textarea><button class="primary" data-mission-submit="'+m.id+'">'+(sub?'Renvoyer ma présentation':'Envoyer ma présentation')+'</button>':'<p class="bfl-social-muted">Vidéo envoyée : <a href="'+esc(sub.video_url)+'" target="_blank" rel="noopener noreferrer">Voir la vidéo</a></p>';return '<article class="bfl-social-row"><strong>'+esc(m.title)+'</strong><p>'+esc(m.description||'')+'</p><p><strong>À présenter :</strong> '+esc(m.requirements||'Voir la description de la mission.')+'</p><p><strong>Récompense prévue :</strong> '+esc(m.reward_title)+'</p><p>'+esc(m.reward_description||'')+'</p><p class="bfl-social-muted">'+(m.due_at?'Date limite : '+dateLabel(m.due_at):'Sans date limite')+' · '+(sub?statusLabel(sub.status):'À réaliser')+'</p>'+form+'</article>';}).join(''):'<p class="bfl-social-muted">Aucune mission disponible pour le moment.</p>';
   host.querySelectorAll('[data-mission-submit]').forEach(b=>b.onclick=async()=>{const id=b.dataset.missionSubmit,url=$('bflMissionUrl_'+id).value.trim(),notes=$('bflMissionNotes_'+id).value.trim();if(!safeUrl(url)){status('Ajoute un lien de vidéo YouTube valide en HTTPS.');return;}b.disabled=true;const old=submissions.find(x=>x.mission_id===id&&x.status==='rejected');const result=old?await sb.from('bfl_creator_mission_submissions').update({video_url:url,notes,status:'pending',review_note:'',reviewed_by:null,reviewed_at:null}).eq('id',old.id).eq('creator_id',userId):await sb.from('bfl_creator_mission_submissions').insert({mission_id:id,creator_id:userId,video_url:url,notes,status:'pending'});if(result.error){b.disabled=false;status('Envoi impossible : '+result.error.message);return;}await creatorView(c);});
   $('bflMissionRewards').innerHTML=approved.length?approved.map(x=>'<article class="bfl-social-row"><strong>Récompense : '+esc(x.mission?.reward_title||'Mission validée')+'</strong><p>'+esc(x.mission?.reward_description||'')+'</p><div class="bfl-social-muted">'+esc(x.mission?.title||'Mission')+' · '+dateLabel(x.reviewed_at)+'</div></article>').join(''):'<p class="bfl-social-muted">Tes récompenses apparaîtront ici après validation de tes vidéos.</p>';
   $('bflMissionHistory').innerHTML=submissions.length?submissions.map(x=>'<article class="bfl-social-row"><strong>'+esc(x.mission?.title||'Mission')+'</strong><p>'+statusLabel(x.status)+' · '+dateLabel(x.submitted_at)+'</p>'+(x.review_note?'<p>Retour de l’équipe : '+esc(x.review_note)+'</p>':'')+'<a href="'+esc(x.video_url)+'" target="_blank" rel="noopener noreferrer">Voir ma vidéo</a></article>').join(''):'<p class="bfl-social-muted">Aucune présentation envoyée.</p>';
  }
  if(isStaff){
   $('bflMissionCreate').onclick=async()=>{const b=$('bflMissionCreate'),title=$('bflMissionTitle').value.trim(),description=$('bflMissionDescription').value.trim(),requirements=$('bflMissionRequirements').value.trim(),reward_title=$('bflMissionReward').value.trim(),reward_description=$('bflMissionRewardDetails').value.trim(),due=$('bflMissionDue').value,f=$('bflMissionCreateStatus');if(title.length<3||reward_title.length<2){f.textContent='Ajoute un titre de mission et une récompense.';return;}b.disabled=true;const {error}=await sb.from('bfl_creator_missions').insert({title,description,requirements,reward_title,reward_description,due_at:due?new Date(due).toISOString():null,is_active:true,created_by:userId});b.disabled=false;if(error){f.textContent='Création impossible : '+error.message;return;}await creatorView(c);};
   const manager=$('bflMissionManager');manager.innerHTML=missions.length?missions.map(m=>'<article class="bfl-social-row"><strong>'+esc(m.title)+'</strong><p>'+esc(m.reward_title)+' · '+(m.is_active?'Mission ouverte':'Mission fermée')+'</p><button type="button" data-mission-toggle="'+m.id+'" data-active="'+String(m.is_active)+'">'+(m.is_active?'Fermer la mission':'Réouvrir la mission')+'</button></article>').join(''):'<p class="bfl-social-muted">Aucune mission créée.</p>';
   manager.querySelectorAll('[data-mission-toggle]').forEach(b=>b.onclick=async()=>{b.disabled=true;const {error}=await sb.from('bfl_creator_missions').update({is_active:b.dataset.active!=='true',updated_at:new Date().toISOString()}).eq('id',b.dataset.missionToggle);if(error){status('Modification impossible : '+error.message);b.disabled=false;return;}await creatorView(c);});
   const reviews=$('bflMissionReviews'),waiting=allSubmissions.filter(x=>x.status==='pending');reviews.innerHTML=waiting.length?waiting.map(x=>'<article class="bfl-social-row"><strong>'+esc(x.mission?.title||'Mission')+'</strong><p>Créateur : '+esc(x.creator_id)+'</p><p><a href="'+esc(x.video_url)+'" target="_blank" rel="noopener noreferrer">Voir la vidéo envoyée</a></p><p>'+esc(x.notes||'')+'</p><label>Commentaire de validation</label><textarea id="bflMissionReviewNote_'+x.id+'" maxlength="1000" rows="2" placeholder="Retour à transmettre au créateur…"></textarea><button type="button" data-review-id="'+x.id+'" data-review-status="approved">Valider et attribuer la récompense</button> <button type="button" data-review-id="'+x.id+'" data-review-status="rejected">Demander une correction</button></article>').join(''):'<p class="bfl-social-muted">Aucune vidéo en attente de vérification.</p>';
   reviews.querySelectorAll('[data-review-id]').forEach(b=>b.onclick=async()=>{const id=b.dataset.reviewId,next=b.dataset.reviewStatus,review_note=$('bflMissionReviewNote_'+id).value.trim();b.disabled=true;const {error}=await sb.from('bfl_creator_mission_submissions').update({status:next,review_note,reviewed_by:userId,reviewed_at:new Date().toISOString()}).eq('id',id);if(error){b.disabled=false;status('Validation impossible : '+error.message);return;}await creatorView(c);});
  }
 }
"""
marker="\n async function profileView(c){"
if "Programme partenaire YouTubeur" not in s:
    if marker not in s: raise SystemExit("profileView insertion point not found")
    s=s.replace(marker,"\n"+creator_fn+marker,1)
    done.append("add mission and reward creator dashboard")
else:
    done.append("mission dashboard already present")

p.write_text(s,encoding="utf-8")
print("PATCH_OK",done)

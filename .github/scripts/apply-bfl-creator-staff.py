from pathlib import Path
p=Path("index.html")
s=p.read_text(encoding="utf-8")
done=[]
def rep(old,new,label):
    global s
    n=s.count(old)
    if n!=1: raise SystemExit(f"{label}: expected exactly one match, found {n}")
    s=s.replace(old,new,1); done.append(label)

rep("function staffEntries(){const all=staffChannel?.presenceState?.()||{};const seen=new Map();Object.values(all).flat().forEach(x=>{if(x&&x.user_id&&['admin','owner'].includes(x.role))seen.set(x.user_id,x)});return [...seen.values()];}","function staffEntries(){const all=staffChannel?.presenceState?.()||{};const seen=new Map();Object.values(all).flat().forEach(x=>{if(x&&x.user_id&&['admin','owner','testeur','youtubeur'].includes(x.role))seen.set(x.user_id,x)});return [...seen.values()];}","include all staff roles in presence")
rep("async function loadStaffDirectory(){const box=$('bflStaffOnlineList');if(!box)return;if(!signed()){staffDirectory=[];staffDirectoryError='Connecte-toi pour consulter le staff.';renderStaffPresence();return;}box.innerHTML='<p>Chargement du staff…</p>';const {data,error}=await sb.functions.invoke('bfl-staff-directory',{body:{}});if(error||!Array.isArray(data?.staff)){staffDirectoryError='Annuaire indisponible : '+(error?.message||'réponse invalide');staffDirectory=[];}else{staffDirectoryError='';staffDirectory=data.staff.filter(x=>x&&typeof x.username==='string'&&['admin','owner'].includes(x.role));}renderStaffPresence();}","async function loadStaffDirectory(){const box=$('bflStaffOnlineList');if(!box)return;if(!signed()){staffDirectory=[];staffDirectoryError='Connecte-toi pour consulter le staff.';renderStaffPresence();return;}box.innerHTML='<p>Chargement du staff…</p>';const {data,error}=await sb.functions.invoke('bfl-staff-directory',{body:{}});if(error||!Array.isArray(data?.staff)){staffDirectoryError='Annuaire indisponible : '+(error?.message||'réponse invalide');staffDirectory=[];}else{staffDirectoryError='';staffDirectory=data.staff.filter(x=>x&&typeof x.username==='string'&&['admin','owner','testeur','youtubeur'].includes(x.role));}renderStaffPresence();}","include all staff roles in directory")
rep("x.role==='owner'?'Owner':'Admin'","({owner:'Owner',admin:'Admin',testeur:'Testeur',youtubeur:'YouTubeur'})[x.role]||'Staff'","show correct staff role labels")
rep("!['admin','owner'].includes(role)","!['admin','owner','testeur','youtubeur'].includes(role)","track tester and YouTuber presence")
rep("let username=role==='owner'?'Owner':'Admin';","let username=({owner:'Owner',admin:'Admin',testeur:'Testeur',youtubeur:'YouTubeur'})[role]||'Staff';","set correct presence names")
rep('<button data-tab="profile">Mon profil</button>','<button data-tab="profile">Mon profil</button><button data-tab="creator" id="bflSocialCreatorTab" hidden>🎬 Espace YouTubeur</button>',"add YouTubeur creator tab")
rep("async function openSocial(tab){createModal();if(!signed())","async function openSocial(tab){createModal();const creatorTab=$('bflSocialCreatorTab');if(creatorTab)creatorTab.hidden=role!=='youtubeur';if(!signed())","limit creator tab to YouTubeur")
rep("if(tab==='profile')await profileView(c);else if(tab==='players')playersView(c);","if(tab==='profile')await profileView(c);else if(tab==='creator')await creatorView(c);else if(tab==='players')playersView(c);","route creator tab")

creator_fn = r""" async function creatorView(c){
  if(role!=='youtubeur')throw new Error('Cet espace est réservé au rang YouTubeur.');
  const userId=uid();
  const results=await Promise.all([
   sb.from('bfl_creator_profiles').select('channel_url,bio,featured_video_url').eq('user_id',userId).maybeSingle(),
   sb.from('bfl_creator_posts').select('id,post_type,title,body,url,status,created_at').eq('user_id',userId).order('created_at',{ascending:false}).limit(50)
  ]);
  const profileResult=results[0],postsResult=results[1];
  if(profileResult.error)throw profileResult.error;
  if(postsResult.error)throw postsResult.error;
  const p=profileResult.data||{channel_url:'',bio:'',featured_video_url:''};
  const rows=postsResult.data||[];
  const videos=rows.filter(x=>x.post_type==='video'&&x.status==='published').length;
  const announcements=rows.filter(x=>x.post_type==='announcement'&&x.status==='published').length;
  const suggestions=rows.filter(x=>x.post_type==='suggestion'&&x.status==='pending').length;
  c.innerHTML='<h3>🎬 Espace YouTubeur</h3><p>Présente ta chaîne, partage tes vidéos Blox Fruits et envoie tes suggestions à l’équipe. Les annonces et vidéos publiées sont visibles dans ton profil créateur.</p>'+
   '<div class="bfl-social-grid"><div class="bfl-social-row"><div><strong>'+videos+'</strong><div class="bfl-social-muted">Vidéos publiées</div></div></div><div class="bfl-social-row"><div><strong>'+announcements+'</strong><div class="bfl-social-muted">Annonces publiées</div></div></div><div class="bfl-social-row"><div><strong>'+suggestions+'</strong><div class="bfl-social-muted">Suggestions en attente</div></div></div></div>'+
   '<section class="bfl-owner-block"><h4>Mon profil créateur</h4><label>Adresse de ta chaîne YouTube</label><input id="bflCreatorChannel" type="url" maxlength="300" placeholder="https://www.youtube.com/@MaChaine" value="'+esc(p.channel_url)+'"><label>Présentation (500 caractères maximum)</label><textarea id="bflCreatorBio" maxlength="500" rows="3" placeholder="Présente ta chaîne et ton contenu…">'+esc(p.bio)+'</textarea><label>Vidéo mise en avant (lien YouTube)</label><input id="bflCreatorFeatured" type="url" maxlength="300" placeholder="https://youtu.be/…" value="'+esc(p.featured_video_url)+'"><button class="primary" id="bflCreatorSave">Enregistrer mon profil créateur</button><div id="bflCreatorProfileStatus" class="bfl-social-muted" aria-live="polite"></div></section>'+
   '<section class="bfl-owner-block"><h4>Publier un contenu</h4><label>Type de publication</label><select id="bflCreatorType"><option value="video">Vidéo YouTube</option><option value="announcement">Annonce</option><option value="suggestion">Suggestion à l’équipe</option></select><label>Titre</label><input id="bflCreatorTitle" maxlength="120" placeholder="Titre de la publication"><label>Description / message</label><textarea id="bflCreatorBody" maxlength="2000" rows="4" placeholder="Présente ta vidéo, ton annonce ou ton idée…"></textarea><label>Lien YouTube (obligatoire pour une vidéo)</label><input id="bflCreatorUrl" type="url" maxlength="500" placeholder="https://youtu.be/…"><button class="primary" id="bflCreatorPublish">Publier</button><div id="bflCreatorPostStatus" class="bfl-social-muted" aria-live="polite"></div></section>'+
   '<section class="bfl-owner-block"><h4>Mes publications</h4><div id="bflCreatorPosts"></div></section>';
  const isYoutubeUrl=value=>{if(!value)return true;try{const u=new URL(value);return u.protocol==='https:'&&(u.hostname==='youtube.com'||u.hostname.endsWith('.youtube.com')||u.hostname==='youtu.be');}catch(e){return false;}};
  $('bflCreatorSave').onclick=async()=>{const button=$('bflCreatorSave'),channel_url=$('bflCreatorChannel').value.trim(),bio=$('bflCreatorBio').value.trim(),featured_video_url=$('bflCreatorFeatured').value.trim(),feedback=$('bflCreatorProfileStatus');if(channel_url&&!isYoutubeUrl(channel_url)){feedback.textContent='Le lien de chaîne doit être une adresse YouTube HTTPS valide.';return;}if(featured_video_url&&!isYoutubeUrl(featured_video_url)){feedback.textContent='La vidéo mise en avant doit être un lien YouTube HTTPS valide.';return;}button.disabled=true;const {error}=await sb.from('bfl_creator_profiles').upsert({user_id:userId,channel_url,bio,featured_video_url,updated_at:new Date().toISOString()},{onConflict:'user_id'});button.disabled=false;feedback.textContent=error?'Enregistrement impossible : '+error.message:'Profil créateur enregistré.';};
  $('bflCreatorPublish').onclick=async()=>{const button=$('bflCreatorPublish'),post_type=$('bflCreatorType').value,title=$('bflCreatorTitle').value.trim(),body=$('bflCreatorBody').value.trim(),url=$('bflCreatorUrl').value.trim(),feedback=$('bflCreatorPostStatus');if(!title){feedback.textContent='Ajoute un titre.';return;}if(post_type==='video'&&!url){feedback.textContent='Ajoute le lien de ta vidéo YouTube.';return;}if(url&&!isYoutubeUrl(url)){feedback.textContent='Utilise un lien YouTube HTTPS valide.';return;}if((post_type==='announcement'||post_type==='suggestion')&&!body){feedback.textContent='Ajoute une description ou un message.';return;}button.disabled=true;const statusValue=post_type==='suggestion'?'pending':'published';const {error}=await sb.from('bfl_creator_posts').insert({user_id:userId,post_type,title,body,url,status:statusValue});button.disabled=false;if(error){feedback.textContent='Publication impossible : '+error.message;return;}feedback.textContent=post_type==='suggestion'?'Suggestion envoyée à l’équipe.':'Publication mise en ligne.';await creatorView(c);};
  const host=$('bflCreatorPosts');
  if(!rows.length){host.innerHTML='<p class="bfl-social-muted">Tu n’as encore rien publié.</p>';return;}
  const labels={video:'Vidéo',announcement:'Annonce',suggestion:'Suggestion'};
  host.innerHTML=rows.map(row=>'<article class="bfl-social-row"><div><strong>'+esc(row.title)+'</strong><div class="bfl-social-muted">'+labels[row.post_type]+' · '+(row.status==='published'?'Publié':row.status==='pending'?'En attente':'Refusé')+' · '+new Date(row.created_at).toLocaleString('fr-FR')+'</div><p>'+esc(row.body||'')+'</p>'+(row.url&&String(row.url).startsWith('https://')?'<a href="'+esc(row.url)+'" target="_blank" rel="noopener noreferrer">Ouvrir le lien</a>':'')+'</div><button type="button" data-creator-delete="'+esc(row.id)+'">Supprimer</button></article>').join('');
  host.querySelectorAll('[data-creator-delete]').forEach(button=>button.onclick=async()=>{button.disabled=true;const {error}=await sb.from('bfl_creator_posts').delete().eq('id',button.dataset.creatorDelete).eq('user_id',userId);if(error){status('Suppression impossible : '+error.message);button.disabled=false;return;}await creatorView(c);});
 }

"""
rep(" async function profileView(c){",creator_fn+" async function profileView(c){","add YouTubeur profile, posts and suggestions dashboard")

css = """
<style id="bfl-creator-styles">
.staff-line{padding:10px 12px;border:1px solid #2a3c52;border-radius:10px;margin:7px 0;background:#111d2b}
.staff-line strong{display:block;margin-bottom:3px}
.bfl-social-panel .bfl-owner-block{margin:14px 0}
.bfl-social-panel .bfl-owner-block h4{margin:0 0 8px;color:#f3bd55}
.bfl-social-panel .bfl-owner-block label{display:block;margin:9px 0 4px;color:#b9c9dc;font-size:12px}
.bfl-social-panel .bfl-owner-block input,.bfl-social-panel .bfl-owner-block textarea,.bfl-social-panel .bfl-owner-block select{width:100%;box-sizing:border-box;background:#0a121d;color:#edf4ff;border:1px solid #34465d;border-radius:9px;padding:10px;font:inherit}
</style>
"""
rep("</body></html>",css+"</body></html>","add creator dashboard styling")

p.write_text(s,encoding="utf-8")
print("PATCH_OK",len(done),done)

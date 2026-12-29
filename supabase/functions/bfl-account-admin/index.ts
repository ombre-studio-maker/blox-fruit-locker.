import { withSupabase } from "npm:@supabase/server@1";

const corsHeaders = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Headers": "authorization, apikey, content-type, x-client-info",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
};

function json(body: unknown, status = 200) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { ...corsHeaders, "Content-Type": "application/json" },
  });
}

const securedHandler = withSupabase({ auth: "user" }, async (req, ctx) => {
  if (req.method !== "POST") return json({ error: "Méthode non autorisée." }, 405);
  const callerId = ctx.userClaims?.sub ?? ctx.userClaims?.id;
  if (!callerId) return json({ error: "Connexion requise." }, 401);

  const admin = ctx.supabaseAdmin;
  const { data: callerRole, error: roleError } = await admin
    .from("user_roles").select("role").eq("user_id", callerId).maybeSingle();
  if (roleError) return json({ error: "Vérification du rang impossible." }, 500);
  const isPermanentOwner = callerRole?.role === "owner";
  const { data: temporaryOwnerAccess, error: temporaryAccessError } = await admin
    .from("bfl_temporary_panel_access").select("id").eq("user_id", callerId)
    .eq("panel", "owner").is("revoked_at", null)
    .gt("expires_at", new Date().toISOString()).maybeSingle();
  if (temporaryAccessError) return json({ error: "Vérification de l'accès temporaire impossible." }, 500);
  const hasTemporaryOwnerAccess = !!temporaryOwnerAccess;
  if (!isPermanentOwner && !hasTemporaryOwnerAccess) return json({ error: "Owner uniquement." }, 403);

  const { data: callerArchive } = await admin
    .from("bfl_account_archives").select("id").eq("user_id", callerId).eq("status", "archived").maybeSingle();
  if (callerArchive) return json({ error: "Compte Owner suspendu." }, 403);

  let payload: Record<string, unknown>;
  try { payload = await req.json(); } catch { return json({ error: "Corps JSON invalide." }, 400); }
  const action = String(payload.action ?? "");

  if (action === "archive") {
    const targetId = String(payload.user_id ?? "");
    const reason = String(payload.reason ?? "").trim().slice(0, 1000);
    if (!/^[0-9a-f-]{36}$/i.test(targetId)) return json({ error: "Identifiant de compte invalide." }, 400);
    if (targetId === callerId) return json({ error: "L'Owner ne peut pas supprimer son propre compte depuis ce panel." }, 400);

    const [{ data: targetResult, error: userError }, { data: roleRow }, { data: profile }, { data: save }] = await Promise.all([
      admin.auth.admin.getUserById(targetId),
      admin.from("user_roles").select("role").eq("user_id", targetId).maybeSingle(),
      admin.from("bfl_player_profiles").select("*").eq("user_id", targetId).maybeSingle(),
      admin.from("locker_saves").select("save_data").eq("user_id", targetId).maybeSingle(),
    ]);
    if (userError || !targetResult?.user) return json({ error: "Compte introuvable." }, 404);
    if (roleRow?.role === "owner") return json({ error: "Le compte Owner est protégé." }, 403);

    const { data: existing } = await admin.from("bfl_account_archives")
      .select("id").eq("user_id", targetId).eq("status", "archived").maybeSingle();
    if (existing) return json({ error: "Ce compte est déjà dans la corbeille." }, 409);

    const target = targetResult.user;
    const { data: archive, error: archiveError } = await admin.from("bfl_account_archives").insert({
      user_id: targetId,
      email: target.email ?? null,
      username: profile?.username ?? null,
      role: roleRow?.role ?? "player",
      auth_snapshot: { email: target.email ?? null, user_metadata: target.user_metadata ?? {}, app_metadata: target.app_metadata ?? {} },
      profile_snapshot: profile ?? {},
      save_data: save?.save_data ?? {},
      deletion_reason: reason,
      deleted_by: callerId,
      expires_at: new Date(Date.now() + 60 * 24 * 60 * 60 * 1000).toISOString(),
      status: "archived",
    }).select("id,expires_at").single();
    if (archiveError || !archive) return json({ error: archiveError?.message ?? "Archivage impossible." }, 500);

    const { error: banError } = await admin.auth.admin.updateUserById(targetId, { ban_duration: "0s" });
    if (banError) {
      await admin.from("bfl_account_archives").delete().eq("id", archive.id);
      return json({ error: "Archivage enregistré mais l’autorisation de connexion limitée n’a pas pu être préparée : " + banError.message }, 500);
    }

    await admin.from("locker_audit_log").insert({
      actor_id: callerId, actor_role: "owner", action: "account_archived", entity_type: "user", entity_id: targetId,
      details: { reason, archive_id: archive.id, expires_at: archive.expires_at },
    });
    return json({ ok: true, archive_id: archive.id, expires_at: archive.expires_at, login_allowed: true, restricted_mode: true });
  }

  if (action === "restore") {
    const archiveId = String(payload.archive_id ?? "");
    if (!/^[0-9a-f-]{36}$/i.test(archiveId)) return json({ error: "Archive invalide." }, 400);
    const { data: archive, error: archiveReadError } = await admin.from("bfl_account_archives")
      .select("*").eq("id", archiveId).eq("status", "archived").maybeSingle();
    if (archiveReadError) return json({ error: "Lecture de l'archive impossible : " + archiveReadError.message }, 500);
    if (!archive) return json({ error: "Archive introuvable ou déjà traitée." }, 404);
    if (new Date(archive.expires_at).getTime() <= Date.now()) return json({ error: "Le délai de 60 jours est dépassé. La restauration n'est plus disponible." }, 410);

    const { data: targetResult, error: userError } = await admin.auth.admin.getUserById(archive.user_id);
    if (userError || !targetResult?.user) return json({ error: "Le compte Auth n'existe plus et ne peut pas être restauré automatiquement." }, 404);

    // Restore every database snapshot and check each result before changing the account's ban state.
    if (archive.profile_snapshot && Object.keys(archive.profile_snapshot).length) {
      const profile = { ...archive.profile_snapshot, user_id: archive.user_id };
      delete (profile as Record<string, unknown>).created_at;
      const { error: profileError } = await admin.from("bfl_player_profiles")
        .upsert(profile, { onConflict: "user_id" });
      if (profileError) return json({ error: "Restauration du profil impossible : " + profileError.message }, 500);
    }

    const { error: roleRestoreError } = await admin.from("user_roles")
      .upsert({ user_id: archive.user_id, role: archive.role || "player" }, { onConflict: "user_id" });
    if (roleRestoreError) return json({ error: "Restauration du rang impossible : " + roleRestoreError.message }, 500);

    const { error: saveRestoreError } = await admin.from("locker_saves")
      .upsert({ user_id: archive.user_id, save_data: archive.save_data ?? {}, updated_at: new Date().toISOString() }, { onConflict: "user_id" });
    if (saveRestoreError) return json({ error: "Restauration de la sauvegarde impossible : " + saveRestoreError.message }, 500);

    // Mark the archive as restored only after all snapshots are safely written.
    const restoredAt = new Date().toISOString();
    const { data: markedArchive, error: markError } = await admin.from("bfl_account_archives")
      .update({ status: "restored", restored_at: restoredAt })
      .eq("id", archive.id).eq("status", "archived")
      .select("id").maybeSingle();
    if (markError || !markedArchive) {
      return json({ error: "Les données ont été préparées, mais la validation de l'archive a échoué. Le compte reste suspendu; réessaie la restauration. " + (markError?.message ?? "") }, 500);
    }

    const { error: unbanError } = await admin.auth.admin.updateUserById(archive.user_id, { ban_duration: "0s" });
    if (unbanError) {
      const { error: revertError } = await admin.from("bfl_account_archives")
        .update({ status: "archived", restored_at: null })
        .eq("id", archive.id).eq("status", "restored");
      return json({
        error: "Impossible de réactiver le compte : " + unbanError.message +
          (revertError ? " La remise en état de l'archive a également échoué : " + revertError.message : "")
      }, 500);
    }

    const { error: auditError } = await admin.from("locker_audit_log").insert({
      actor_id: callerId, actor_role: "owner", action: "account_restored", entity_type: "user", entity_id: archive.user_id,
      details: { archive_id: archive.id },
    });
    return json({
      ok: true,
      user_id: archive.user_id,
      audit_warning: auditError ? "Compte restauré, mais l'entrée du journal d'audit n'a pas pu être ajoutée : " + auditError.message : undefined
    });
  }

  if (action === "purge_expired") {
    if (!isPermanentOwner) return json({ error: "La purge définitive est réservée à l'Owner permanent." }, 403);
    const { data: expired, error } = await admin.from("bfl_account_archives")
      .select("id,user_id,expires_at").eq("status", "archived").lte("expires_at", new Date().toISOString()).limit(100);
    if (error) return json({ error: error.message }, 500);
    const results: Array<{ archive_id: string; ok: boolean; message?: string }> = [];
    for (const item of expired ?? []) {
      const { error: prepareError } = await admin.rpc("bfl_admin_prepare_user_deletion", {
        p_user_id: item.user_id,
        p_preserve_archive: true,
      });
      if (prepareError) {
        results.push({ archive_id: item.id, ok: false, message: "Préparation de purge impossible : " + prepareError.message });
        continue;
      }
      const { error: deleteError } = await admin.auth.admin.deleteUser(item.user_id);
      if (deleteError && !/not found|does not exist/i.test(deleteError.message)) {
        results.push({ archive_id: item.id, ok: false, message: deleteError.message });
        continue;
      }
      await admin.from("bfl_account_archives").update({
        status: "purged", purged_at: new Date().toISOString(), email: null, username: null,
        auth_snapshot: {}, profile_snapshot: {}, save_data: {},
        deletion_reason: "Données purgées après expiration du délai de 60 jours",
      }).eq("id", item.id);
      results.push({ archive_id: item.id, ok: true });
    }
    return json({ ok: true, processed: results.length, results });
  }

  return json({ error: "Action inconnue." }, 400);
});

export default {
  fetch(req: Request) {
    if (req.method === "OPTIONS") return Promise.resolve(new Response("ok", { headers: corsHeaders }));
    return securedHandler(req);
  },
};
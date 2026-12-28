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

  let payload: Record<string, unknown>;
  try {
    payload = await req.json();
  } catch {
    return json({ error: "Corps JSON invalide." }, 400);
  }

  if (payload.confirmation !== "SUPPRIMER MON COMPTE") {
    return json({ error: "Confirmation de suppression incorrecte." }, 400);
  }

  const admin = ctx.supabaseAdmin;
  const [{ data: roleRow, error: roleError }, { data: principal, error: principalError }] =
    await Promise.all([
      admin.from("user_roles").select("role").eq("user_id", callerId).maybeSingle(),
      admin.from("bfl_owner_principal").select("user_id").eq("user_id", callerId).maybeSingle(),
    ]);

  if (roleError || principalError) {
    return json({ error: "Vérification des protections du compte impossible." }, 500);
  }
  if (roleRow?.role === "owner" || principal) {
    return json({ error: "Le compte Owner permanent est protégé." }, 403);
  }

  const { error: prepareError } = await admin.rpc("bfl_admin_prepare_user_deletion", {
    p_user_id: callerId,
    p_preserve_archive: false,
  });
  if (prepareError) {
    return json({ error: "Préparation de la suppression impossible : " + prepareError.message }, 500);
  }

  const { error: deleteError } = await admin.auth.admin.deleteUser(callerId);
  if (deleteError) {
    return json({ error: "Suppression Auth impossible : " + deleteError.message }, 500);
  }

  return json({ ok: true, message: "Compte et données personnelles supprimés définitivement." });
});

export default {
  fetch(req: Request) {
    if (req.method === "OPTIONS") {
      return Promise.resolve(new Response("ok", { headers: corsHeaders }));
    }
    return securedHandler(req);
  },
};

// Počty srdíček v Tvorbě. Ukládá jen id díla a číslo, nic o lidech.
// Zdroj je v tv/srdce-api.js, na webu functions/api/srdce.js. Databáze D1 tvorba-srdicka.
const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });

export async function onRequestGet({ env }) {
  const { results } = await env.SRDCE.prepare("SELECT id, n FROM srdce WHERE n > 0").all();
  return J(Object.fromEntries(results.map((r) => [r.id, r.n])));
}

export async function onRequestPost({ request, env, waitUntil }) {
  const u = new URL(request.url);
  if (request.headers.get("origin") !== u.origin) return J({ ok: false }, 403);
  let p;
  try { p = await request.json(); } catch { return J({ ok: false }, 400); }
  const id = String(p.id || ""), d = p.d === 1 ? 1 : p.d === -1 ? -1 : 0;
  if (!d || !/^[a-z0-9-]{1,60}$/.test(id)) return J({ ok: false }, 400);

  // Jen díla, která v katalogu opravdu jsou.
  const znam = await env.SRDCE.prepare("SELECT 1 FROM srdce WHERE id = ?").bind(id).first();
  if (!znam) {
    const k = await (await env.ASSETS.fetch(new URL("/tvorba/dila.json", u))).json();
    if (!k.dila.some((x) => x.id === id)) return J({ ok: false }, 404);
  }

  // Proti hromadnému klikání: nejvýš pět přidání za hodinu na dílo z jedné adresy. Adresa se neukládá do databáze.
  if (d === 1) {
    const o = await crypto.subtle.digest("SHA-256", new TextEncoder().encode((request.headers.get("cf-connecting-ip") || "") + id));
    const klic = new Request(u.origin + "/api/srdce-limit/" + [...new Uint8Array(o)].map((b) => b.toString(16).padStart(2, "0")).join(""));
    const c = await caches.default.match(klic), kolik = c ? Number(await c.text()) : 0;
    if (kolik >= 5) return J({ ok: false }, 429);
    waitUntil(caches.default.put(klic, new Response(String(kolik + 1), { headers: { "cache-control": "max-age=3600" } })));
  }

  const r = await env.SRDCE.prepare("INSERT INTO srdce (id, n) VALUES (?1, MAX(0, ?2)) ON CONFLICT(id) DO UPDATE SET n = MAX(0, n + ?2) RETURNING n").bind(id, d).first();
  return J({ ok: true, n: r.n });
}

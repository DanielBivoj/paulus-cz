// Tvorba před zveřejněním: stránka je dostupná přes přímou adresu, vyhledávače ji nemají ukazovat.
// Při zveřejnění se tento soubor (functions/tvorba/_middleware.js) smaže.
export async function onRequest({ next }) {
  const o = await next(), r = new Response(o.body, o);
  r.headers.set("X-Robots-Tag", "noindex, nofollow");
  r.headers.set("Cache-Control", "no-cache");
  return r;
}

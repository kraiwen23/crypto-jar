// crypto-jar: публичные поступления на адреса (USDT TRC20, TON, USDT TON, BTC) для страниц сборов и OBS-виджета.
// Ничего не хранит, кроме счётчиков (хеш набора адресов → просмотры). GET /api/jar?usdt=&ton=&tusdt=1&btc=&s=<unix>
const USDT_TRC20 = "TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t";
const USDT_TON = "EQCxE6mUtQJKFnGfaROTKOt1lZbDiiX1kCixRv7Nw2Id_sDs";
const RE = {
  usdt: /^T[1-9A-HJ-NP-Za-km-z]{33}$/,
  ton: /^(?:[EUk0]Q[A-Za-z0-9_-]{46}|-?\d:[0-9a-fA-F]{64})$/,
  btc: /^(?:bc1[02-9ac-hj-np-z]{25,62}|[13][1-9A-HJ-NP-Za-km-z]{25,34})$/,
};
const CORS = { "Access-Control-Allow-Origin": "*", "Content-Type": "application/json; charset=utf-8" };
const json = (o, st = 200, extra = {}) => new Response(JSON.stringify(o), { status: st, headers: { ...CORS, ...extra } });

async function getJSON(url, headers = {}) {
  const r = await fetch(url, { headers: { "User-Agent": "crypto-jar/1.0", ...headers } });
  if (!r.ok) throw new Error(url.split("/")[2] + " " + r.status);
  return r.json();
}

async function trc20(addr, since, key) {
  let total = 0, recent = [], partial = false, fp = "";
  for (let p = 0; p < 5; p++) {
    let u = `https://api.trongrid.io/v1/accounts/${addr}/transactions/trc20?only_to=true&limit=200&contract_address=${USDT_TRC20}`;
    if (since) u += `&min_timestamp=${since * 1000}`;
    if (fp) u += `&fingerprint=${encodeURIComponent(fp)}`;
    const d = await getJSON(u, key ? { "TRON-PRO-API-KEY": key } : {});
    for (const t of d.data || []) {
      if (t.to !== addr || t.type !== "Transfer") continue;
      const a = Number(t.value) / 1e6;
      if (a < 0.01) continue; // отсекаем «пыль» и address poisoning
      total += a;
      if (recent.length < 10) recent.push({ c: "USDT TRC20", a, t: Math.floor(t.block_timestamp / 1000) });
    }
    fp = d.meta && d.meta.fingerprint;
    if (!fp) break;
    if (p === 4) partial = true;
  }
  return { total, recent, partial };
}

async function tonTx(addr, since, key) {
  let total = 0, recent = [], partial = false;
  for (let p = 0; p < 4; p++) {
    let u = `https://toncenter.com/api/v3/transactions?account=${encodeURIComponent(addr)}&limit=256&offset=${p * 256}&sort=desc`;
    if (since) u += `&start_utime=${since}`;
    const d = await getJSON(u, key ? { "X-API-Key": key } : {});
    const txs = d.transactions || [];
    for (const t of txs) {
      const m = t.in_msg;
      if (!m || !m.source || m.bounced || (t.description && t.description.aborted)) continue;
      const a = Number(m.value || 0) / 1e9;
      if (a < 0.05) continue; // служебные уведомления jetton и пыль
      total += a;
      if (recent.length < 10) recent.push({ c: "TON", a, t: t.now });
    }
    if (txs.length < 256) break;
    if (p === 3) partial = true;
  }
  return { total, recent, partial };
}

async function tonUsdt(addr, since, key) {
  let total = 0, recent = [], partial = false;
  for (let p = 0; p < 4; p++) {
    let u = `https://toncenter.com/api/v3/jetton/transfers?owner_address=${encodeURIComponent(addr)}&direction=in&jetton_master=${USDT_TON}&limit=256&offset=${p * 256}&sort=desc`;
    if (since) u += `&start_utime=${since}`;
    const d = await getJSON(u, key ? { "X-API-Key": key } : {});
    const arr = d.jetton_transfers || [];
    for (const t of arr) {
      if (t.transaction_aborted) continue;
      const a = Number(t.amount) / 1e6;
      if (a < 0.01) continue;
      total += a;
      if (recent.length < 10) recent.push({ c: "USDT TON", a, t: t.transaction_now });
    }
    if (arr.length < 256) break;
    if (p === 3) partial = true;
  }
  return { total, recent, partial };
}

async function btc(addr, since) {
  const base = `https://mempool.space/api/address/${addr}`;
  const recv = (tx) => tx.vout.filter((o) => o.scriptpubkey_address === addr).reduce((s, o) => s + o.value, 0) / 1e8;
  let total = 0, recent = [], partial = false;
  if (!since) {
    const d = await getJSON(base);
    total = (d.chain_stats.funded_txo_sum + d.mempool_stats.funded_txo_sum) / 1e8;
  }
  let url = `${base}/txs`, last = "";
  for (let p = 0; p < 4; p++) {
    const txs = await getJSON(url);
    let stop = false;
    for (const tx of txs) {
      const ts = tx.status.block_time || Math.floor(Date.now() / 1000);
      if (since && ts < since) { stop = true; break; }
      const a = recv(tx);
      if (a <= 0 || tx.vin.some((i) => i.prevout && i.prevout.scriptpubkey_address === addr)) continue; // сдача себе
      if (since) total += a;
      if (recent.length < 10) recent.push({ c: "BTC", a, t: ts });
    }
    const conf = txs.filter((t) => t.status.confirmed);
    if (stop || !since || conf.length < 25) break;
    last = conf[conf.length - 1].txid;
    url = `${base}/txs/chain/${last}`;
    if (p === 3) partial = true;
  }
  return { total, recent, partial };
}

async function prices() {
  const c = caches.default, k = new Request("https://crypto-jar.cache/prices");
  const hit = await c.match(k);
  if (hit) return hit.json();
  const r = (await getJSON("https://api.coinbase.com/v2/exchange-rates?currency=USD")).data.rates;
  const uah = Number(r.UAH), eur = Number(r.EUR), one = (x) => ({ usd: 1 / x, uah: uah / x, eur: eur / x });
  const p = { ton: one(Number(r.TON)), btc: one(Number(r.BTC)), usdt: one(Number(r.USDT)) };
  await c.put(k, new Response(JSON.stringify(p), { headers: { "Cache-Control": "max-age=600" } }));
  return p;
}

async function sha(s) {
  const b = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(b)].slice(0, 12).map((x) => x.toString(16).padStart(2, "0")).join("");
}

async function inc(env, k, n = 1) {
  await env.DB.prepare("INSERT INTO kv(k,v) VALUES(?,?) ON CONFLICT(k) DO UPDATE SET v=v+excluded.v").bind(k, n).run();
}

async function track(env, q, src) {
  const h = await sha([q.usdt, q.ton, q.btc].join("|"));
  const now = Math.floor(Date.now() / 1000);
  const r = await env.DB.prepare("INSERT INTO jars(h,first,last,hits) VALUES(?,?,?,1) ON CONFLICT(h) DO UPDATE SET last=excluded.last, hits=hits+1 RETURNING hits").bind(h, now, now).first();
  if (r && r.hits === 1) await inc(env, "jar:new");
  await inc(env, "view:" + src);
  await inc(env, "day:" + new Date().toISOString().slice(0, 10));
}

async function jar(req, env, ctx) {
  const u = new URL(req.url);
  const q = {
    usdt: (u.searchParams.get("usdt") || "").trim(),
    ton: (u.searchParams.get("ton") || "").trim(),
    btc: (u.searchParams.get("btc") || "").trim(),
  };
  const tusdt = u.searchParams.get("tusdt") === "1";
  const since = Math.max(0, parseInt(u.searchParams.get("s") || "0", 10) || 0);
  const src = u.searchParams.get("src") === "w" ? "widget" : "page";
  for (const k of Object.keys(q)) if (q[k] && !RE[k].test(q[k])) return json({ ok: false, error: "bad_" + k }, 400);
  if (!q.usdt && !q.ton && !q.btc) return json({ ok: false, error: "no_address" }, 400);

  if (env.DB) ctx.waitUntil(track(env, q, src).catch(() => {}));
  const ck = new Request(`https://crypto-jar.cache/j?u=${q.usdt}&t=${q.ton}&tu=${tusdt ? 1 : 0}&b=${q.btc}&s=${since}`);
  const cached = await caches.default.match(ck);
  if (cached) return new Response(cached.body, { headers: { ...CORS, "Cache-Control": "max-age=30", "X-Cache": "HIT" } });

  const key = env.TONCENTER_API_KEY;
  const jobs = {
    usdt_trc20: q.usdt ? trc20(q.usdt, since, env.TRONGRID_API_KEY) : null,
    ton: q.ton ? tonTx(q.ton, since, key) : null,
    usdt_ton: q.ton && tusdt ? tonUsdt(q.ton, since, key) : null,
    btc: q.btc ? btc(q.btc, since) : null,
  };
  const names = Object.keys(jobs).filter((k) => jobs[k]);
  const res = await Promise.allSettled([prices(), ...names.map((k) => jobs[k])]);
  const p = res[0].status === "fulfilled" ? res[0].value : null;
  const totals = {}, errors = {};
  let recent = [], partial = false, usd = 0, uah = 0, eur = 0;
  names.forEach((k, i) => {
    const r = res[i + 1];
    if (r.status !== "fulfilled") { errors[k] = String(r.reason && r.reason.message || r.reason).slice(0, 80); return; }
    totals[k] = Math.round(r.value.total * 1e8) / 1e8;
    recent = recent.concat(r.value.recent);
    partial = partial || r.value.partial;
    const pr = p && (k === "ton" ? p.ton : k === "btc" ? p.btc : p.usdt);
    if (pr) { usd += r.value.total * pr.usd; uah += r.value.total * pr.uah; eur += r.value.total * pr.eur; }
  });
  recent.sort((a, b) => b.t - a.t);
  const out = { ok: true, totals, usd: Math.round(usd * 100) / 100, uah: Math.round(uah), eur: Math.round(eur * 100) / 100,
    recent: recent.slice(0, 10), partial, errors, prices: p, ts: Math.floor(Date.now() / 1000) };
  const body = JSON.stringify(out);
  if (!Object.keys(errors).length) ctx.waitUntil(caches.default.put(ck, new Response(body, { headers: { "Cache-Control": "max-age=60" } })));
  return new Response(body, { headers: { ...CORS, "Cache-Control": "max-age=30" } });
}

export default {
  async fetch(req, env, ctx) {
    const u = new URL(req.url);
    if (req.method === "OPTIONS") return new Response(null, { headers: { ...CORS, "Access-Control-Allow-Methods": "GET" } });
    try {
      if (u.pathname === "/api/jar") return await jar(req, env, ctx);
      if (u.pathname === "/health") {
        if (u.searchParams.get("key") !== env.STATS_KEY) return json({ ok: false }, 403);
        const kv = await env.DB.prepare("SELECT k,v FROM kv").all();
        const j = await env.DB.prepare("SELECT COUNT(*) n, SUM(hits) h FROM jars").first();
        return json({ ok: true, jars: j.n, hits: j.h || 0, kv: Object.fromEntries(kv.results.map((r) => [r.k, r.v])) });
      }
      return json({ ok: true, service: "crypto-jar", docs: "https://kripto-banka.pages.dev/" });
    } catch (e) {
      return json({ ok: false, error: String(e.message || e).slice(0, 120) }, 500);
    }
  },
};

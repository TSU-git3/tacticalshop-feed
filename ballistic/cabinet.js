// Ballistic MSS variants -> Prom cabinet, stock only (owner, 30 Nov 2026). Run with Claude in Chrome's javascript_tool
// on a NEW my.prom.ua tab (owner's Chrome, signed in). `python3 ballistic/build_ballistic.py cabjs` prints this file
// with __TARGETS__ filled in from ballistic/state.json. Poll `window.__CAB.done`, then read `window.__CAB.msg`.
// Why not the link CSV: a CSV row for a variant without its group's base row splits it off into its own listing
// (Prom did that to 6 GPN groups on 27 Nov 2026), and the bases are the shop's own stock synced by HugeProfit.
// What it sends = what the cabinet's own variants table sends for an inline edit (CMSProductV2Edit bundle,
// onStopInlineEditing): POST /cms/variation_api/add_or_update_variation, form-encoded, {variation_id,
// variation_base_id, quantity_in_stock} and {variation_id, variation_base_id, presence, presence_sure}.
// Never price, name, photos or characteristics. Writes only when the cabinet differs from Ballistic, then reads back.
window.__CAB = {done: false, msg: '', log: []};
(async () => {
  const T = __TARGETS__;
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const ck = document.cookie.split('; ').find(c => c.startsWith('csrf_token='));
  const csrf = ck ? decodeURIComponent(ck.slice('csrf_token='.length)) : '';
  const H = {'Accept': 'application/json', 'X-Requested-With': 'XMLHttpRequest'};
  const ctx = async b => {
    const r = await fetch('/cms/product/v2/edit/' + b + '/context', {credentials: 'include', headers: H});
    const j = await r.json();
    if (!j.context || !j.context.variation_data) throw new Error('no context for ' + b + ' (signed out of my.prom.ua?)');
    return j.context;
  };
  const post = async body => {
    const r = await fetch('/cms/variation_api/add_or_update_variation', {method: 'POST', credentials: 'include',
      headers: Object.assign({}, H, {'Content-Type': 'application/x-www-form-urlencoded', 'X-CSRFToken': csrf}),
      body: new URLSearchParams(body).toString()});
    const t = await r.text();
    return r.status === 200 && /"status":\s*"success"/.test(t);
  };
  const want = t => t.a === '+' ? {presence: 'avail', sure: t.q > 2, qty: t.q} : {presence: 'not_avail', sure: false, qty: null};
  const have = v => {
    const q = v.quantity_in_stock;
    const none = q === '' || q === null || q === undefined || (v.presence !== 'avail' && Number(q) === 0);
    return {presence: v.presence, sure: !!v.presence_sure, qty: none ? null : Number(q)};
  };
  const same = (a, b) => a.presence === b.presence && a.sure === b.sure && a.qty === b.qty;
  const fmt = h => h.presence + (h.sure ? '+ready' : '') + ' ' + (h.qty === null ? '-' : h.qty);
  let changed = 0, unchanged = 0;
  const skipped = [], failed = [];
  try {
    if (!csrf) throw new Error('no csrf_token cookie (signed out of my.prom.ua?)');
    for (const t of T) {
      if (t.a === '+' && (t.q === null || t.q === undefined)) { skipped.push(t.art + ' no stock count'); continue; }
      const c = await ctx(t.base); await sleep(1200);
      const v = c.variation_data.variations.find(x => String(x.id) === String(t.vid));
      if (!v) { skipped.push(t.art + ' variant ' + t.vid + ' not under ' + t.base); continue; }
      if (String(v.sku) !== String(t.art)) { skipped.push(t.art + ' variant sku is now ' + v.sku); continue; }
      if (v.status !== 0 || v.hidden || v.draft) { skipped.push(t.art + ' variant not published'); continue; }
      const w = want(t), h = have(v);
      if (same(w, h)) { unchanged++; continue; }
      const id = {variation_id: String(t.vid), variation_base_id: String(t.base)};
      const qBody = Object.assign({}, id, {quantity_in_stock: w.qty === null ? '' : String(w.qty)});
      const pBody = Object.assign({}, id, {presence: w.presence, presence_sure: String(w.sure)});
      let ok = true;
      for (const b of (w.presence === 'avail' ? [qBody, pBody] : [pBody, qBody])) { ok = (await post(b)) && ok; await sleep(1200); }
      const v2 = (await ctx(t.base)).variation_data.variations.find(x => String(x.id) === String(t.vid)); await sleep(1200);
      const h2 = v2 ? have(v2) : null;
      if (ok && h2 && same(w, h2) && String(v2.price) === String(v.price) && String(v2.sku) === String(v.sku)) {
        changed++; window.__CAB.log.push(t.art + ' ' + fmt(h) + ' > ' + fmt(h2));
      } else failed.push(t.art + ' wanted ' + fmt(w) + ', cabinet ' + (h2 ? fmt(h2) : 'variant gone') + (ok ? '' : ', post refused'));
    }
    window.__CAB.msg = 'CABINET ok · ' + T.length + ' variants · ' + changed + ' changed · ' + unchanged + ' already right'
      + (skipped.length ? ' · skipped: ' + skipped.join(' / ') : '') + (failed.length ? ' · FAILED: ' + failed.join(' / ') : '')
      + (window.__CAB.log.length ? ' · ' + window.__CAB.log.join(' / ') : '');
  } catch (e) { window.__CAB.msg = 'CABINET error · ' + e.message + ' · ' + changed + ' changed before it'; }
  window.__CAB.done = true;
})();
'started';

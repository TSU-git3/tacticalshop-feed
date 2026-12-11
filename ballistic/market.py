#!/usr/bin/env python3
"""Prom competitor prices for the Ballistic Level 7 listings (owner, 27 Oct 2026).

Rule: if at least 2 OTHER Prom sellers offer the same model + colour, in stock («Готово до відправки» / «В наявності»),
new (no б/у / уцінка), and the cheapest of them is above our РРЦ, we sell at cheapest −1 %, rounded UP to the next …99 (owner, 27 Oct 2026),
but always below the cheapest.
Never below РРЦ: build_ballistic.py applies price = max(РРЦ of the size, listing target). Any same-model offer at or
below our РРЦ keeps us at РРЦ. Re-checked twice a week (scheduled task, owner's Chrome) — ballistic/MARKET_RUNBOOK.md.

  python3 ballistic/market.py js            -> collector JS (market_collect.js) for a prom.ua tab
  python3 ballistic/market.py match         -> matcher JS (market_match.js); dumps MKSTART {json} MKEND into the page
  python3 ballistic/market.py punisher      -> carriers + pouches: Punisher match (РРЦ stand-in), no Prom read
  python3 ballistic/market.py apply RAW.txt -> RAW = get_page_text of that dump; writes ballistic/market_prices.json
                                               + ballistic/market_report.md; then run `build_ballistic.py prices`

Same model with the colour not in the offer's name: listed as «colour not in name». If such an offer is cheaper than
the target it BLOCKS the raise until its colour is read on its page and recorded in market_prices.json
«colour_checked» {offer id: grey|multicam|coyote|olive|other}.
"""
import json, os, sys, datetime, statistics

HERE = os.path.dirname(os.path.abspath(__file__))
CATP, MARKETP = os.path.join(HERE, 'catalog.json'), os.path.join(HERE, 'market_prices.json')
OUR_SHOP = 'Tactical Shop Ukraine'
QUERIES = ['tennier level 7', 'level 7 ecwcs', 'tennier ecwcs gen iii level 7 parka', 'куртка level 7 сіра',
           'куртка level 7 мультикам', 'куртка level 7 койот', 'штани level 7 сірі', 'штани level 7 мультикам',
           'комплект level 7 сірий', 'комплект level 7 койот', 'комплект level 7', 'carinthia mig 4.0',
           'carinthia mig 4.0 комплект', 'carinthia mig 4.0 multicam', 'carinthia fr', 'carinthia slj',
           'зимова куртка carinthia', 'level 7 parka', 'level 7 trousers',
           'carinthia defence 6', 'carinthia defence 4', 'спальник carinthia defence', 'спальний мішок carinthia defence']
COLOURS = {'grey': r'сір|сер[ыий]|grey|gray|urban', 'multicam': r'мульти|multi\s?cam',
           'coyote': r'койот|coyote', 'olive': r'олив|olive|зелен'}
KIND = {'jacket': [r'куртк|parka|парка|jacket', r'комплект|костюм|штан|брюк|trouser|pants|\bset\b'],
        'trousers': [r'штан|брюк|trouser|pants', r'комплект|костюм|куртк|parka|jacket'],
        'set': [r'комплект|костюм|\bset\b|куртка\s*\+\s*штани', None],
        # owner, 27 Nov 2026: Carinthia Defence sleeping bags; Tropen / liner / bivy / combo sets are other products
        'sleeping_bag': [r'спальн|спальник|sleeping|schlafsack', r'tropen|вкладиш|вкладыш|liner|bivy|бівак|бивак|чохол|чехол|\+|комплект|систем']}
# Same model = the maker's name is in the offer (or the offer uses our Ballistic article as SKU). Generic «ECWCS Gen III
# Level 7» offers without «Tennier» (other contractors, PrimaLoft surplus, Helikon/North copies) are NOT the same model.
TENNIER = r'tennier.*(level|layer|левел)\s*7|(level|layer|левел)\s*7.*tennier'
CARINTHIA_MIG = r'(carinthia|карентія|карінтія).*mig\s*4'
LISTINGS = {  # Ballistic page id -> (kind, model regex, colour)
    '14261': ('jacket', TENNIER, 'grey'), '16728': ('trousers', TENNIER, 'multicam'), '16856': ('trousers', TENNIER, 'grey'),
    '23191': ('set', TENNIER, 'grey'), '16720': ('jacket', TENNIER, 'multicam'), '27130': ('set', TENNIER, 'coyote'), '16717': ('set', TENNIER, 'multicam'),
    '27294': ('jacket', TENNIER, 'coyote'), '26345': ('set', CARINTHIA_MIG, 'olive'), '26425': ('jacket', CARINTHIA_MIG, 'multicam'),
    '27502': ('set', r'carinthia.*(slj|fjt|flame|вогнест|\bfr\b)', 'olive'),
    '29895': ('jacket', r'carinthia.*(slj|flame|вогнест|\bfr\b)', 'olive'),
    # owner, 27 Nov 2026 («Carinthia auto rule»): Defence 6 is made only in olive (carinthia.eu), Defence 4 also in multicam etc.
    '23877': ('sleeping_bag', r'(carinthia|карентія|карінтія|каринтия|каринтія).*defen[cs]e\s*6', 'olive'),
    '23878': ('sleeping_bag', r'(carinthia|карентія|карінтія|каринтия|каринтія).*defen[cs]e\s*4(?!\s*\d)', 'olive'),
}
# Owner, 11 Dec 2026: plate carriers + Agilite accessories (catalog line «carriers») and pouches (line «pouches») are
# price-matched to punisher.com.ua. Punisher sits behind a Cloudflare human check, so the twice-weekly check uses
# Ballistic РРЦ as the stand-in for Punisher's price (owner's choice; 11 Dec read: Punisher = РРЦ on 105 of 106 rows,
# the K19 3.0 «РРЦ rounded to 9» was the only difference). Rule: selling price = РРЦ; never under РРЦ; no fixed price
# above it. A live Punisher read (owner ticks the Cloudflare box in his Chrome) goes to ballistic/punisher_prices.json.
PUNISHER_LINES = ('carriers', 'pouches')
PUNP = os.path.join(HERE, 'punisher_prices.json')
EXCLUDE = r'б/у|б\.у\.|вживан|уцінк|уценк|second|level\s*[56]\b|\bhig\b|ecig|isg|esg'


def load(p, default=None):
    try:
        return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return default


def now_kyiv():
    from zoneinfo import ZoneInfo
    return datetime.datetime.now(ZoneInfo('Europe/Kyiv')).strftime('%Y-%m-%d %H:%M')


def price99(cheapest):
    """Owner, 27 Oct 2026: prices end in 99. cheapest −1 %, rounded UP to the next …99, but always below the cheapest."""
    import math
    t = math.ceil((cheapest * 0.99 + 1) / 100) * 100 - 1
    if t >= cheapest:
        t = math.ceil(cheapest / 100) * 100 - 101 if cheapest % 100 else int(cheapest) - 101
    return int(t)


def js():
    print(open(os.path.join(HERE, 'market_collect.js'), encoding='utf-8').read().replace('__QUERIES__', json.dumps(QUERIES, ensure_ascii=False)))


def match_js():
    cat = load(CATP)['products']
    L = {pid: {'kind': k, 'model': m, 'colour': c, 'arts': list(cat[pid]['sizes'])} for pid, (k, m, c) in LISTINGS.items()}
    t = open(os.path.join(HERE, 'market_match.js'), encoding='utf-8').read()
    for k, v in (('__L__', L), ('__KIND__', KIND), ('__COL__', COLOURS), ('__EXC__', EXCLUDE), ('__OUR__', OUR_SHOP)):
        t = t.replace(k, json.dumps(v, ensure_ascii=False))
    print(t)


def punisher(cat=None, write=True):
    """Punisher price match (owner, 11 Dec 2026) for catalog lines PUNISHER_LINES: selling price = РРЦ (stand-in for
    Punisher). Removes any price_fixed on these lines, lists rows where the last live Punisher read differs from РРЦ,
    returns (report lines, removed count). Called by `apply` (twice-weekly check) and `python3 ballistic/market.py punisher`."""
    own = cat is None
    full = load(CATP)
    cat = full['products'] if own else cat
    pun = (load(PUNP, {}) or {}).get('prices', {})
    rep, changed = ['## Punisher price match (carriers + pouches; Punisher = Ballistic РРЦ stand-in, owner 11 Dec 2026)'], 0
    n = 0
    for pid, p in cat.items():
        if p.get('line') not in PUNISHER_LINES:
            continue
        for lvl in [p] + list(p['sizes'].values()):
            if lvl.get('price_fixed'):
                rrp = lvl.get('price') or statistics.mode(x['price'] for x in p['sizes'].values())
                rep.append(f'- {pid} {p["name_ua"][:60]}: fixed {lvl["price_fixed"]} removed → РРЦ {rrp}')
                lvl.pop('price_fixed'); changed += 1
        for art, sz in p['sizes'].items():
            n += 1
            if art in pun and pun[art] != sz['price']:
                rep.append(f'- {pid} {art}: Punisher {pun[art]} (read {(load(PUNP, {}) or {}).get("checked")}) ≠ РРЦ {sz["price"]} — selling РРЦ')
    rep.insert(1, f'{n} rows; {changed} fixed price(s) removed; selling price = РРЦ.')
    if own and write and changed:
        json.dump(full, open(CATP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return rep, changed


def apply(raw):
    t = open(raw, encoding='utf-8').read()
    if 'MKSTART' not in t or 'MKEND' not in t:
        sys.exit('ABORT: no MKSTART/MKEND in the dump — nothing changed.')
    res = json.loads(t.split('MKSTART', 1)[1].split('MKEND', 1)[0].strip())
    if sum(len(v) for v in res.values()) < 10:
        sys.exit('ABORT: fewer than 10 matching offers (Prom changed? search failed?) — nothing changed.')
    cat = load(CATP)['products']
    old = load(MARKETP, {}) or {}
    checked = old.get('colour_checked', {})
    out, rep = {}, [f'# Ballistic market check {now_kyiv()} Kyiv', '',
                    'Rule: ≥2 other sellers, same model + colour, in stock; cheapest above РРЦ → cheapest −1 %, rounded up to …99 (below the cheapest); never below РРЦ.', '']
    for pid, (kind, model_rx, colour) in LISTINGS.items():
        p = cat[pid]
        rrp = statistics.mode(s['price'] for s in p['sizes'].values())
        same, unknown = [], []
        for oid, shop, price, cols, name in res.get(pid, []):
            c = checked.get(str(oid), cols)
            if c in ('sku', colour):
                same.append((price, shop, oid, name))
            elif c == '?':
                unknown.append((price, shop, oid, name))
        shops = sorted({o[1] for o in same})
        cheapest = min((o[0] for o in same), default=None)
        target = None
        if len(shops) < 2:
            why = f'only {len(shops)} other seller(s) with this model + colour in stock'
        elif cheapest <= rrp:
            why = f'cheapest competitor {cheapest:.0f} ≤ our РРЦ {rrp}'
        else:
            t_ = price99(cheapest)
            blockers = [o for o in unknown if o[0] < t_]
            if t_ <= rrp:
                why = f'cheapest {cheapest:.0f} −1 % → …99 = {t_} ≤ РРЦ {rrp}'
            elif blockers:
                why = ('blocked by offer(s) with no colour in the name, below the target: '
                       + ', '.join(f'p{b[2]} {b[1]} {b[0]:.0f}' for b in blockers) + ' — open the page, record the colour in colour_checked')
            else:
                target, why = t_, f'cheapest competitor {cheapest:.0f} ({len(shops)} sellers) −1 % → …99 = {t_}'
        out[pid] = {'name': p['name_ua'], 'rrp': rrp, 'target': target, 'cheapest': cheapest, 'sellers': len(shops), 'why': why,
                    'offers': sorted(same)[:12], 'review': sorted(unknown)[:8]}
        rep += [f'## {pid} {p["name_ua"]}', f'РРЦ {rrp} → selling target: {target or "РРЦ"} ({why})',
                *[f'- {o[0]:.0f} {o[1]} (p{o[2]}) {o[3]}' for o in out[pid]['offers']],
                *[f'- colour not in name: {o[0]:.0f} {o[1]} (p{o[2]}) {o[3]}' for o in out[pid]['review']], '']
    full = load(CATP)
    prep, pchanged = punisher(full['products'])
    if pchanged:
        json.dump(full, open(CATP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rep += prep + ['']
    json.dump({'note': 'Prom competitor targets (see ballistic/market.py)', 'checked': now_kyiv(), 'colour_checked': checked,
               'colour_notes': old.get('colour_notes', {}), 'listings': out},
              open(MARKETP, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(os.path.join(HERE, 'market_report.md'), 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    print('\n'.join(l for l in rep if l.startswith('##') or l.startswith('РРЦ')))


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'js':
        js()
    elif cmd == 'match':
        match_js()
    elif cmd == 'punisher':
        print('\n'.join(punisher()[0]))
    elif cmd == 'apply' and len(sys.argv) > 2:
        apply(sys.argv[2])
    else:
        print(__doc__)

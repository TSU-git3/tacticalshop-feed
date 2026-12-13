# Ballistic stock check — runbook for the scheduled run

Supplier: Ballistic (ballistic.com.ua) — Level 7 winter clothing (Tennier Industries, Carinthia). Ballistic gives no XML,
so stock and prices are read from the owner's signed-in Ballistic account in **his Chrome** (Claude in Chrome tools).
The scheduled task requires the owner's computer (Chrome open and signed in to ballistic.com.ua).

Braces (owner, 30 Oct 2026): «Оригінальні підтяжки ECWCS і PCU» — 5 colour pages (catalog keys braces-fg / -tan / -grey /
-coyote / -black), 14 articles, one Prom variant group 612012 (switches Колір + Розмір). Selling price fixed at 1,099 ₴
(catalog «price_fixed»; never below РРЦ). Coyote and black pages have only Regular — their other size buttons are
«Схожа модель» links and return the same article (harmless). In prom/ballistic_stock.csv since 6 Dec 2026 (owner: «Add those to
stock sync ASAP»): every size matched by Prom ID in «prom» (p3256114571 base Regular FG + v3256114572–584, all 14 rows).


Thermal sets (owner, 23 Nov 2026): Rothco ECWCS Gen III Level II Mid-Weight (key thermo-rothco-l2, variant group 612033,
p3286842506–509, owner's fixed price 5,439 = size «price_fixed») and XGO Heavyweight Phase 4 FR (thermo-xgo-ph4-fr, 612034,
p3286842510–511, РРЦ) — Prom group «Термобілизна» 159043166; sizes in «prom» lists as for ESS. Link test: only p3286842506
was in_csv at first (one-row test); owner, 23 Nov 2026 ~23:10 Kyiv: «all 6 into the Prom CSV now» (test skipped) → all 6
listings in prom/ballistic_stock.csv (218 rows). Not in market.py, not on Rozetka.

Sleeping bags (owner, 27 Nov 2026): Carinthia Defence 6 (catalog key 23877 = Ballistic page id, article 2000000181615,
p3292762301) and Defence 4 (23878, article 2000000181608, p3292762302) — one size L each, standalone listings (vg null) in
the Prom group «Спальні мішки та спальні системи армії США MSS» 137122692 (marketplace category 180303, 1 %). Both in
prom/ballistic_stock.csv from the start (owner: «add to prom and csv», no one-row test) and in ballistic.xml. Price =
Carinthia auto rule: max(РРЦ, market target) — they are in ballistic/market.py (kind «sleeping_bag»). Rozetka (owner's yes
29 Nov 2026): in rozetka/ scope as a DRAFT (config hold_offers, category 82531) — stock from state.json like every Ballistic offer;
not in the published rozetka.xml until SEO's names + check (see rozetka/RUNBOOK.md).

MSS variants (owner, 30 Nov 2026 — SEO's request in vault inbox/to_import): three Ballistic articles are sold as VARIANTS of
the shop's own MSS listings (owner: Ballistic items fill our empty grades). Catalog keys mss-acu-full (2000000001302 →
variant v3295882177 «Новий» of the full set p2371063936), mss-acu-no-sack (2000000199993 → v3295882178 «Новий, без мішків»
of p2371063936) and bivy-acu (2000000008073 → v3293316044 «Новий» of the bivy p2378696476). **They are NOT in
prom/ballistic_stock.csv (product «in_csv»: false) and must never go there:** a link-CSV row for a variant without its
group's base row pulls the variant out into its own listing (Prom did it to 6 GPN groups on 27 Nov 2026), and the two bases
(and the bivy's «2 сорт» variant) are the shop's own stock, synced by HugeProfit. Their stock goes straight into the Prom
cabinet in step 5b (size field «cabinet» = base + variant id). Stock only: presence, «Готово до відправки» (more than 2,
the owner's 30 Nov answer: shop rule) and quantity; sold out → «Немає в наявності», never hidden. **Never their price**: the
owner set 18,990 / 14,490 / 3,590, above РРЦ 18,000 / 13,500 / 2,250 (catalog «price_fixed»; ballistic.xml carries it); no
Prom discount on them; not in market.py, not in Rozetka. They are in ballistic.xml (own offers, «Prom ID» = the variant id);
SEO: HugeProfit's TI BIVY NEW 6687336 must never be linked to v3293316044. The bivy page also offers Woodland
7700000027139 — not on Prom, so it shows under «not on Prom» (expected). Skipped by the owner: Ballistic grade 2 set
7700000019592.

Plate carriers (owner, 3 Dec 2026 — SEO request in vault inbox/to_import): M-Tac Cuirass Tiger FAST Elite (key mtac-25221,
p3300815222) and FAST Elite 2 клас (mtac-25460, p3300815223) — one option each (M/L, ESAPI Medium plates); Crye JPC
(crye-4605 multicam S/M/L/XL + crye-4605-coyote L, variant group 612035, p3300815224–228) and JPC 2.0 (crye-7354 M/L/XL,
612036, p3300815229–231); Prom group «Плитоноски» 157907966. Imported 3 Dec 2026 and HIDDEN until SEO's names, texts and
first-photo cards are in: product + listing «in_csv»: false, so they are read and go to ballistic.xml / state.json but NOT
into prom/ballistic_stock.csv (a link row with Наявність publishes a hidden listing again). SEO published them 3 Dec; in_csv true
since 6 Dec 2026 (owner: «Add those to stock sync ASAP»). Price = РРЦ per option. The coyote page's size buttons return the same article
(harmless). JPC 2.0 coyote 7700000023148 (size unknown on Ballistic) is not on Prom → shows under «not on Prom», expected.
Not on Rozetka, not in market.py.

Agilite (owner, 3 Dec 2026): plate carriers K-Zero SF (p3300851850) and K19 3.0 M/L (p3300851851, owner's price 16,719 =
size price_fixed, RRP rounded to 9) + cummerbund (…852), Flank side-plate pouches (…853), Micro MAP back panel (…854),
Pincer Multi-Caliber placard (…855); standalone listings, catalog keys agilite-*. Imported hidden, published by SEO 3 Dec; in_csv true since 6 Dec 2026. Not on Rozetka, not in market.py.

ESS glasses (owner, 10–11 Nov 2026): 16 Ballistic pages (catalog keys ess-*), 17 articles, 17 Prom listings — since the ESS
split of 15 Nov 2026 every article has its OWN listing (Код_товару = the Ballistic article, Ідентифікатор_товару BAL-<article>;
new listings p3277386160–169). The 13 older listings that carried our own articles (incl. the three «twin» pairs) left the
sync on 15 Nov 2026 and are retired by the SEO project — never put them back into a «prom» list (a link row with the
Наявність column publishes a hidden listing again). Each article's Prom listings sit in the
catalog size field «prom» (Унікальний_ідентифікатор + that listing's own Код_товару / Ідентифікатор_товару / names); the CSV
writes one row per listing. Selling price = max(РРЦ, size «price_fixed») — price_fixed is the price set by the
Import project (owner's rule of 15 Nov 2026: independent-store median vs Prom median, the lower one, never under РРЦ); this run never changes it. The CDI Max page holds Tan and Black (colour swatches, read since 11 Nov); the 5B page
also shows a black frame that is not on Prom (it is reported under «not on Prom» — that is expected). ESS is in ballistic.xml
since 14 Nov 2026 (one offer per Ballistic article; our own ESS stock stays a separate product in HugeProfit) and NOT in Rozetka. Listings enter prom/ballistic_stock.csv only with «in_csv»: true (one-row link test
first: p2246116560, 11 Nov 2026).

Active earmuffs (owner, 11 Nov 2026): 15 Ballistic pages (catalog keys ear-*), 24 articles, 24 Prom listings (Walker's, Howard
Leight, Sordin, Earmor; same «prom» structure and selling-price rule as ESS). One Walker's Razor Slim page carries 7 colour
swatches (FDE, Multicam, black, Battle Brown, Multicam Black + sold-out Kryptek 2000000027937 and pink 2000000050874 — those two
show under «not on Prom», expected); the Tacti-Grip page also shows black 2000000111414 (1 pc, not on Prom — expected). Patriot,
Pro-X Neckband and M32 PLUS are one page each with swatches. In ballistic.xml since 14 Nov 2026, not in Rozetka. One-row link test: p3270707847
(Razor Slim FDE), pushed 11 Nov 2026 ~15:00 Kyiv, passed (Prom 16:05 London: 90 of 90, no duplicate); all 24 in the CSV since 11 Nov 2026 19:08 Kyiv.

3M Peltor (owner, 7 Dec 2026: «add all 3M Peltor active earmuffs and accessories», then «Add stock sync»): 14 Ballistic pages,
one article each (catalog keys peltor-*; «line» earmuffs / earmuff-accessories), 14 Prom listings p3305337931–944 (Код_товару =
the Ballistic article, Ідентифікатор_товару BAL-<article>). Headsets / earmuffs in the new Prom group «3M Peltor» g159475858,
PTT buttons and parts in «Аксесуари для активних навушників» 110359816. Imported 7 Dec 2026 and HIDDEN until SEO's names, texts
and first-photo cards are in: product + listing «in_csv»: false (read, in state.json and ballistic.xml, NOT in
prom/ballistic_stock.csv — a link row with Наявність publishes a hidden listing again). SEO published 13 of them; **in_csv true
since 12 Dec 2026** (owner: «include all those listings», after a check found them live with frozen stock). **peltor-comtac-vi-j11
(p3305337938) stays hidden on purpose and stays in_csv false — never add it.**
Selling price = РРЦ (price_fixed = РРЦ at import; ESS rule of 15 Nov 2026). Not in market.py, not in Rozetka. Left off on
purpose (only reported if they ever appear): Sport Tactical 500 and the M171/2 windshield (Ballistic shows one price and no
РРЦ), ComTac III Dual Neckband (1 piece on 7 Dec).

Schedule (owner, 25 Oct 2026: same time frame as the Kiborg/Militex checks): starts 03:35, 07:35, 11:35, 15:35, 19:35,
23:35 Kyiv — 8 minutes after the Kiborg BIG/SMALL start (xx:27), which usually pushes by ~xx:30 — and MUST be pushed by
04:00, 08:00, 12:00, 16:00, 20:00, 00:00 (the same delivery times as Kiborg). If the push is rejected, follow step 6
(pull --rebase; on a stock.xml conflict take theirs and rebuild) — never force-push. (24 Oct 2026 schedule was
06:40, 09:40, 12:40, 14:40, 17:40, 20:40 Kyiv.)

Outputs (same data):
- `prom/ballistic_stock.csv` — pulled by Prom's import-by-link (second link; ticks: price, Наявність, Кількість only;
  «Залишити без змін»; «Раз на 4 години»). Sold out = `-` with Кількість EMPTY, never `0` (13 Dec 2026: Prom refuses
  form saves on a «Немає в наявності» listing holding stock 0).
- `ballistic.xml` — **the Ballistic link for HugeProfit** (owner, 14 Nov 2026: Kiborg/Militex and Ballistic are two separate
  XML links): https://raw.githubusercontent.com/TSU-git3/tacticalshop-feed/main/ballistic.xml. EVERY Ballistic article in
  `catalog.json` is its own offer (Level 7, braces, ESS, earmuffs, Revision / Wiley X, slings, ECWCS Level 5/6, Snugpak) —
  id = vendorCode = the Ballistic article, also where the Prom listing carries another code (owner: «ALL Ballistic stock
  gets its own listing, even if we already have the same product» — Ballistic stock must never merge with our own stock in
  HugeProfit). Params: «Prom ID» (two IDs for twin listings), «Код товару Prom» when it differs from the article.
  Written by `refresh/build_feed.py` `write_ballistic_xml()`, called from `build` / `prices` here. The old «in_xml» flag is
  no longer read. A product with «hp_xml»: false stays out of ballistic.xml (owner, 14 Nov 2026: the Carinthia FR set 27502 and
  FR jacket 29895 — never imported to Prom; remove the flag when they are listed).
- `stock.xml` — Kiborg / Militex only since 14 Nov 2026 (no Ballistic offers); this run still rewrites it (stock unchanged)
  so it carries fresh Prom names and photos.
- Names, photos, Prom IDs and categories in both XMLs = the shop's listings as Prom shows them now: `prom/prom_live.json`,
  refreshed in step 2b. A listing that is not in it falls back to the catalog name and supplier photos.

## Steps

1. **Repo.** `TSU-git3/tacticalshop-feed` cloned with push access; `git pull`; work from the repo root.
2. **Chrome.** Load the Claude in Chrome tools in one ToolSearch call (tabs_context_mcp, tabs_create_mcp, navigate,
   javascript_tool, get_page_text, tabs_close_mcp). Open a NEW tab on `https://ballistic.com.ua/`. If the extension is not
   connected, stop and report — change nothing.
2b. **Prom names and photos (owner, 14 Nov 2026 — optional step: if anything here fails, skip it, say so in the report and
   go on; it must never stop the stock check).** The scheduled task prompt holds the shop's Prom product feed link
   (it carries the shop's export hash — **never write it into this public repo or into a report**). No link in the prompt →
   skip. Open one more NEW tab on `https://tacticalshop.com.ua/robots.txt`. `python3 refresh/build_feed.py promjs "<link>"`
   prints a collector; run it with javascript_tool on that tab (returns «started»), then poll
   `await new Promise(r=>setTimeout(r,5000)); window.__PL.done+' '+window.__PL.msg` until `true`.
   - `PROMLIVE same N` → Prom shows the same names and photos as `prom/prom_live.json`; nothing to do.
   - `PROMLIVE changed N …` → the page now holds the data (gzip + base64 between PLSTART and PLEND, padded so the result
     is saved to a file). Call get_page_text on that tab with `max_chars: 200000`; the tool saves the result to a file
     and gives its path — **do not read the file**; run `python3 refresh/build_feed.py promlive <that path>`. It prints how
     many names / photos changed (put that line in the report) or `ABORT` (then nothing changed — go on). If get_page_text
     has no `max_chars` parameter or returns the text inline / cut (no PLEND), don't copy it by hand: skip and report
     «Prom names not refreshed».
   - `PROMLIVE error …` → skip and report it.
   Close that tab. Step 5 then writes both XMLs with the new names and photos.
3. **Collect.** `python3 ballistic/build_ballistic.py js` prints the collector. Run it with javascript_tool on the
   Ballistic tab (it returns «started» and keeps running in the page, ~3 minutes). Poll with
   `await new Promise(r=>setTimeout(r,30000)); window.__BAL.done+' '+window.__BAL.lines.length` until `true`.
   Never run requests in parallel (supplier politeness rule).
4. **Dump.** javascript_tool: `document.body.innerHTML='<main><pre>BALSTART\n'+window.__BAL.lines.join('\n')+'\nERRORS\n'+window.__BAL.errors.join('\n')+'\nBALEND</pre></main>'; window.__BAL.lines.length`
   then `get_page_text` on that tab. Save the text exactly (from `BALSTART` to `BALEND`) to `ballistic/raw.txt` with the Write tool.
5. **Build.** `python3 ballistic/build_ballistic.py build ballistic/raw.txt`. If it prints `ABORT` (e.g. signed out:
   fewer than 80% of codes read, or — since 30 Nov 2026 — most in-stock codes show «В наявності» without a count, which is
   what a signed-out Ballistic page shows), commit nothing, skip step 5b and report it.
5b. **Prom cabinet: MSS variants (owner, 30 Nov 2026; only after a build without ABORT).** Open one more NEW tab on
   `https://my.prom.ua/cms/product` (owner's Chrome; if it lands on a sign-in page, close the tab, skip this step and say
   «Prom cabinet signed out — MSS variants not updated» in the report). `python3 ballistic/build_ballistic.py cabjs`
   prints a script (the targets come from this run's state.json); run it with javascript_tool on that tab (it returns
   «started»), then poll `await new Promise(r=>setTimeout(r,15000)); window.__CAB.done+' '+window.__CAB.msg` (one wait per
   call, never over 40 s) until `true`. The script posts only where the cabinet differs from Ballistic and reads each
   change back. `python3 ballistic/build_ballistic.py cablog "<the CABINET … line>"` adds it to report.md. Close the tab.
   A line with «FAILED», «skipped» or «CABINET error» goes into the report as it is — never retry it by hand, never edit
   these variants in the cabinet yourself.
6. **Publish.** Delete `ballistic/raw.txt`. `git pull --rebase` first; if `stock.xml` conflicts (a Kiborg run pushed
   meanwhile), take theirs (`git checkout --theirs stock.xml`), re-run `python3 ballistic/build_ballistic.py csv` and
   `python3 -c "import sys;sys.path.insert(0,'ballistic');import build_ballistic as b;b.rebuild_stock_xml()"` (rewrites ballistic.xml and stock.xml).
   `git add stock.xml ballistic.xml prom/prom_live.json prom/ballistic_stock.csv prom/prom_stock.csv ballistic/state.json ballistic/catalog.json ballistic/cost.json refresh/cost.json ballistic/report.md` and `git add -A rozetka/`,
   commit «Ballistic stock <date time Kyiv>», push to `main`.
7. **Close** every tab you opened (also after an early stop — see Rules). **Report** in 2–4 lines: codes read, stock and price changes, sizes on Ballistic that
   are not on Prom, the Prom cabinet line of step 5b, anything aborted.

## Rules

- **Browser tabs (owner, 20 Nov 2026: close each Chrome tab when you are done with it, so tabs don't pile up):** note the id of every tab you open. Close each tab as soon as you no longer need it, and before the report close every tab you opened that is still open — also when the run stops early (extension error after a tab was opened, ABORT, signed out, a script error, a timeout). Tab ids can change during a long run (16 Nov 2026): call tabs_context_mcp first and close your tabs by id or by URL. Never close a tab you didn't open. Close a helper tab only when no collector is still running in another tab (16 Nov 2026: closing one tab once dropped the whole tab group with the running collector).
- Match only by Ballistic article (= our Код_товару; Prom Ідентифікатор_товару `BAL-<article>`). Never guess.
- Price = Ballistic «РРЦ» for that exact size (owner, 24 Oct 2026) — never the partner price shown next to it.
  Since 27 Oct 2026 (owner): selling price = max(РРЦ, market target from `ballistic/market_prices.json`) — the target
  is set by the twice-weekly Prom competitor check (`ballistic/MARKET_RUNBOOK.md`); the stock run never edits targets.
- «В наявності: N» → in stock N; more than 2 → «!» («Готово до відправки»), 1–2 or no count → «+»; «Розпродано» or
  anything else → «-» (unusual statuses are listed in report.md).
- A size that appears on Ballistic but is not in `ballistic/catalog.json` is only reported — new rows need a Prom import first.
- A Ballistic article sold as a variant of one of the shop's OWN listings (the MSS variants) never goes into the link CSV —
  its stock goes through step 5b. Never add a «prom» listing with in_csv true for such a variant.
- `ballistic/uid_map.json` = article → Prom Унікальний_ідентифікатор; filled from the owner's export after the first import.
- **Buy prices (owner, 14 Nov 2026 — replaces «no partner prices in this repo»):** the owner wants his buy price (собівартість) in the HugeProfit XMLs and chose to publish it in this public repo. The collector reads the price shown before «РРЦ» (or the single price on pages without РРЦ) as the 6th field of each line; `build` keeps it in `ballistic/cost.json` (an article not read keeps its last value) and `ballistic.xml` carries it as `<netprice>` when it is below the selling price. Still nothing else private: no account data, no order data.

Pouches (owner, 9 Dec 2026: «add more pouches … GiG, M-Tac, Balak Wear, ataka, agilite … at least 3 in stock»): 76 Ballistic
pages (catalog keys pouch-<Ballistic page id>, line «pouches»), 91 articles — regular pouches and the medical (tourniquet /
IFAK) pouches. Colours of one model are ONE Prom listing with the «Колір» switch (variant groups 612038–612048); colours are
the swatches of the page (sizes keyed by article, size = colour word). Prom IDs p3309064765–855 (size «prom» uid). Price =
RRP per article. Imported 9 Dec 2026 and HIDDEN until SEO's names, texts and first-photo cards are in: product + listing
«in_csv»: false (read, in state.json, NOT in prom/ballistic_stock.csv; a link row with Наявність would publish them again).
in_xml false. Not on Rozetka, not in market.py. SEO published them 9 Dec 2026; **in_csv true since 12 Dec 2026** (owner: «include
all those listings»): 74 pages / 89 articles / 89 Prom rows, each variant group one block with the Prom base first. The two EDC
organisers pouch-26070 (2000000212906) and pouch-7191 (2000000044415) were deleted on Prom 9 Dec 2026 (owner) and removed from
the catalog, state.json and cost.json on 12 Dec 2026.

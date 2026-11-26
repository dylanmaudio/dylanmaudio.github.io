# dylanmaudio.com — working notes for Claude

The public site for **dylanmaudio** — Dylan Mitrovich's commercial macOS
software for live sound, aimed at Allen & Heath dLive consoles. GitHub Pages
serves `main` at dylanmaudio.com (see `CNAME`). Also hosts the Quick
Reference PDFs each app's in-app footer links to, under `guides/`.

## The rule that matters here

**The deployed HTML is generated, never hand-edited.** Everything comes from
`build/`:

```bash
python3 build/build_all.py     # regenerate index.html, about.html, product pages
```

then commit + push. Editing `index.html`, `about.html` or
`products/<slug>/index.html` directly will be overwritten by the next build.

- **Product copy, links, the Discord URL, store URLs** → `build/common.py`
  (`PRODUCTS` and the shared constants).
- **Home page layout** → `build/build_site.py`. **About** →
  `build_about.py`. **Per-product pages** → `build_products.py` (its
  `BUILD = [...]` list controls which pages ship). **404 page** →
  `build_404.py` (served by Pages for any missing path, so site-root paths
  only; its app links follow `BUILD`). **Short links** →
  `build_redirects.py` (static Pages has no server-side 301s, so these are
  real pages using `<meta http-equiv="refresh">` plus `location.replace()`).
- See [build/README.md](build/README.md) for the full table, including how
  intro videos and "coming soon" → "Learn more" CTAs are switched over.

## What is actually public

**Public on the Lemon Squeezy store** (`store.dylanmaudio.com`): MIDI Bridge
(free), Talk Light Trigger ($19), Pilot Tone Trigger ($59) and Time Code Tool
($69), plus both bundles — **dLive Menubar Utilities** (TLT + PTT) and **All
Menubar Utilities** (the same plus Time Code Tool). Those are the store's
product names (operator, 2026-09-21); use them exactly.

**Also public — the Bitfocus Companion module** (free, MIT, in Companion's
module store since 25 Sept 2026, operator): its page is
`products/companion/` (`status="module"` in `PRODUCTS` — install steps and a
"Get Companion" link instead of a store checkout; icon from
`build/build_companion_icon.py`). The app pages' "Stream Deck control"
sections link to it. Its foot links an offline package for **Import module
package** (`downloads/companion/`, `offline_pkg`); replace it with each module
release.

**Not public:** Console Control (`status="coming"` in `PRODUCTS`). Its page
and CTAs must not imply availability until the operator says it has
shipped — including its Companion features. One exception: the Companion
page may say the module supports "Console Control, when it launches"
(operator, 25 Sept) — no feature detail. **Console Control has no
product page until launch** (operator, 2026-09-21): it's left out of
`build_products.BUILD`; the home page's "Coming soon" flagship card stays.
Add the slug back to `BUILD` (and `INDEXED`, and `build_seo.PAGES`) at launch.

**The Console Control beta page** (`/cc-beta`, `build/build_beta.py`, 30 Sept 2026): for testers the operator invites, so it's unlisted — noindex, not in the sitemap, and nothing on the site links to it. `/cc-beta` was a redirect to the checkout before; testers' old links now land on the page. Its Download button is the hidden $0 beta product (`CHECKOUT["console-control-beta"]`). It describes the build on that product (`VERSION` in the script, 0.2.1 from 30 Sept) — change it with each beta.

## Sources of truth — read them, don't copy them

The prices and names above are a convenience copy. What the site says has to
match facts owned elsewhere; read them from their owner at the start of a
session rather than trusting what's already on the page. A daily cross-repo
digest flags any page that disagrees.

| Fact | Owner |
| --- | --- |
| Which version of each app is public, and release dates | `~/Documents/GitHub/dLive Utility Apps/CLAUDE.md`, "What is public" |
| What changed in each version | `~/Documents/GitHub/dLive Utility Apps/apps/<app>/CHANGELOG.md` |
| Prices, sales, bundle names, the marketing plan | `~/Documents/GitHub/dylanmaudio-marketing/STATUS.md` |
| Store and social copy | `~/Documents/GitHub/dylanmaudio-marketing/copy/app-descriptions.md` |
| The short major-features list per app | `~/Documents/GitHub/dylanmaudio-marketing/copy/features.md` |
| Where the repos disagree, including this site | `~/Documents/GitHub/dylanmaudio-marketing/digest/LATEST.md` |
| Bugs, ideas and requests (site ones labelled `area:website`) | GitHub Issues on `dylanmaudio/dLive-Utility-Apps` |

Platforms (copy bank, "Reusable snippets"): the Mac line is *"macOS 11 or
later · Apple Silicon and Intel"* (`REQUIREMENTS` in `build/common.py`). The
four menubar apps also run on **Windows 10 and 11 (64-bit)** — claim Windows
per app, for those four only. Console Control and Show Recorder are not on
Windows publicly: say nothing about Windows for them.

## Sibling repos

- **`dLive-Utility-Apps`** — the monorepo behind the products. It is the
  source of the Quick Reference PDFs (`tools/publish_quick_reference.py`
  stages them; committing and pushing them here stays a reviewed manual
  step, like notarization), and `shared/links.py` there is the single source
  for the guide URLs — so a guide's filename is not ours to rename freely.
- **`companion-module-dylanmaudio`** — the Bitfocus Companion module.
- **`automation-pack`** — the older Reaper-based pack, NDA-only, not
  mentioned publicly.

## Analytics — the site and the apps differ

**The apps carry no telemetry or analytics, ever** — that is a product
promise in `PRIVACY.txt` and the EULA. **The site is not the apps:** it runs
Cloudflare Web Analytics (cookieless, no consent banner), switched by
`CF_BEACON_TOKEN` in `build/common.py` and injected by `inject_analytics()`.
Empty token = off, and pages then build byte-identical. Don't conflate the
two when writing copy, and don't add any *other* tracking without asking.

## The Allen & Heath non-affiliation line

`NONAFFIL` in `build/common.py`, rendered into the `foot-legal` footer of
every generated page by `build_site.py`, `build_about.py` and
`build_products.py`.

**Operator directive (2026-09-18): it stays on the website exactly where it
is — don't remove or relocate it — but it is NOT a requirement elsewhere.**
Marketing material, generated imagery, social/OG cards, store copy and
screenshots don't need to carry it. Treat it as optional on anything that
isn't the site footer, rather than a line to be propagated.

Two things it is not, so nobody removes the wrong one:

- The **EULA (`LICENSE` §1, "NOT AFFILIATED WITH ALLEN & HEATH")** is a
  legal clause and unaffected by this.
- The per-product `affiliated` flag in `PRODUCTS` (`True` for the dLive
  apps, `False` for the console-agnostic Time Code Tool) is separate from
  `NONAFFIL` — check what it gates before touching either.

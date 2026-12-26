#!/usr/bin/env python3
"""Generate short-link redirect pages -> <slug>/index.html.

GitHub Pages serves static files only — there are no server-side 301s — so a
short link is a tiny HTML page that bounces the browser onward. Each one uses
a <meta http-equiv="refresh"> (works with JS off) plus location.replace() (fires
sooner and keeps the short link out of the back-button history), and carries a
visible fallback link in case both are blocked.

Redirect pages are noindex and stay out of sitemap.xml: the destination is the
page worth indexing, not the bounce. No analytics beacon either — it loads
deferred, so the redirect always wins the race and it would only cost latency.

Add a short link by adding a row to REDIRECTS below, then rebuild.
"""
import common as C

# Lemon Squeezy's My Orders: one sign-in (a link emailed to the address the
# customer ordered with) shows every order, with its current downloads and
# licence keys. The apps' update pages (build_update.py) send people here
# rather than to the store front, where they'd order again (#587). Through
# our own short link because Console Control and Show Recorder only open
# dylanmaudio.com addresses, and so it can be repointed when the downloads
# move (apps repo docs/brief-distribution.md).
ORDERS_URL = "https://app.lemonsqueezy.com/my-orders"

# slug -> (destination URL, human label shown for the half-second it renders)
# Site-relative destinations ("/", "/#book", "/about.html") are checked below
# against the generated HTML, so a renamed section id breaks the build instead
# of silently dumping visitors at the top of the page.
REDIRECTS = {
    "discord":  (C.DISCORD_URL, "the dylanmaudio Discord"),
    "sessions": ("/#book", "sessions &amp; consults"),
    "companion": ("/products/companion/", "the Companion module"),
    # The Console Control Reels' end card (operator, 26 Oct 2026): short to say and to
    # type from a video.
    # Show Recorder's, for its Reels' end card and the bio link: /sr to match /cc, and
    # the long form that dylanmaudio-marketing briefs/show-recorder-reels.md names.
    # Console Recorder, its new name (operator, 8 Dec 2026): /cr, to match /cc and /cb, for
    # future Reels' end cards, and the long form; /sr and /show-recorder stay for links
    # already out (MARKETING MANAGER, 8 Dec). The slug stays show-recorder.
    # All four land on the product page (MARKETING MANAGER, 8 Dec): nothing sends people to
    # install it, unlike /console-bridge.
    "sr":               (C.product_page("show-recorder"), "Console Recorder"),
    "show-recorder":    (C.product_page("show-recorder"), "Console Recorder"),
    "cr":               (C.product_page("show-recorder"), "Console Recorder"),
    "console-recorder": (C.product_page("show-recorder"), "Console Recorder"),
    # The beta pages, from the 1.0 launch (operator, 14 Dec 2026, asked "stay up until 1 Jan
    # with a note pointing to 1.0, or redirect to the 1.0 pages?": "2 redirect"). Testers'
    # links and the betas' own buttons land on the product pages. build_beta and
    # build_sr_beta no longer run (build_all); /sr-beta goes straight there too.
    "cc-beta":          (C.product_page("console-control"), "Console Control"),
    "cr-beta":          (C.product_page("show-recorder"), "Console Recorder"),
    "sr-beta":          (C.product_page("show-recorder"), "Console Recorder"),
    "mitrokicks":    ("/products/mitrokicks/", "[M]itrokicks"),
    # Console Bridge, MIDI Bridge's new name (operator, 1 Dec 2026). /cb, to match
    # /cc and /sr, is its page, for posts. /console-bridge/ is what Talk Light and
    # Pilot Tone 1.4.0's "Get Console Bridge" opens (apps' shared/links.py), so it
    # goes to the download page once the files are hosted (MARKETING MANAGER,
    # 7 Dec), and to the page before that.
    "cb":             (C.product_page("midi-bridge"), "Console Bridge"),
    "console-bridge": (C.download_page("midi-bridge") or C.product_page("midi-bridge"), "Console Bridge"),
    "cc":       ("/products/console-control/", "Console Control"),
    # The tips Reels' end cards (operator, 6 Dec 2026): the product's initials, like
    # /cc, /sr and /cb.
    "tlt":      ("/products/talk-light-trigger/", "Talk Light Trigger"),
    "ptt":      ("/products/pilot-tone-trigger/", "Pilot Tone Trigger"),
    "tct":      ("/products/time-code-tool/", "Time Code Tool"),
    # Your orders and downloads (operator, 16 Nov 2026, #587).
    "orders":   (ORDERS_URL, "your orders on the store"),
}
# /tips needs no entry: the tips page itself is tips/index.html (build_tips.py), and
# Pages answers /tips with /tips/.

# An app whose pages moved (common.PAGE_SLUG) keeps its old addresses as redirects:
# /products/midi-bridge/ for links and search results from before the rename, and
# /download/midi-bridge/, which never existed, for guesses.
for _old, _new in C.PAGE_SLUG.items():
    REDIRECTS[f"products/{_old}"] = (C.product_page(_old), C.PRODUCTS[_old]["name"])
    if C.download_page(_old):
        REDIRECTS[f"download/{_old}"] = (C.download_page(_old), C.PRODUCTS[_old]["name"])
    if C.beta_download_page(_old) and _old not in C.BETA_ENDED:   # the beta email's link, from before the rename
        REDIRECTS[f"download/{_old}-beta"] = (C.beta_download_page(_old), C.PRODUCTS[_old]["name"] + " beta")

# Console Recorder's update page is under its name; the slug's address, which an update
# manifest built from the app's id would carry, goes to it (#946).
REDIRECTS["update/show-recorder"] = ("/update/console-recorder/", "the Console Recorder update")

# The ended betas' download pages, under the current and the old name, go straight to
# the 1.0 download page (operator, 14 Dec 2026: "3. yes redirect"), no double hop.
for _slug in C.BETA_ENDED:
    for _name in {C.page_slug(_slug), _slug}:
        REDIRECTS[f"download/{_name}-beta"] = (C.download_page(_slug), C.PRODUCTS[_slug]["name"])

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=__DEST__">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="icon" href="/assets/logo.png">
<title>Redirecting to __LABEL__ — Dylan [M] Audio</title>
<style>
  :root { --bg:#0b0e12; --text:#e6edf3; --muted:#8b949e; --blue:#4fa3f7;
    --sans:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,Monaco,Consolas,monospace; }
  html,body { margin:0; height:100%; }
  body { background:var(--bg); color:var(--text); font-family:var(--sans); font-size:16px;
    -webkit-font-smoothing:antialiased; display:flex; align-items:center; justify-content:center;
    text-align:center; padding:24px; }
  .logo-mark { width:44px; height:44px; border-radius:50%; display:block; margin:0 auto 20px; }
  .kicker { font-family:var(--mono); font-size:12px; letter-spacing:0.14em; text-transform:uppercase;
    color:var(--blue); margin:0 0 10px; }
  p { margin:0; color:var(--muted); line-height:1.6; }
  a { color:var(--blue); text-decoration:none; }
  a:hover { text-decoration:underline; }
</style>
</head>
<body>
<main>
  <img class="logo-mark" src="/assets/logo.png" alt="" width="44" height="44">
  <p class="kicker">Redirecting</p>
  <p>Taking you to __LABEL__.<br>
  Not moving? <a id="go" href="__DEST__" rel="noopener">Open it here</a>.</p>
</main>
<script>__GO__</script>
</body>
</html>
"""


def check_internal(dest: str):
    """Fail the build if a site-relative destination (or its #anchor) is missing."""
    path, _, frag = dest.lstrip("/").partition("#")
    target = C.ROOT / (path or "index.html")
    if target.is_dir():
        target = target / "index.html"
    if not target.exists():
        raise SystemExit(f"redirect target missing: {dest} -> {target}")
    if frag and f'id="{frag}"' not in target.read_text(encoding="utf-8"):
        raise SystemExit(f"redirect anchor missing: {dest} (no id=\"{frag}\" in {target.name})")


def go_js(dest: str) -> str:
    """The bounce. To one of our own pages it passes the page's campaign tags on
    (common.UTM_KEYS, the keys UTM_PASS_JS carries), so a tagged /cr link lands on
    a tagged page (MARKETING MANAGER, 26 Dec 2026). To an outside address (the
    Discord, the store's orders) it passes nothing."""
    if not dest.startswith("/"):
        return f'location.replace("{dest}");'
    keys = ",".join(f"'{k}'" for k in C.UTM_KEYS)
    return ('(function(){var d="' + dest + '";try{var q=new URLSearchParams(location.search),'
            'u=new URL(d,location.href),n=0;[' + keys + '].forEach(function(k){var v=q.get(k);'
            'if(v){u.searchParams.set(k,v.slice(0,100));n++;}});if(n){d=u.pathname+u.search+u.hash;'
            'document.getElementById("go").href=d;}}catch(e){}location.replace(d);})();')


def build():
    for slug, (dest, label) in REDIRECTS.items():
        if dest.startswith("/"):
            check_internal(dest)
        html = (HTML.replace("__GO__", go_js(dest))
                    .replace("__DEST__", dest).replace("__LABEL__", label))
        C.write(f"{slug}/index.html", html)


if __name__ == "__main__":
    build()

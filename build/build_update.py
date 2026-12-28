#!/usr/bin/env python3
"""Generate the update pages -> update/<slug>/index.html.

Where an app's "Check for updates" sends people (#587, a customer's request;
agreed by the operator, 16 Nov 2026, apps repo docs/brief-distribution.md).
The app opens the `url` in its update manifest, updates/<slug>.json; before
these pages, that was the store front, so customers ordered an app they
already had in order to get the new version.

This page sends them to the order they already have instead: Lemon Squeezy's
My Orders, through the /orders short link (build_redirects.py). The apps only
ever open a dylanmaudio.com address: Console Control and Show Recorder
refuse any other host. And when the downloads move to our own host, /orders
and these pages change here, while every build in the field keeps working.

- **What's new:** the top entry of changelog/<slug>.md, shown only when the
  live manifest has the same version (the product page's rule, the same
  script), so notes for a build that isn't out yet never show.
- **Unlisted:** noindex, kept out of sitemap.xml, and linked only from the
  update manifests. No analytics beacon: people arrive here from the
  app, and the apps send nothing about how they're used.

Runs after build_redirects.py (it checks that /orders exists).
"""
import html as htmlmod

import common as C
import build_products as P
import build_redirects as R

# The apps whose update manifests point here: the four menu-bar apps, and Console
# Control and Console Recorder from their 1.0.1s (#946; STRATEGY: Downloads via DEV:
# ROADMAP, 22 Dec 2026). The page goes up before the manifest points at it.
SLUGS = ["midi-bridge", "talk-light-trigger", "pilot-tone-trigger", "time-code-tool",
         "console-control", "show-recorder"]
# Where a page's address differs from the slug. Console Recorder's is under its
# name, and /update/show-recorder/ redirects to it (build_redirects). Console
# Bridge keeps /update/midi-bridge/: every build in the field opens that one.
UPDATE_PATH = {"show-recorder": "console-recorder"}
# The free-tier apps: one download for the free version and the full app, so the
# lede speaks of a licence, not a trial; and what of theirs carries over.
FREE_TIER = {"console-control": "shows", "show-recorder": "sessions"}
# A line under the steps, for an update that takes something away from the free
# version: someone decides here whether to update, maybe before a show, and What's
# new is below the button (STRATEGY: Downloads, 24 Dec 2026; #690). Console
# Recorder's 1.0.1 takes nothing away, so it has none.
FREE_NOTE = {
    "console-control": ("<b>On the free version?</b> From 1.0.1, a show with more than five cues of a type "
                        "opens, edits and saves, and needs a licence to send."),
}
NOTE_CSS = ("  .note { margin:18px 0 0; font-size:0.95rem; color:var(--muted); max-width:62ch; }\n"
            "  .note b { color:var(--text); font-weight:600; }\n")
ORDERS = "/orders/"
SUPPORT = "dylan@dylanmaudio.com"

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="icon" href="/assets/logo.png">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
__SEO__
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<style>
  :root {
    --bg:#0b0e12; --surface:#12171d; --surface-2:#161b21; --border:#232b34; --hairline:#1a212a;
    --text:#e6edf3; --muted:#8b949e; --dim:#5a6573;
    --blue:#4fa3f7; --green:#62d27a;
    --sans:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,Monaco,Consolas,monospace;
    --maxw:1120px; --pad:clamp(20px,5vw,48px);
  }
  * { box-sizing:border-box; }
  [hidden] { display:none !important; }
  html,body { margin:0; }
  body { background:var(--bg); color:var(--text); font-family:var(--sans); font-size:16px; line-height:1.6;
    -webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility; overflow-x:hidden;
    min-height:100vh; display:flex; flex-direction:column; }
  a { color:inherit; text-decoration:none; }
  ::selection { background:rgba(79,163,247,0.28); }
  .kicker { font-family:var(--mono); font-size:12px; letter-spacing:0.14em; text-transform:uppercase; color:var(--blue); }
  .kicker .tick { color:var(--dim); }

  header.bar { position:sticky; top:0; z-index:50; background:rgba(11,14,18,0.82);
    backdrop-filter:blur(12px); -webkit-backdrop-filter:blur(12px); border-bottom:1px solid var(--hairline); }
  .bar-inner { max-width:var(--maxw); margin:0 auto; padding:12px var(--pad); display:flex; align-items:center; gap:20px; }
  .wordmark { font-weight:600; font-size:15px; letter-spacing:0.09em; text-transform:uppercase; display:flex; align-items:center; gap:10px; white-space:nowrap; }
  .wordmark .logo-mark { width:26px; height:26px; border-radius:50%; display:block; }
  .wordmark .br { color:var(--blue); font-weight:700; letter-spacing:0; margin:0 -0.18em; }
  .bar nav { margin-left:auto; display:flex; align-items:center; gap:6px; }
  .bar nav a { font-size:13px; color:var(--muted); padding:6px 12px; border-radius:7px; transition:color .15s, background .15s; }
  .bar nav a:hover { color:var(--text); background:var(--surface-2); }
  @media (max-width:760px) { .bar nav a { display:none; } }

  main { flex:1; position:relative; overflow:hidden; }
  main::after { content:""; position:absolute; inset:0; pointer-events:none;
    background:radial-gradient(90% 60% at 15% 0%, rgba(79,163,247,0.10), transparent 55%); }
  .up { position:relative; z-index:2; width:100%; max-width:760px; margin:0 auto; padding:clamp(48px,8vw,96px) var(--pad); }
  .app-id { display:flex; align-items:center; gap:14px; margin-top:16px; }
  .app-id img { width:56px; height:56px; border-radius:13px; display:block; }
  .up h1 { font-size:clamp(1.8rem,4vw,2.6rem); line-height:1.12; letter-spacing:-0.02em; font-weight:650; margin:0; text-wrap:balance; }
  .up .lede { margin:18px 0 0; color:var(--muted); font-size:clamp(1.02rem,1.5vw,1.14rem); max-width:58ch; }
  .up .lede b { color:var(--text); font-weight:600; }
  .cta-row { margin-top:28px; display:flex; flex-wrap:wrap; gap:12px; }
  .btn { display:inline-flex; align-items:center; gap:9px; font-size:15px; font-weight:500; padding:12px 20px;
    border-radius:9px; border:1px solid transparent; cursor:pointer; transition:all .15s; font-family:inherit; }
  .btn .arw { transition:transform .18s; }
  .btn:hover .arw { transform:translateX(3px); }
  .btn-primary { background:var(--blue); color:#06121f; font-weight:600; }
  .btn-primary:hover { background:#6cb4fa; }
  .btn-ghost { border-color:var(--border); color:var(--text); }
  .btn-ghost:hover { border-color:var(--muted); background:var(--surface); }
  .how { margin:22px 0 0; padding:16px 18px; background:var(--surface); border:1px solid var(--border); border-radius:10px;
    font-size:0.95rem; color:var(--muted); }
  .how ol { margin:0; padding-left:1.2em; }
  .how li + li { margin-top:6px; }
  .how b { color:var(--text); font-weight:600; }
  .wn { margin-top:40px; padding-top:26px; border-top:1px solid var(--hairline); }
  .wn h2 { font-size:1.2rem; margin:10px 0 0; font-weight:600; }
  .wn .wn-date { color:var(--dim); font-weight:400; font-size:0.95rem; }
  .wn ul { margin:12px 0 0; padding-left:1.2em; color:var(--muted); }
  .wn li + li { margin-top:8px; }
  .wn .more { margin-top:14px; font-size:0.95rem; }
  .wn .more a, .small a { color:var(--blue); }
  .small { margin-top:34px; font-size:0.92rem; color:var(--dim); }
  .small p { margin:6px 0 0; }

  footer.site { border-top:1px solid var(--hairline); padding:34px var(--pad); }
  .foot-inner { max-width:var(--maxw); margin:0 auto; display:flex; align-items:center; justify-content:space-between; gap:16px; flex-wrap:wrap; font-size:13px; color:var(--dim); }
  .foot-inner .fl { display:flex; gap:20px; flex-wrap:wrap; }
  .foot-inner a:hover { color:var(--text); }
  .foot-mono { font-family:var(--mono); font-size:12px; }
  .foot-legal { max-width:78ch; margin:20px auto 0; padding-top:18px; border-top:1px solid var(--hairline); font-size:11.5px; line-height:1.5; color:var(--dim); }
  @media (prefers-reduced-motion:reduce) { *{animation:none !important; transition:none !important;} }
</style>
</head>
<body>
<header class="bar">
  <div class="bar-inner">
    <a href="/" class="wordmark"><img class="logo-mark" src="/assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</a>
    <nav>
      <a href="/#software">Software</a>
      <a href="/#contact">Contact</a>
    </nav>
  </div>
</header>

<main>
  <div class="up">
    <div class="kicker"><span class="tick">//</span>&nbsp; Update</div>
    <div class="app-id">
      <img src="/assets/__ICON__" alt="" width="56" height="56" />
      <h1 id="up-h">__H1__</h1>
    </div>
    <p class="lede">__LEDE__</p>
    <div class="cta-row">
      <a href="__ORDERS__" class="btn btn-primary">__CTA__ <span class="arw">&rarr;</span></a>
      <a href="#whats-new" class="btn btn-ghost" id="up-wn-btn" hidden>What&rsquo;s new</a>
    </div>
    <div class="how">
      <ol>
__STEPS__
        <li>Quit __NAME__, then install the new one over it. Your __KEPT__ stay as they are.</li>
      </ol>
    </div>
__NOTE__
__WHATS_NEW__
    <div class="small">
__HELP__      <p>Don&rsquo;t have __NAME__ yet? Get it from <a href="__PRODUCT__">its page</a>.</p>
    </div>
  </div>
</main>

<footer class="site">
  <div class="foot-inner">
    <div class="wordmark"><img class="logo-mark" src="/assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</div>
    <div class="fl"><a href="/#software">Software</a><a href="/about.html">About</a><a href="/#contact">Contact</a><a href="/find-my-key/">Find my key</a><a href="/privacy/">Privacy</a></div>
    <div class="foot-mono">&copy; 2026 Dylan Mitrovich</div>
  </div>
</footer>
<script>__JS__</script>
</body>
</html>
"""

# The manifest names the version that's out; the notes show only when the page
# carries that version's entry (build_products.WHATS_NEW_JS's rule), and the
# heading names the version either way. Without JavaScript the page still has
# the Download button and the steps, which is what it's for.
JS = (
    "(function(){var h=document.getElementById('up-h'),s=document.getElementById('whats-new'),"
    "b=document.getElementById('up-wn-btn');"
    "fetch('/updates/'+h.dataset.slug+'.json',{cache:'no-store'})"
    ".then(function(r){return r.ok?r.json():null;})"
    ".then(function(m){if(!m||!m.version)return;"
    "h.textContent=h.dataset.name+' '+m.version+' is out';"
    "if(!s||m.version!==s.dataset.version)return;"
    "if(m.released){var d=new Date(m.released+'T12:00:00');"
    "s.querySelector('.wn-date').textContent=' · released '+d.toLocaleDateString('en-GB',"
    "{day:'numeric',month:'long',year:'numeric'});}"
    "s.hidden=false;b.hidden=false;})"
    ".catch(function(){});})();"
)


def hue_css(p):
    """The app's own colour (common.HUES) for the page's accents, as its product
    page has; the toolbar and footer keep the site's blue."""
    h = C.HUES.get(p.get("hue") or "")
    if not h:
        return ""
    return (f"  .up {{ --blue:{h}; }}\n"
            f"  .up .btn-primary:hover {{ background:color-mix(in srgb,{h} 78%,#fff); }}\n"
            f"  main::after {{ background:radial-gradient(90% 60% at 15% 0%, rgba({P._rgb(h)},0.10), transparent 55%); }}\n")


def whats_new(slug, p):
    """The changelog's top entry, hidden until the manifest names its version."""
    top = P.changelog_top(slug)
    if not top:
        return ""
    version, bullets = top
    esc = lambda t: htmlmod.escape(t, quote=False)
    lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
    return (f'    <section class="wn" id="whats-new" data-version="{version}" hidden>\n'
            f'      <div class="kicker"><span class="tick">//</span>&nbsp; What&rsquo;s new</div>\n'
            f'      <h2>{htmlmod.escape(p["name"])} {version}<span class="wn-date"></span></h2>\n'
            f'      <ul>{lis}</ul>\n'
            f'      <p class="more">Earlier versions and the full guide: <a href="{C.product_page(slug)}">the {htmlmod.escape(p["name"])} page</a>.</p>\n'
            f'    </section>')


# The order route (Lemon Squeezy's My Orders), until the app's files are hosted.
ORDER_STEPS = (
    "        <li>Sign in with <b>the email you ordered with</b>. The store emails you a sign-in link, "
    "so there&rsquo;s no password.</li>\n"
    "        <li>Open your __NAME__ order. It always has the newest version: the <b>.dmg</b> for a Mac, "
    "the <b>Setup.exe</b> for Windows.__KEY_LINE__</li>")
ORDER_HELP = ('      <p>Can&rsquo;t find your order, or ordered with another email? Write to '
              '<a href="mailto:__SUPPORT__?subject=__SUBJECT__">__SUPPORT__</a> and I&rsquo;ll find it.</p>\n')
# Once the files are hosted (C.DOWNLOADS): straight to the app's download page.
def dl_steps(slug):
    """The download step, naming only the systems that have a file (Console Control
    and Console Recorder are Mac only until 1.1)."""
    d = C.DOWNLOADS[slug]
    files = ([("<b>.dmg</b>", "a Mac")] if d.get("mac") else []) + ([("<b>Setup.exe</b>", "Windows")] if d.get("win") else [])
    if len(files) == 1:
        return f"        <li>Download the new version, the {files[0][0]} for {files[0][1]}.</li>"
    return ("        <li>Download the new version: "
            + ", ".join(f"the {f} for {o}" for f, o in files) + ".</li>")
DL_HELP = ('      <p>Lost your licence key? <a href="/find-my-key/">Find my key</a> emails it to you, or write to '
           '<a href="mailto:__SUPPORT__?subject=__SUBJECT__">__SUPPORT__</a> and I&rsquo;ll find it.</p>\n')


def update_path(slug):
    """update/<path>/: the page an app's update manifest points at."""
    return f"update/{UPDATE_PATH.get(slug, slug)}/"


def page(slug):
    p = C.PRODUCTS[slug]
    name = p["name"]
    free = p.get("status") == "free"
    hosted = C.download_page(slug)
    if hosted and slug in FREE_TIER:
        lede = ("The new version is a free download, whether you have a licence or use the free version. "
                "If you have a licence, <b>there&rsquo;s no need to buy again</b>, and it stays activated.")
        key_line = ""
    elif hosted:
        lede = (f"{name} is free, so just download the new version." if free else
                "The new version is a free download, whether you bought a licence or are on the free trial. "
                "<b>There&rsquo;s no need to order again.</b>")
        key_line = ""
    elif free:
        lede = (f"The new version is in the order you already have. <b>{name} is free, "
                f"so there&rsquo;s no need to order it again.</b>")
        key_line = ""
    else:
        lede = ("The new version is in the order you already have, whether you bought a licence or "
                "downloaded the free trial. <b>There&rsquo;s no need to order again.</b>")
        key_line = " If you bought a licence, your key is there too."
    title = f"{name} update — Dylan [M] Audio"
    desc = f"Download the newest {name}." if hosted else f"Get the newest {name} from the order you already have."
    seo = C.seo_head(update_path(slug), title, desc, image=f"assets/{p['icon']}", noindex=True)
    h1 = f"Get the newest {htmlmod.escape(name)}"
    # The note's style goes only on a page that has one: the download pages share HTML.
    note_css = NOTE_CSS if slug in FREE_NOTE else ""
    out = (HTML.replace("</style>", hue_css(p) + note_css + "</style>", 1)
               .replace("__TITLE__", title)
               .replace("__DESC__", desc)
               .replace("__SEO__", seo)
               .replace("__ICON__", p["icon"])
               .replace("__H1__", h1)
               .replace("__LEDE__", lede)
               .replace("__ORDERS__", hosted or ORDERS)
               .replace("__CTA__", "Download" if hosted else "Download from your order")
               .replace("__STEPS__", dl_steps(slug) if hosted else ORDER_STEPS)
               .replace("__KEPT__", f"{FREE_TIER[slug]} and settings" if slug in FREE_TIER else "settings")
               .replace("__HELP__", ("" if free else DL_HELP) if hosted else ORDER_HELP)
               .replace("__KEY_LINE__", key_line)
               .replace("__NOTE__\n", f'    <p class="note">{FREE_NOTE[slug]}</p>\n' if slug in FREE_NOTE else "")
               .replace("__WHATS_NEW__", whats_new(slug, p))
               .replace("__SUPPORT__", SUPPORT)
               .replace("__SUBJECT__", f"{name}%20order")
               .replace("__NAME__", htmlmod.escape(name))
               .replace("__SLUG__", slug).replace("__PRODUCT__", C.product_page(slug))
               .replace("__JS__", JS))
    # The heading carries the slug and name for the script.
    out = out.replace('<h1 id="up-h">', f'<h1 id="up-h" data-slug="{slug}" data-name="{htmlmod.escape(name)}">', 1)
    return out


def build():
    if R.REDIRECTS.get("orders", ("",))[0] != R.ORDERS_URL:
        raise SystemExit("update pages link to /orders, but build_redirects.REDIRECTS has no 'orders' row")
    for slug in SLUGS:
        if slug not in C.PRODUCTS:
            raise SystemExit(f"update page for {slug}: not in common.PRODUCTS")
        if not (C.ROOT / "updates" / f"{slug}.json").exists():
            raise SystemExit(f"update page for {slug}: updates/{slug}.json is missing")
        if not (C.ROOT / C.product_page(slug).strip("/") / "index.html").exists():
            raise SystemExit(f"update page for {slug}: {C.product_page(slug)} is missing (run build_products first)")
        C.write(f"{update_path(slug)}index.html", C.with_utm(page(slug)))


if __name__ == "__main__":
    build()

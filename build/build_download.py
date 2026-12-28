#!/usr/bin/env python3
"""Generate the download pages -> download/<slug>/index.html.

One page per app whose files are hosted (C.DOWNLOADS), on GitHub Releases in
the public, files-only repo github.com/dylanmaudio/downloads (apps repo
docs/brief-distribution.md D5; STRATEGY: Downloads' request of 2 Dec 2026).
It is the one address customers are given for the files: the product page's
free or free-trial Download button, the update page's Download button and
the store's key email all go here, so a customer never sees a bare
github.com link from us, and a new release only changes C.DOWNLOADS.

- **The current version:** a Mac and a Windows button, the visitor's own
  system first (a small script swaps them on Windows; without it, Mac first).
- **Earlier versions:** one line, newest first, from DOWNLOADS' "earlier",
  then its "earlier_note" if it has one.
- **Unlisted:** noindex and kept out of sitemap.xml, as the update pages are;
  the product page is the one to find. No analytics beacon: it's a step in a
  download, not a page to measure.

The toolbar, footer and styles are the update page's (build_update.HTML).
Empty C.DOWNLOADS = no pages, and nothing else on the site changes.
"""
import html as htmlmod

import common as C
import build_products as P
import build_update as U

CSS = """
  .dl-row { margin-top:28px; display:flex; flex-wrap:wrap; gap:12px; }
  .dl-row .btn small { font-weight:400; opacity:.75; font-size:13px; }
  .dl-meta { margin:14px 0 0; font-size:0.92rem; color:var(--dim); }
  .dl-also { margin-top:22px; display:flex; flex-wrap:wrap; gap:12px; }
  .earlier { margin-top:34px; font-size:0.92rem; color:var(--dim); }
  .earlier a { color:var(--blue); }
  .dl-bridge { margin:18px 0 0; padding:12px 14px; border:1px solid var(--border); border-radius:10px; font-size:0.95rem; color:var(--muted); }
  .dl-bridge a { color:var(--blue); }
  .dl-win { margin:18px 0 0; padding:12px 14px; border:1px solid var(--border); border-radius:10px; font-size:0.95rem; color:var(--muted); }
"""

# Windows visitors get the Windows button first and primary.
JS = (
    "(function(){if(!/Windows/i.test(navigator.userAgent))return;"
    "var r=document.getElementById('dl-row'),w=r&&r.querySelector('[data-os=win]'),"
    "m=r&&r.querySelector('[data-os=mac]');if(!w||!m)return;"
    "r.insertBefore(w,m);w.className='btn btn-primary';m.className='btn btn-ghost';"
    "var n=document.getElementById('dl-win');if(n)n.hidden=false;})();"
)

# Apps with a free tier instead of the 20-minute trial: what runs without a key (the EULA's
# 3A and 3B; STRATEGY: Downloads, 22 Dec 2026). Every other paid app gets the trial line.
FREE_TIER = {
    "console-control": ("Without a key, a show holds up to five cues of each type, and every one is sent to "
                        "your console in full. A bigger show opens, edits and saves, and needs a licence to send."),
    "show-recorder": ("Without a key it records up to 8 tracks at a time, and everything else works in full: "
                      "playback, editing, the mixer, mastering and export."),
}

# Apps that reach the console through the free Console Bridge: why, for a line under the
# download buttons (the post-launch review, MARKETING MANAGER, 28 Dec 2026; the beta pages'
# bridge_why). Console Recorder records without it, so its line says what it's for.
BRIDGE_NOTE = {
    "console-control": "Install the free <b>Console Bridge</b> too: every cue reaches the console through it.",
    "show-recorder": ("Install the free <b>Console Bridge</b> too, to set up from your console: the console&rsquo;s "
                      "names, colours and scenes come through it. Recording doesn&rsquo;t need it."),
}

OS_LABEL = (("mac", "Mac", ".dmg"), ("win", "Windows", "Setup.exe"))


def main_html(slug, p, d):
    name = htmlmod.escape(p["name"])
    free = p.get("status") == "free"
    btns = []
    for k, lbl, ext in OS_LABEL:
        if d.get(k):
            cls = "btn btn-primary" if not btns else "btn btn-ghost"
            btns.append(f'<a href="{d[k]}" class="{cls}" data-os="{k}">Download for {lbl} '
                        f'<small>{ext}</small></a>')
    if not btns:
        raise SystemExit(f"download page for {slug}: C.DOWNLOADS has no mac or win file")
    if free:
        lede = f"{name} is free: no key, nothing to unlock. Download it and go."
    elif slug in FREE_TIER:
        lede = ("It&rsquo;s the same download for the free version and the full app. " + FREE_TIER[slug]
                + " A licence key lifts the limit.")
    else:
        lede = ("It&rsquo;s the same download for the free trial and the full app. Without a key it runs in full "
                "for 20 minutes each launch; your licence key unlocks it for good.")
    also = ""
    if p.get("status") == "buy":
        price = f" &mdash; {P.btn_price(p)}" if p.get("price") else ""
        also = (f'    <div class="dl-also"><a href="{p["store"]}"{P.tgt(p["store"])} class="btn btn-ghost">'
                f'Buy a licence{price}</a>'
                f'<a href="{C.product_page(slug)}" class="btn btn-ghost">What it does</a></div>\n')
    earlier = ""
    if d.get("earlier"):
        items = []
        for e in d["earlier"]:
            links = " &middot; ".join(f'<a href="{e[k]}">{lbl}</a>' for k, lbl, _ in OS_LABEL if e.get(k))
            items.append(f"{htmlmod.escape(e['version'])} ({links})")
        note = f' {d["earlier_note"]}' if d.get("earlier_note") else ""
        earlier = f'    <p class="earlier">Earlier versions: {"; ".join(items)}.{note}</p>\n'
    help_line = ("" if free else
                 f'<p>Lost your licence key? <a href="/find-my-key/">Find my key</a> emails it to you, or write to '
                 f'<a href="mailto:{U.SUPPORT}?subject={p["name"]}%20key">{U.SUPPORT}</a>.</p>')
    # A note for Windows visitors only (DOWNLOADS' "win_note"), shown by JS.
    win_note = (f'    <p class="dl-win" id="dl-win" hidden>{d["win_note"]}</p>\n' if d.get("win_note") else "")
    bridge = (f'    <p class="dl-bridge">{BRIDGE_NOTE[slug]} '
              f'<a href="{C.download_page("midi-bridge")}">Download Console Bridge &rarr;</a></p>\n'
              if slug in BRIDGE_NOTE else "")
    return (f'<main>\n  <div class="up">\n'
            f'    <div class="kicker"><span class="tick">//</span>&nbsp; Download</div>\n'
            f'    <div class="app-id">\n      <img src="/assets/{p["icon"]}" alt="" width="56" height="56" />\n'
            f'      <h1>{name} {htmlmod.escape(d["version"])}</h1>\n    </div>\n'
            f'    <p class="lede">{lede}</p>\n'
            f'    <div class="dl-row" id="dl-row">{"".join(btns)}</div>\n'
            f'    <p class="dl-meta">{p.get("os", "")}</p>\n'
            f'{win_note}{bridge}{also}{earlier}'
            f'    <div class="small">{help_line}'
            f'<p>Already have it? Install the new one over it: your settings stay as they are.</p></div>\n'
            f'  </div>\n</main>')


def page(slug):
    p = C.PRODUCTS[slug]
    d = C.DOWNLOADS[slug]
    title = f"Download {p['name']} — Dylan [M] Audio"
    # Name only the systems with a file, so a Mac-only release doesn't claim Windows
    # (Console Control and Console Recorder 1.0; MARKETING MANAGER, 22 Dec 2026).
    oses = " and ".join(lbl for k, lbl, _ in OS_LABEL if d.get(k))
    desc = f"Download {p['name']} {d['version']} for {oses}."
    seo = C.seo_head(C.download_page(slug).lstrip("/"), title, desc, image=f"assets/{p['icon']}", noindex=True)
    head, rest = U.HTML.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    head = (head.replace("__TITLE__", title).replace("__DESC__", desc).replace("__SEO__", seo)
                .replace("</style>", CSS + U.hue_css(p) + "</style>"))
    tail = tail.replace("__JS__", JS)
    return head + main_html(slug, p, d) + tail


def beta_main_html(slug, p, b):
    """/download/<slug>-beta/: the beta's files and its second download."""
    name = htmlmod.escape(p["name"])
    btns = []
    for k, lbl, ext in OS_LABEL:
        if b.get(k):
            cls = "btn btn-primary" if not btns else "btn btn-ghost"
            btns.append(f'<a href="{b[k]}" class="{cls}" data-os="{k}">Download for {lbl} '
                        f'<small>{ext}</small></a>')
    if not btns:
        raise SystemExit(f"beta download page for {slug}: C.BETAS has no mac or win file")
    blabel, bhref = C.beta_bridge(slug)
    return (f'<main>\n  <div class="up">\n'
            f'    <div class="kicker"><span class="tick">//</span>&nbsp; Beta download</div>\n'
            f'    <div class="app-id">\n      <img src="/assets/{p["icon"]}" alt="" width="56" height="56" />\n'
            f'      <h1>{name} {htmlmod.escape(b["version"])} beta</h1>\n    </div>\n'
            f'    <p class="lede">The {name}{" (formerly " + b["formerly"] + ")" if b.get("formerly") else ""} beta, free until {b["until"]}. Everything is switched on.</p>\n'
            f'    <div class="dl-row" id="dl-row">{"".join(btns)}</div>\n'
            f'    <p class="dl-meta">{b.get("os", "")}</p>\n'
            f'    <p class="dl-win">Install <b>{blabel}</b> too: {b["bridge_why"]}. '
            f'If you have MIDI Bridge, it replaces it, and your settings carry over.</p>\n'
            f'    <div class="dl-also"><a href="{bhref}" class="btn btn-ghost">Download {blabel}</a>'
            f'<a href="{b["page"]}#new" class="btn btn-ghost">What&rsquo;s new, and getting started</a></div>\n'
            f'    <div class="small"><p>Already testing? Install the new one over it: your settings and shows stay '
            f'as they are. Bookmark this page: it always has the current beta.</p>'
            f'<p>Feedback and problems: Send feedback in the app, the <a href="{C.DISCORD_URL}" target="_blank" rel="noopener">Discord</a>, or '
            f'<a href="mailto:{U.SUPPORT}?subject={p["name"]}%20beta">{U.SUPPORT}</a>.</p></div>\n'
            f'  </div>\n</main>')


def beta_page(slug):
    p = C.PRODUCTS[slug]
    b = C.BETAS[slug]
    title = f"Download the {p['name']} beta — Dylan [M] Audio"
    desc = f"Download the {p['name']} {b['version']} beta."
    seo = C.seo_head(C.beta_download_page(slug).lstrip("/"), title, desc, image=f"assets/{p['icon']}", noindex=True)
    head, rest = U.HTML.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    head = (head.replace("__TITLE__", title).replace("__DESC__", desc).replace("__SEO__", seo)
                .replace("</style>", CSS + U.hue_css(p) + "</style>"))
    tail = tail.replace("__JS__", JS)
    return head + beta_main_html(slug, p, b) + tail


def build():
    for slug in C.BETAS:
        if slug in C.BETA_ENDED:   # a redirect to its 1.0 download page now (build_redirects)
            continue
        C.write(C.beta_download_page(slug).lstrip("/") + "index.html", C.with_utm(beta_page(slug)))
    for slug in C.DOWNLOADS:
        if slug not in C.PRODUCTS:
            raise SystemExit(f"download page for {slug}: not in common.PRODUCTS")
        C.write(f"download/{C.page_slug(slug)}/index.html", C.with_utm(page(slug)))


if __name__ == "__main__":
    build()

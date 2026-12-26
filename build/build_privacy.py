#!/usr/bin/env python3
"""Generate the privacy page -> privacy/index.html (served at /privacy/).

Written 27 Sept 2026, when the store's Meta Pixel was agreed for the October
ads (dylanmaudio-marketing briefs/ad-campaign-october.md). Keep it true: if
the site gains a tag, a form service changes, or the apps start sending
anything new, change this page in the same commit.

The toolbar, footer and styles are the 404 page's (build_404.HTML), so the
two standalone pages can't drift apart.
"""
import common as C
import build_404 as NF

UPDATED = "26 December 2026"   # campaign tags kept from page to page (MARKETING MANAGER, 26 Dec); 24 Dec: the old store in the past tense, no betas or Get notified (site audit)

# Sign-ups: today's text (Lemon Squeezy) until the site's own form is switched
# on (C.LIST_ENDPOINT); then the text below, dated C.LIST_SINCE. Keep it true
# to what the licence service's /subscribe does (apps repo, src/list.js).
SIGNUPS_LS = """      <li><strong>Free trials, free apps and Get notified</strong> go through Lemon Squeezy&rsquo;s store for now, with your email address. I use it to send the download, update news and launch news &mdash; never sold or shared &mdash; and you can unsubscribe from any email.</li>"""

SIGNUPS_LIST = """      <li><strong>__LIST_WHAT__</strong> ask__LIST_S__ for your email address. It goes to my licence service (licence.dylanmaudio.com), which keeps your address, the app, the kind of sign-up, the page you were on and the exact wording you agreed to, with the time &mdash; that&rsquo;s my record of your consent, kept even if you later unsubscribe. Resend (resend.com) sends the email__LIST_MAIL__.__CONSOLE__</li>
      <li><strong>The news list</strong> is kept in Kit (kit.com), tagged with the app you asked about.__KIT_IF__ It&rsquo;s update and launch news, never sold or shared, and every email has an unsubscribe link. Sign-ups made through the old Lemon Squeezy store are moving to the same list. Paddle&rsquo;s checkout asks too: tick its box for news of new apps and offers.</li>"""

# Every customer is in Kit, tagged by the apps they own, for update news;
# marketing only to opted-in people and pre-Dec-2026 paid customers (operator,
# 7 Dec 2026, via MARKETING MANAGER). Lemon Squeezy customers are imported only
# once this line is live. Always shown, form on or off.
BUYERS_LI = """      <li><strong>Buyers:</strong> if you buy an app, your email address goes to Kit, my email service, tagged with the apps you own, so I can tell you about updates and changes to them. That includes customers of my old Lemon Squeezy store. News of new apps and offers goes only to people who asked for it, and to customers who bought a paid app from me before December 2026. Every email has an unsubscribe link.</li>
"""

# The app files (C.DOWNLOADS): STRATEGY: Downloads' wording, 2 Dec 2026.
DOWNLOADS_LI = """      <li><strong>Downloads:</strong> the app files are served from GitHub (github.com/dylanmaudio/downloads), which sees your IP address when you download, under <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub&rsquo;s own privacy statement</a>.</li>
"""

BODY = r"""
<main>
  <article class="pv">
    <div class="kicker"><span class="tick">//</span>&nbsp; Privacy</div>
    <h1>Privacy</h1>
    <p class="lede">Short version: this website sets no cookies and runs no ad tags. When you buy, the store that sells it to you takes your details and payment. The apps send nothing about how you use them.</p>
    <p class="upd">Updated __UPDATED__</p>

    <h2>This website</h2>
    <ul>
      <li><strong>No cookies, no ad or tracking tags,</strong> and nothing stored in your browser to follow you around.</li>
      <li><strong>Visitor counts</strong> come from Cloudflare Web Analytics, which is cookieless and doesn&rsquo;t identify you.</li>
      <li><strong>Hosting:</strong> the site is served by GitHub Pages; GitHub keeps standard server logs, including IP addresses, for security (<a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" target="_blank" rel="noopener">GitHub&rsquo;s privacy statement</a>).</li>
__DOWNLOADS__      <li><strong>Where you came from:</strong> if you arrive from a post, an email or an ad whose link carries a campaign tag (<code>utm_source</code> and the like), the site keeps that tag in the web address as you move between its pages. It passes the tag to the store link you click, or with the sign-up you send, so the order or sign-up records which post or ad worked. Nothing is saved on your device.</li>
      <li><strong>Videos</strong> are embedded in YouTube&rsquo;s privacy-enhanced mode (youtube-nocookie.com), which doesn&rsquo;t set cookies until you press play.</li>
      <li><strong>The contact form</strong> sends your name, email and message to me through Web3Forms. I use them to reply, and for nothing else.</li>
      <li><strong>Find my key</strong> sends the email address you type to my licence service. If that address has keys, the service emails them to it through Resend (resend.com). To limit abuse, it keeps a one-way hash of the address and of your IP address, and deletes it after about a day.</li>
    </ul>

    <h2>The store</h2>
    <ul>
      <li><strong>The new store:</strong> purchases are made through Paddle (paddle.com), the merchant of record, which works under <a href="https://www.paddle.com/legal/privacy" target="_blank" rel="noopener">its own privacy policy</a>. Its checkout opens on licence.dylanmaudio.com/checkout. What you type there goes straight to Paddle, including any cookies its checkout uses, and I receive only your name and email after the sale, to send your key and tell you about updates to what you bought (see Buyers, below).</li>
      <li><strong>The old store, store.dylanmaudio.com, was run by Lemon Squeezy</strong>, the merchant of record for apps bought there before 18 December 2026. It no longer sells apps, and closes by 31 March 2027. For those orders it took payment, handled tax, issued the licence keys and sent the receipts and download emails, and it still keeps those records. What it collects is set out in <a href="https://www.lemonsqueezy.com/privacy" target="_blank" rel="noopener">Lemon Squeezy&rsquo;s privacy policy</a>. So that Find my key can find keys bought there, my licence service keeps a copy of each Lemon Squeezy licence key with the email address it was bought with, the app, and whether the key is active.</li>
__SIGNUPS__
__BUYERS__      <li><strong>Meta Pixel:</strong> the checkout at licence.dylanmaudio.com uses Meta&rsquo;s Pixel to count the visits and purchases my ads lead to, and to show ads to people who&rsquo;ve visited it. It runs on the checkout only, not on this website. You can limit it in your <a href="https://www.facebook.com/adpreferences" target="_blank" rel="noopener">Meta ad preferences</a> or with your browser&rsquo;s tracking protection.</li>
    </ul>

    <h2>The apps</h2>
    <ul>
      <li><strong>No analytics and no usage data.</strong> The apps don&rsquo;t report what you do with them.</li>
      <li><strong>Licence:</strong> a paid app contacts the licence service when you activate or deactivate a key: licence.dylanmaudio.com for the current versions, Lemon Squeezy&rsquo;s for versions from before December. That sends the key and a name for the computer (to deactivate, the id the service gave it), nothing else.</li>
      <li><strong>Check for updates</strong> downloads a small file from dylanmaudio.com, only when you press the button.</li>
      <li><strong>Logs stay on your computer.</strong> Export log saves a zip for you to send me if something goes wrong; nothing is sent on its own.</li>
      <li>Everything else the apps talk to is on your own network &mdash; the console, Console Bridge, Companion.</li>
    </ul>

    <h2>Elsewhere</h2>
    <ul>
      <li>The Discord server, Instagram, Facebook and YouTube are run by those companies, under their own policies.</li>
    </ul>

    <h2>Questions, or deleting your details</h2>
    <p>Email <a href="mailto:dylan@dylanmaudio.com">dylan@dylanmaudio.com</a>. I&rsquo;ll tell you what I hold and remove it. For anything a store holds, I&rsquo;ll ask it to do the same.</p>
  </article>
</main>
"""

CSS = r"""
  /* Privacy */
  main { flex:1; display:block; }
  .pv { max-width:760px; margin:0 auto; padding:clamp(48px,8vw,88px) var(--pad); }
  .pv h1 { font-size:clamp(1.9rem,4.2vw,2.7rem); line-height:1.1; letter-spacing:-0.02em; font-weight:650; margin:16px 0 0; }
  .pv .lede { margin:16px 0 0; color:var(--muted); font-size:clamp(1.02rem,1.5vw,1.12rem); }
  .pv .upd { font-family:var(--mono); font-size:12px; color:var(--dim); margin:12px 0 0; }
  .pv h2 { font-size:1.15rem; font-weight:640; margin:40px 0 10px; }
  .pv ul { margin:0; padding-left:20px; color:var(--muted); }
  .pv li { margin:0 0 10px; }
  .pv li strong { color:var(--text); font-weight:600; }
  .pv p { color:var(--muted); }
  .pv a { color:var(--blue); }
  .pv a:hover { text-decoration:underline; }
  .pv code { font-family:var(--mono); font-size:0.9em; }
"""



def form_kinds():
    """Which sign-ups the form really takes, from the product pages' own rule
    (build_products.signup_kind), and whether any free app or trial is still
    on Lemon Squeezy's checkout."""
    import build_products as P
    kinds, left, moved = set(), False, False
    for slug, p in C.PRODUCTS.items():
        if slug not in C.LIST_PRODUCTS:
            continue
        k = P.signup_kind(slug, p)
        if k:
            kinds.add(k)
        elif p["status"] == "free" or (p["status"] == "buy" and p.get("trial")):
            if slug in C.DOWNLOADS:
                moved = True   # its own download page, no sign-up
            else:
                left = True
    return kinds, left, moved


def signup_text():
    """The sign-up bullets with the form on: only the kinds it has taken over;
    free apps and trials not yet on it keep the Lemon Squeezy line."""
    kinds, left, moved = form_kinds()
    if any(p["status"] == "coming" for p in C.PRODUCTS.values()):
        kinds.add("notify")   # Get notified, on a coming-soon page
    if "beta" in C.LIST_KINDS and set(C.BETAS) - C.BETA_ENDED:
        kinds.add("beta")   # the beta pages' form (build_beta.signup_bits), while a beta runs
    what = [w for k, w in (("free", "Free downloads"), ("beta", "betas"), ("trial", "free trials"),
                           ("notify", "Get notified")) if k in kinds]
    what[0] = what[0][0].upper() + what[0][1:]
    dl = bool(kinds & {"free", "trial", "beta"})
    txt = (SIGNUPS_LIST
           .replace("__LIST_WHAT__", (", ".join(what[:-1]) + " and " + what[-1]) if len(what) > 1 else what[0])
           .replace("__LIST_S__", "" if len(what) > 1 else "s")
           .replace("__LIST_MAIL__", " with your download link or confirmation" if dl else " confirming it")
           .replace("__CONSOLE__", " If you tell me which console you use, that&rsquo;s kept with your sign-up and in "
                    "Kit, so I can send you news for your desk. It&rsquo;s optional." if C.LIST_CONSOLES else "")
           .replace("__KIT_IF__", " A free download or trial joins it only if you tick the box for news."
                    if C.LIST_NEWS_BOX and dl else ""))
    if left:
        lead = "Other free trials and free apps" if dl or moved else "Free trials and free apps"
        txt = SIGNUPS_LS.replace("Free trials, free apps and Get notified</strong> go",
                                 f"{lead}</strong> go") + "\n" + txt
    return txt

def build():
    html = NF.HTML
    head, rest = html.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    tail = tail[:tail.index("<script>")] + "</body>\n</html>"          # drop the 404's path script
    head = (head.replace('<meta name="robots" content="noindex, follow">\n', "")
                .replace("<title>Page not found — Dylan [M] Audio</title>",
                         '<title>Privacy — Dylan [M] Audio</title>\n'
                         '<meta name="description" content="What dylanmaudio.com, the store and the apps collect: '
                         'no cookies on the site, Paddle runs the store, the apps send no usage data.">')
                .replace("</style>", CSS + "</style>"))
    assert "<title>Privacy" in head and "noindex" not in head
    on = bool(C.LIST_ENDPOINT)
    signups = signup_text() if on else SIGNUPS_LS
    # The latest of the dates a change to the page went up.
    import datetime as _dt
    dates = [UPDATED] + ([C.LIST_SINCE] if on and C.LIST_SINCE else []) + (
        [C.DOWNLOADS_SINCE] if C.DOWNLOADS and C.DOWNLOADS_SINCE else [])
    updated = max(dates, key=lambda d: _dt.datetime.strptime(d, "%d %B %Y"))
    body = (BODY.strip("\n").replace("__UPDATED__", updated)
                .replace("__DOWNLOADS__", DOWNLOADS_LI if C.DOWNLOADS else ""))
    out = (head + body.replace("__SIGNUPS__", signups).replace("__BUYERS__", BUYERS_LI) + "\n" + tail)
    out = (out.replace("__DISCORD_URL__", C.DISCORD_URL).replace("__TIPS_LINK__", C.tips_foot_link())
              .replace("__DISCORD_SVG__", C.DISCORD_SVG)
              .replace("__STORE_URL__", C.STORE_URL)
              )
    C.write("privacy/index.html", C.with_utm(C.inject_analytics(out)))


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Generate the Terms of Sale and Refund Policy pages -> terms/index.html and
refunds/index.html (served at /terms/ and /refunds/).

Written 30 Nov 2026 for Paddle's domain review, which wants Terms, Refund
and Privacy pages reachable from the site's navigation (the footer row
carries all three). The text is STRATEGY: Downloads, licences and updates'
final 1 Dec version, with the operator's answer of 30 Nov: "30 day refund
window, email only." It names no rental and no free tier: those lines join
at the 1.0 launch (the Outbox note "2026-11-30 Terms and Refund pages -
draft"). From 3 Dec, when Find my key is live, Delivery adds it.
At launch, if rentals are kept out of the 30 days (with the operator via
RM), the Refund page's lede ("on everything we sell") changes with its body.
They were: 14 days on a Console Control month (operator, 1 Dec 2026), as the
pricing and product pages say. The Refund Policy and the Terms say so from the
post-launch review (MARKETING MANAGER, 28 Dec 2026), which also put Console
Control's and Console Recorder's free tiers in "Try before you buy".

The toolbar, footer and styles are the 404 page's (build_404.HTML), as the
privacy page's are, so the standalone pages can't drift apart.
"""
import common as C
import build_404 as NF
import build_privacy as PV

UPDATED = "28 December 2026"   # the Terms: the month's end date and the free tiers (set to the push day)
REFUNDS_UPDATED = "28 December 2026"   # the Refund Policy, changed separately: 14 days on a month (set to the push day)
EMAIL = '<a href="mailto:dylan@dylanmaudio.com">dylan@dylanmaudio.com</a>'

TERMS = r"""
<main>
  <article class="pv">
    <div class="kicker"><span class="tick">//</span>&nbsp; Terms</div>
    <h1>Terms of Sale</h1>
    <p class="lede">How buying an app from dylanmaudio.com works: who sells it to you, what you get, and how refunds work.</p>
    <p class="upd">Updated __UPDATED__</p>

    <h2>Who sells to you</h2>
    <p>Our order process is conducted by our online reseller Paddle.com. Paddle.com is the Merchant of Record for all our orders placed through dylanmaudio.com. Paddle takes payment, adds any sales tax or VAT your country requires, and handles refunds and order questions. Its own terms for buyers apply to the purchase.</p>

    <h2>Who we are</h2>
    <p>dylanmaudio is Dylan Mitrovich, an Australian sole trader. Email __EMAIL__. We answer questions about the apps, licences and downloads.</p>

    <h2>What you buy</h2>
    <p>A licence to use one of our apps, or a bundle of them, under our End User Licence Agreement (EULA), which comes with each app. The licence is not the software itself; you never own the software. A licence has no end date, except a Console Control month, which ends a month after it starts. Each app in a licence can be activated on up to two computers at a time.</p>

    <h2>Prices</h2>
    <p>Prices are shown on each product page and at checkout.</p>

    <h2>Delivery</h2>
    <p>After you pay, an email from dylanmaudio.com brings your licence key and the download link, usually within a few minutes. If it doesn&rsquo;t arrive, write to us.</p>

    <h2>Try before you buy</h2>
    <p>Talk Light Trigger, Pilot Tone Trigger and Time Code Tool run in full for 20 minutes each launch without a key. Without a key, Console Control builds a show with up to five cues of each type, every one sent to your console in full; a bigger show opens, edits and saves, and needs a licence to send. Console Recorder records up to 8 tracks at a time without a key. Please check the app works with your rig before you buy.</p>

    <h2>Refunds</h2>
    <p>Refunds follow our <a href="/refunds/">Refund Policy</a>.</p>

    <h2>Your rights</h2>
    <p>Nothing in these terms limits a right you have under the Australian Consumer Law or your own country&rsquo;s consumer law. These terms and the EULA are governed by the laws of Victoria, Australia.</p>

    <h2>Lemon Squeezy orders</h2>
    <p>Apps bought before 18 December 2026 in our old Lemon Squeezy store (<a href="https://store.dylanmaudio.com">store.dylanmaudio.com</a>) were sold by Lemon Squeezy as the merchant of record, and its terms apply to those orders. That store no longer sells apps, and closes by 31 March 2027.</p>
  </article>
</main>
"""

REFUNDS = r"""
<main>
  <article class="pv">
    <div class="kicker"><span class="tick">//</span>&nbsp; Refunds</div>
    <h1>Refund Policy</h1>
    <p class="lede">A 30-day money-back guarantee on everything we sell, and 14 days on a Console Control month. You don&rsquo;t need to give a reason.</p>
    <p class="upd">Updated __UPDATED__</p>

    <h2>30-day money-back guarantee</h2>
    <p>If an app isn&rsquo;t right for you, you can have a full refund within 30 days of purchase. You don&rsquo;t need to give a reason. It covers every product we sell: single apps and bundles. The one exception is a Console Control month: you can have a full refund within 14 days of buying it.</p>

    <h2>How to ask</h2>
    <p>Email __EMAIL__ with your order number or the email address you bought with. Or ask Paddle directly at <a href="https://paddle.net" target="_blank" rel="noopener">paddle.net</a>. Paddle, our reseller, refunds you to the way you paid.</p>

    <h2>After a refund</h2>
    <p>After a full refund, the licence key is disabled and can&rsquo;t be activated again.</p>

    <h2>Your rights</h2>
    <p>This policy is in addition to your rights under the Australian Consumer Law and your own country&rsquo;s consumer law.</p>
  </article>
</main>
"""

PAGES = [
    # (output, body, title, description)
    ("terms/index.html", TERMS, "Terms of Sale",
     "Terms of sale for dylanmaudio apps: Paddle is the merchant of record, a licence has no end date (except a "
     "Console Control month) and covers two computers, and refunds follow the 30-day Refund Policy."),
    ("refunds/index.html", REFUNDS, "Refund Policy",
     "dylanmaudio's 30-day money-back guarantee on every app and bundle, and 14 days on a Console "
     "Control month: email to ask, no reason needed."),
]


def page(body, title, description):
    html = NF.HTML
    head, rest = html.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    tail = tail[:tail.index("<script>")] + "</body>\n</html>"          # drop the 404's path script
    head = (head.replace('<meta name="robots" content="noindex, follow">\n', "")
                .replace("<title>Page not found — Dylan [M] Audio</title>",
                         f'<title>{title} — Dylan [M] Audio</title>\n'
                         f'<meta name="description" content="{description}">')
                .replace("</style>", PV.CSS + "</style>"))
    assert f"<title>{title}" in head and "noindex" not in head
    out = (head + body.strip("\n").replace("__UPDATED__", REFUNDS_UPDATED if "<h1>Refund" in body else UPDATED).replace("__EMAIL__", EMAIL) + "\n" + tail)
    return (out.replace("__DISCORD_URL__", C.DISCORD_URL).replace("__TIPS_LINK__", C.tips_foot_link())
               .replace("__DISCORD_SVG__", C.DISCORD_SVG)
               .replace("__STORE_URL__", C.STORE_URL)
               )


def build():
    for path, body, title, description in PAGES:
        C.write(path, C.with_utm(C.inject_analytics(page(body, title, description))))


if __name__ == "__main__":
    build()

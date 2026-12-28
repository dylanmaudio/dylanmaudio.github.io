#!/usr/bin/env python3
"""Generate the pricing page -> pricing/index.html (served at /pricing/).

Written 30 Nov 2026 for Paddle's domain review, whose form wants a pricing
page at its own address (it refused the homepage). Prices come from the same
places as the homepage's cards (common.PRODUCTS, and the bundles below, which
match build_site.py's), so the two can't drift: change a price in one, change
it here in the same commit.

Console Control and Console Recorder came out at the launch (day 2 of the
release, December 2026): their prices are PRODUCTS[...]["launch"]["card"], the
same words as the home page's cards, and the Launch Bundle is C.LAUNCH_BUNDLE.
The dLive Menubar Utilities bundle became Console Menubar Utilities on
Console Bridge's release day (brief website-release-day-dec-2026 §5), same
price; its buy slug stays dlive-menubar.
"""
import common as C
import build_404 as NF
import build_privacy as PV

UPDATED = "28 December 2026"   # Console Control's month gets a row (set to the push day); the launch was C.LAUNCH_DAY

PAID = ("console-control", "show-recorder", "talk-light-trigger", "pilot-tone-trigger", "time-code-tool", "mitrokicks")
FREE = ("midi-bridge", "companion")
COMING = ()

# The homepage's two bundle cards (build_site.py), same names, prices and words.
BUNDLES = [
    ("Console Menubar Utilities", "$69", "$78",
     "Talk Light Trigger + Pilot Tone Trigger, with the free Console Bridge connecting them to your console &mdash; "
     "on Mac and Windows. One key unlocks both paid apps.", "dlive-menubar"),
    ("All Menubar Utilities", "$109", "$147",
     "Every menu-bar app &mdash; Talk Light Trigger, Pilot Tone Trigger and Time Code Tool &mdash; in one licence, "
     "on Mac and Windows. One key unlocks all three paid apps; Console Bridge is free for everyone.", "all-menubar"),
]

CSS = r"""
  /* Pricing */
  .pr-list { margin:8px 0 0; border-top:1px solid var(--border); }
  .pr-row { display:flex; gap:16px; align-items:flex-start; justify-content:space-between;
            padding:16px 0; border-bottom:1px solid var(--border); }
  .pr-row .pr-main { flex:1; min-width:0; }
  .pr-row h3 { margin:0; font-size:1.02rem; font-weight:620; }
  .pr-row h3 a { color:var(--text); }
  .pr-row p { margin:4px 0 0; color:var(--muted); font-size:0.93rem; }
  .pr-row .pr-price { text-align:right; white-space:nowrap; }
  .pr-row .pr-amt { font-family:var(--mono); font-size:17px; font-variant-numeric:tabular-nums; color:var(--text); }
  .pr-row .pr-amt .was { color:var(--dim); text-decoration:line-through; font-size:0.78em; margin-right:4px; }
  .pr-row .pr-buy { display:block; margin-top:6px; font-size:0.88rem; }
  .pr-note { font-size:0.93rem; }
  .pr-row .pr-when { display:block; margin-top:6px; font-family:var(--sans); font-size:0.88rem; color:var(--muted); }
  @media (max-width:520px) { .pr-row .pr-price { white-space:normal; max-width:7.5em; } }
"""


def row(name, href, desc, amount, buy=None, buy_label="Buy"):
    buy_html = f'<a class="pr-buy" href="{buy}">{buy_label} &rarr;</a>' if buy else ""
    return (f'      <div class="pr-row"><div class="pr-main"><h3><a href="{href}">{name}</a></h3><p>{desc}</p></div>'
            f'<div class="pr-price"><div class="pr-amt">{amount}</div>{buy_html}</div></div>')


def body():
    P = C.PRODUCTS
    def paid_row(s):
        L = P[s].get("launch")
        amount = (f'{P[s]["price"]}<span class="pr-when">{L["card"].replace(P[s]["price"], "", 1).strip(" ,")}</span>'
                  if L and L["card"] != P[s]["price"] else P[s]["price"])
        return row(P[s]["name"], C.product_page(s), P[s]["tagline"], amount, P[s]["store"])
    # Console Control's month gets its own row under the app's (the post-launch review,
    # MARKETING MANAGER, 28 Dec 2026). What "counts toward owning" means waits for the
    # operator's rule, so the row doesn't say.
    month = row("Console Control, for a month", C.product_page("console-control"),
                "All of Console Control for one month. It isn&rsquo;t a subscription: buy another with the "
                "same email to add a month.",
                '$89<span class="pr-when">for a month</span>', C.CHECKOUT["console-control-month"], "Buy a month")
    paid = "\n".join(paid_row(s) + ("\n" + month if s == "console-control" else "") for s in PAID)
    lb = C.LAUNCH_BUNDLE
    bundles = "\n".join([row(lb["name"], C.product_page("console-control"), lb["line"].split("</b> ", 1)[1],
                              f'<span class="was">{lb["was"]}</span> {lb["price"]}<span class="pr-when">until {lb["until"]}</span>',
                              C.CHECKOUT[lb["key"]], "Get bundle")]
                         + [row(n, "/#software", d, f'<span class="was">{was}</span> {price}', C.CHECKOUT[key], "Get bundle")
                            for n, price, was, d, key in BUNDLES])
    free = "\n".join(row(P[s]["name"], C.product_page(s), P[s]["tagline"], "Free") for s in FREE)
    # A coming product with a public price shows it, with the month under it (mitrokicks, $10).
    coming = "\n".join(row(P[s]["name"], C.product_page(s), P[s]["tagline"],
                            (f'{P[s]["price"]}<span class="pr-when">Coming in December</span>' if P[s].get("price")
                             else "Coming in December")) for s in COMING)
    # Nothing coming since the launch (Console Control, Console Recorder and Mitrokicks are all
    # out): the section only shows when COMING lists something.
    coming_section = (f'    <h2>Coming soon</h2>\n    <div class="pr-list">\n{coming}\n    </div>\n' if COMING else "")
    return f"""
<main>
  <article class="pv">
    <div class="kicker"><span class="tick">//</span>&nbsp; Pricing</div>
    <h1>Pricing</h1>
    <p class="lede">Every app and bundle, and what it costs. {C.TAX_LINE} Without a key, the menu-bar apps run in full for 20 minutes each launch, Console Control builds a show with up to five cues of each type, and Console Recorder records up to 8 tracks, so you can try each one with your rig first.</p>
    <p class="upd">Updated {UPDATED}</p>

    <h2>Apps</h2>
    <div class="pr-list">
{paid}
    </div>

    <h2>Bundles</h2>
    <div class="pr-list">
{bundles}
    </div>

    <h2>Free</h2>
    <div class="pr-list">
{free}
    </div>

{coming_section}
    <h2>What a licence includes</h2>
    <p class="pr-note">A licence has no end date, except Console Control&rsquo;s month, which counts toward owning it. Each app in a licence can be activated on up to two computers at a time. Every purchase has a <a href="/refunds/">30-day money-back guarantee</a> (14 days on a month), and the <a href="/terms/">Terms of Sale</a> say who sells to you and how.</p>
  </article>
</main>
"""


def build():
    html = NF.HTML
    head, rest = html.split("<main>", 1)
    tail = rest.split("</main>", 1)[1]
    tail = tail[:tail.index("<script>")] + "</body>\n</html>"          # drop the 404's path script
    head = (head.replace('<meta name="robots" content="noindex, follow">\n', "")
                .replace("<title>Page not found — Dylan [M] Audio</title>",
                         '<title>Pricing — Dylan [M] Audio</title>\n'
                         '<meta name="description" content="Prices for every dylanmaudio app and bundle: Console '
                         'Control, Console Recorder, Talk Light Trigger, Pilot Tone Trigger, Time Code Tool, the '
                         'Launch Bundle, the menu-bar bundles, and the free apps.">')
                .replace("</style>", PV.CSS + CSS + "</style>"))
    assert "<title>Pricing" in head and "noindex" not in head
    out = head + body().strip("\n") + "\n" + tail
    out = (out.replace("__DISCORD_URL__", C.DISCORD_URL).replace("__TIPS_LINK__", C.tips_foot_link())
              .replace("__DISCORD_SVG__", C.DISCORD_SVG)
              .replace("__STORE_URL__", C.STORE_URL)
              )
    C.write("pricing/index.html", C.with_utm(C.inject_analytics(out)))


if __name__ == "__main__":
    build()

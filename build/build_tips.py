#!/usr/bin/env python3
"""Generate the tips page -> tips/index.html, served at dylanmaudio.com/tips/.

Every tip video in common.TIPS that has a YouTube id, grouped by app in the
site's product order (common.PRODUCTS), each group anchored by the app's page
slug (/tips/#console-control), in series order. The same cards as the product
pages' Tips row (build_products.tip_card): the cover, "Tip 1 · How it
connects", the length; a press swaps in the youtube-nocookie player in place.

MARKETING MANAGER, 9 Dec 2026 (operator: "yes update it ready to go for the
Dec 15 launch"); dylanmaudio-marketing briefs/tips-on-the-website.md. Until a
tip has an id there is no page: nothing is written, and the footer link, the
/tips short link and the sitemap entry all wait for the first one.
"""
import html as htmlmod

import common as C
import build_products as P

SLUG = "tips"
TITLE = "Tips: short videos for the dylanmaudio apps"
INTRO = "Short videos, one idea each, on setting up and running the apps."
# The apps' own Instagram (MARKETING MANAGER, 20 Dec 2026: the operator made it for the tips and
# app videos). Only on /tips/: the site's other social links stay the operator's own account.
INSTAGRAM = "https://www.instagram.com/dylanmaudio.apps/"

CSS = """
  .tips-app{padding-top:8px;scroll-margin-top:90px;}
  .tips-app + .tips-app{margin-top:56px;}
  .tips-app h2{display:flex;align-items:center;gap:12px;margin:0 0 20px;font-size:1.4rem;}
  .tips-app h2 img{width:36px;height:36px;}
  .tips-app h2 a{color:var(--text);} .tips-app h2 a:hover{color:var(--blue);}
  .tips-more{margin:14px 0 0;color:var(--muted);font-size:1rem;}
  .tips-more a{color:var(--blue);} .tips-more a:hover{text-decoration:underline;}
"""


def build():
    tips = C.tips_for()
    if not tips:
        print("build_tips: no tip has a YouTube id yet; /tips/ not written")
        return
    groups = []
    for slug, p in C.PRODUCTS.items():
        mine = [t for t in tips if t["app"] == slug]
        if not mine:
            continue
        groups.append(
            f'<div class="tips-app" id="{C.page_slug(slug)}">'
            f'<h2><img src="/assets/{p["icon"]}" alt="" width="36" height="36" />'
            f'<a href="{C.product_page(slug)}">{p["name"]}</a></h2>{P.tip_cards(mine)}</div>')
    desc = (INTRO + " " + ", ".join(f'{C.PRODUCTS[t["app"]]["name"]} tip {t["n"]}: {htmlmod.unescape(t["title"])}'
                                    for t in tips[:4]) + ("…" if len(tips) > 4 else "."))
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "description": INTRO,
          "url": C.abs_url(f"{SLUG}/")}
    seo = C.seo_head(f"{SLUG}/", TITLE, desc, ld=ld)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="description" content="{htmlmod.escape(desc, quote=True)}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="icon" href="/assets/logo.png">
<title>{TITLE}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
{seo}
<style>{P.CSS}{P.TIPS_CSS}{CSS}</style>
</head>
<body class="product">
{P.nav("software")}

<section class="p-hero">
  <div class="p-hero-inner">
    <h1>Tips</h1>
    <p class="p-tagline">{INTRO}</p>
    <p class="tips-more">More tips on Instagram: <a href="{INSTAGRAM}" target="_blank" rel="noopener">@dylanmaudio.apps</a></p>
  </div>
</section>

<section><div class="wrap">
{"".join(groups)}
</div></section>

{P.FOOTER}

<script>
  {C.UTM_PASS_JS}
  {P.TIPS_JS}
</script>
</body>
</html>"""
    C.write(f"{SLUG}/index.html", C.inject_analytics(html))


if __name__ == "__main__":
    build()

#!/usr/bin/env python3
"""Shared constants, data, and snippets for the dylanmaudio.com build.

The site is a static, hand-built set of pages. These builders regenerate the
deployed HTML so we never hand-edit the live files directly:

    python3 build/build_all.py     # regenerate everything

Individual builders: build_site.py (home / index.html), build_about.py
(about.html), build_products.py (products/<slug>/index.html).

Design system: dark "instrument-panel" theme, signal-blue accent, the app icons
carry each product's identity. Assets live in /assets and are committed to the
repo (no machine-specific paths), so the build is fully reproducible anywhere.
"""
import json, pathlib

# Repo root = parent of this build/ dir.
ROOT = pathlib.Path(__file__).resolve().parent.parent

# Canonical origin + default share image (used for canonical/OG/sitemap URLs).
SITE_ROOT = "https://dylanmaudio.com"
OG_IMAGE = "assets/og-cover.png"

# --- External services (all public, client-side values) -------------------
DISCORD_URL = "https://discord.gg/zBkPrFhzPQ"
STORE_URL   = "https://store.dylanmaudio.com"
# Our licence service. Its GET /buy/<slug> 302s to that product's checkout, so
# a Buy button that points here moves with the store (from Dec 2026).
LICENCE_URL = "https://licence.dylanmaudio.com"

# --- The email sign-up form (apps repo docs/brief-email-list.md) -----------
# Free downloads, free trials and Get notified ask for an email address and
# POST it to the licence service's /subscribe, which records the consent,
# tags the address in Kit and emails the download (Resend). OFF while
# LIST_ENDPOINT is empty: every page then builds byte-identical to before,
# with today's Lemon Squeezy and Discord links. Switch it on only when the
# Store thread says /subscribe is deployed, and set LIST_SINCE to that day
# (it becomes the privacy page's "Updated" date, whose sign-up text changes
# with the same switch).
LIST_ENDPOINT = f"{LICENCE_URL}/subscribe"               # f"{LICENCE_URL}/subscribe" once it's live
LIST_SINCE = "1 December 2026"                  # e.g. "8 December 2026"
# A separate, unticked "and news" box on free and trial sign-ups. Off = the
# brief's wording (the download, and update and launch news, together).
# On = the download alone unless the box is ticked (sends news: false
# unticked, so the address never reaches Kit). Get notified has no box: the
# launch news is what was asked for.
LIST_NEWS_BOX = False
# The app files, on GitHub Releases in the public, files-only repo
# github.com/dylanmaudio/downloads (apps repo docs/brief-distribution.md D5;
# the operator to STRATEGY: Downloads, 1 Dec 2026: "Yes, set up GitHub
# Releases for Time Code Tool"). Tags are <slug>-<version>; Downloads uploads
# each release and sends the exact file URLs, which go here:
#   "time-code-tool": {"version": "1.5.0", "mac": url, "win": url,
#                      "earlier": [{"version": "1.4.2", "mac": url}]},   # newest first
# A slug here gets its own download page, /download/<slug>/ (build_download.py),
# the one address customers see: the product page's free-trial or free
# Download button, its update page's Download button and the store's key
# email all go to it. The sign-up form's done state links the files directly.
# The privacy page gains its Downloads line. Empty = everything as before.
# The launch's 1.0s (DEV: ROADMAP, 14 Dec 2026). "1.0.0" is the working number: it's
# fixed when the builds are made, after the operator's EQ test, so a different number
# is a one-line change here. Check both URLs anonymously before the launch push.
CC_VERSION = "1.0.2"
CR_VERSION = "1.0.2"

DOWNLOADS = {
    # Console Control and Console Recorder 1.0, Mac only. Console Recorder keeps the
    # show-recorder slug and tag (never rename an id); its file has the display name.
    "console-control": {
        "version": CC_VERSION,
        "mac": f"https://github.com/dylanmaudio/downloads/releases/download/console-control-{CC_VERSION}/Console-Control-{CC_VERSION}-Mac.dmg",
    },
    "show-recorder": {
        "version": CR_VERSION,
        "mac": f"https://github.com/dylanmaudio/downloads/releases/download/show-recorder-{CR_VERSION}/Console-Recorder-{CR_VERSION}-Mac.dmg",
    },
    # Mitrokicks 1.1.0, Mac and Windows (DEV: ROADMAP, 14 Dec 2026). Latest Builds' "Mitrokicks
    # 1.1.0 MAC.dmg" (sha256 d468c06f…5db8) and "WIN.exe" (24357238…e8261), renamed on the
    # downloads repo's pattern. The release is made only on the operator's word.
    "mitrokicks": {
        "version": "1.1.0",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/mitrokicks-1.1.0/Mitrokicks-1.1.0-Mac.dmg",
        "win": "https://github.com/dylanmaudio/downloads/releases/download/mitrokicks-1.1.0/Mitrokicks-1.1.0-Windows.exe",
    },
    # Time Code Tool 1.5.0, Mac and Windows (operator, 4 Dec 2026: "upload the new
    # version v1.5"). 1.4.2's release has the Mac file only.
    "time-code-tool": {
        "version": "1.5.0",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/time-code-tool-1.5.0/Time-Code-Tool-1.5.0-Mac.dmg",
        "win": "https://github.com/dylanmaudio/downloads/releases/download/time-code-tool-1.5.0/Time-Code-Tool-1.5.0-Windows.exe",
        "earlier": [{"version": "1.4.2", "mac": "https://github.com/dylanmaudio/downloads/releases/download/time-code-tool-1.4.2/Time-Code-Tool-1.4.2-Mac.dmg"}],
        # Paddle keys from 5 Dec (Store thread); 1.4.2 checks keys with Lemon Squeezy only.
        "earlier_note": "Keys bought from 5 December 2026 need 1.5.0 or later.",
    },
    # Release day (probably 9 Dec 2026): Console Bridge 1.5.0, Talk Light and Pilot Tone
    # 1.4.0, Mac and Windows. Tags and file names from STRATEGY: Downloads (6 Dec);
    # take the final names from it on the day (brief website-release-day-dec-2026 §1).
    # Console Bridge keeps the midi-bridge slug, so its tag does too.
    "midi-bridge": {
        "version": "1.5.0",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/midi-bridge-1.5.0/Console-Bridge-1.5.0-Mac.dmg",
        "win": "https://github.com/dylanmaudio/downloads/releases/download/midi-bridge-1.5.0/Console-Bridge-1.5.0-Windows.exe",
        # DEV: ROADMAP, matched to the CHANGELOG (brief §1).
        "win_note": ("Using Talk Light Trigger or Pilot Tone Trigger on Windows? Update them to 1.4.0 too. "
                     "Version 1.3.0 looks for the bridge under its old name: it connects as usual while Console "
                     "Bridge is running, but when it isn&rsquo;t, it says the bridge isn&rsquo;t installed and offers "
                     "the download instead of Open."),
    },
    "talk-light-trigger": {
        "version": "1.4.0",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/talk-light-trigger-1.4.0/Talk-Light-Trigger-1.4.0-Mac.dmg",
        "win": "https://github.com/dylanmaudio/downloads/releases/download/talk-light-trigger-1.4.0/Talk-Light-Trigger-1.4.0-Windows.exe",
    },
    "pilot-tone-trigger": {
        "version": "1.4.0",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/pilot-tone-trigger-1.4.0/Pilot-Tone-Trigger-1.4.0-Mac.dmg",
        "win": "https://github.com/dylanmaudio/downloads/releases/download/pilot-tone-trigger-1.4.0/Pilot-Tone-Trigger-1.4.0-Windows.exe",
    },
}
# The day the first app's files went up (e.g. "3 December 2026"): the privacy
# page's "Updated" date once DOWNLOADS has an entry.
DOWNLOADS_SINCE = "4 December 2026"
DOWNLOADS_REPO = "https://github.com/dylanmaudio/downloads"

# The betas' files, on GitHub Releases like DOWNLOADS, in place of the $0 Lemon
# Squeezy checkouts (operator, 8 Dec 2026: "depends if we can update the betas
# to be hosted on the new site. I wont bother if its Lemon Squeezy"; ROADMAP and
# MARKETING MANAGER, 8 Dec). Each gets an unlisted page, /download/<slug>-beta/
# (build_download.py): the one address testers are given. The beta page's
# Download button goes there, or opens the sign-up form (kind "beta") when
# LIST_KINDS has "beta"; the licence service's beta email links the same page
# (Store, 82fbfc7a), so a new build only changes this dict. "bridge": the
# second download, either a DOWNLOADS slug (its download page) or its own files.
# URLs from STRATEGY: Downloads (8 Dec, drafts, Mac only; tags are the version as
# the app reports it). Console Bridge: 1.5.0's download page, since this goes up
# after release day; beta.9 (midi-bridge-1.5.0-beta.9/Console-Bridge-1.5.0-beta.9-Mac.dmg)
# is the same code with a beta label (ROADMAP, 8 Dec), for use only before 1.5.0 is live.
BETAS = {
    "console-control": {
        "version": "0.4.4", "released": "2026-12-07", "page": "/cc-beta",
        "until": "1 January 2027", "os": "macOS 11 or later &middot; Apple Silicon and Intel",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/console-control-0.4.4-BETA/Console-Control-0.4.4-BETA-Mac.dmg",
        "bridge": "midi-bridge", "bridge_why": "every cue reaches the console through it",
    },
    "show-recorder": {
        "version": "0.3.4", "released": "2026-12-07", "page": "/cr-beta",
        "until": "1 January 2027", "os": "macOS 11 or later &middot; Apple Silicon and Intel",
        "mac": "https://github.com/dylanmaudio/downloads/releases/download/show-recorder-0.3.4-BETA/Show-Recorder-0.3.4-BETA-Mac.dmg",
        "bridge": "midi-bridge", "bridge_why": "the console&rsquo;s names, colours and scenes come through it",
        # Console Recorder's old name, said once on its beta download page through January
        # (MARKETING MANAGER, 8 Dec 2026, as Console Bridge does with MIDI Bridge).
        "formerly": "Show Recorder",
    },
}


# Betas that ended with their 1.0 (the launch, operator 14 Dec 2026: "3. yes redirect"):
# their /download/<slug>-beta/ pages redirect to the 1.0 download pages (build_redirects),
# and build_download stops writing them.
BETA_ENDED = {"console-control", "show-recorder"}


def beta_download_page(slug):
    """/download/<slug>-beta/: where a beta's Download button and its email go."""
    return f"/download/{page_slug(slug)}-beta/" if slug in BETAS else None


def beta_bridge(slug):
    """The beta's second download as (label, href): a DOWNLOADS app's own
    download page, or the bridge build's file."""
    b = BETAS[slug]["bridge"]
    if isinstance(b, str):
        return f"{PRODUCTS[b]['name']} {DOWNLOADS[b]['version']}", download_page(b)
    return f"{b['name']} {b['version']}", b.get("mac") or b.get("win")


# The address an app's pages live at, where it differs from its slug. The slug
# stays the app's id everywhere else: PRODUCTS, CHECKOUT, the update manifest
# (updates/<slug>.json, /update/<slug>/), the sign-up form's product. MIDI Bridge
# became Console Bridge on its 1.5.0 release day (operator, 1 Dec 2026; brief
# website-release-day-dec-2026 §2): its pages moved to /products/console-bridge/
# and /download/console-bridge/, and the old addresses redirect (build_redirects).
# Show Recorder became Console Recorder (operator, 8 Dec 2026, #886: "any web address SR or
# show-recorder redirect to the new pages"): /products/console-recorder/ and
# /download/console-recorder-beta/, its beta page /cr-beta (build_sr_beta), its guides
# console-recorder-*.pdf; the old addresses redirect. The id stays show-recorder.
PAGE_SLUG = {"midi-bridge": "console-bridge", "show-recorder": "console-recorder"}


def page_slug(slug):
    """The path segment of an app's product and download pages."""
    return PAGE_SLUG.get(slug, slug)


# The tips videos (MARKETING MANAGER, 9 Dec 2026; operator: "yes update it ready to go for
# the Dec 15 launch"; dylanmaudio-marketing briefs/tips-on-the-website.md). YouTube hosts
# them as Shorts; the site shows them on /tips/ (build_tips.py) and in a Tips row on the
# app's product page, as tall cards that swap in the youtube-nocookie player on a press,
# so nothing loads from YouTube until then. One entry per tip, in series order:
#   app      the app's id (a PRODUCTS key)
#   n        its number in that app's series
#   title    and line: from the video's post copy (briefs/reels/02 Social copy.md)
#   youtube  the Short's id, or None. AN ENTRY WITH NO ID DOESN'T RENDER, so the list can
#            go up before the uploads; with none rendering there's no /tips/ page, link,
#            short link or sitemap entry at all.
#   length   as shown on the card, "0:54"
#   cover    a 9:16 still under assets/ (the build fails if a rendering tip's is missing)
TIPS = [
    dict(app="console-control", n=1, title="How it connects",
         line="Where the timecode goes, from the playback rig to Console Control, and how the cues get back "
              "to the console.",
         youtube="9yTyQnRRxrM", length="0:54", cover="tips/console-control-1.jpg"),
    dict(app="console-control", n=2, title="Session setup in under a minute",
         line="Import a show&rsquo;s multitrack, and Console Control lays out the songs and maps the tempo "
              "from the click.",
         youtube="pCVrrbONC0A", length="1:15", cover="tips/console-control-2.jpg"),
    dict(app="console-control", n=3, title="Navigating, placing markers, and console chase",
         line="Map the show with markers and regions, jump anywhere with a key, and chase brings the console "
              "to the right state wherever you land.",
         youtube="7PFSxz621x0", length="1:16", cover="tips/console-control-3.jpg"),
    dict(app="console-control", n=4, title="Creating automation tracks from the console&rsquo;s settings",
         line="Add tracks one at a time or as a range, or let Sync from Console read the channels from your "
              "console and bring them in as tracks, ready to automate.",
         youtube="oS7y92DQ7wQ", length="1:06", cover="tips/console-control-4.jpg"),
    dict(app="console-control", n=5, title="Shortcut keys that program the show",
         line="U for unity, I for &minus;inf, V for any level, M and Shift-M for mutes, S for a scene or snapshot "
              "and A for an Action or Macro, on one track or sixteen at once, and on a Stream Deck too.",
         youtube="O-ps3C5fjsE", length="1:02", cover="tips/console-control-5.jpg"),
    # Console Recorder keeps the show-recorder id. Its "Console Recorder Tips" playlist, not
    # the old "Show Recorder Tips" one (MARKETING MANAGER, 18 Dec 2026).
    dict(app="show-recorder", n=1, title="A new session from the console",
         line="Connect through Console Bridge, choose New Session &rsaquo; Start From the Console, and Console "
              "Recorder reads every input channel&rsquo;s name, finds the stereo pairs and lists the desk&rsquo;s "
              "mixes for you to tick.",
         youtube="wpvR5cLVhzA", length="1:10", cover="tips/console-recorder-1.jpg"),
]


def tips_for(slug=None):
    """The tips that render (they have a YouTube id), for one app or all, in series order."""
    out = [t for t in TIPS if t["youtube"] and (slug is None or t["app"] == slug)]
    for t in out:
        if not (ROOT / "assets" / t["cover"]).exists():
            raise SystemExit(f"tips: {t['app']} tip {t['n']} has a YouTube id but no cover at assets/{t['cover']}")
    return sorted(out, key=lambda t: (list(PRODUCTS).index(t["app"]), t["n"]))


def tips_live():
    return bool(tips_for())


def tips_foot_link():
    """The footer's Tips link, only once a tip renders."""
    return '<a href="/tips/">Tips</a>' if tips_live() else ""


def product_page(slug):
    """/products/<page slug>/ for an app."""
    return f"/products/{page_slug(slug)}/"


def download_page(slug):
    """/download/<page slug>/ once that app's files are hosted, else None."""
    return f"/download/{page_slug(slug)}/" if slug in DOWNLOADS else None

# Which buttons the form takes over. Get notified first (operator, 1 Dec:
# "Lets go option 2", for Show Recorder): it needs no file. "free" and
# "trial" take over an app's button only once DOWNLOADS has its files (so the
# email carries the download); an app without them keeps its old link, or its
# download page with neither kind here.
LIST_KINDS = {"notify", "trial", "free", "beta"}   # trial from TCT 1.5.0 (operator, 3 Dec: "email form first - prior to download"); free from Console Bridge 1.5.0 (operator, 5 Dec: "Any trial or free download requires an email address"); beta from 8 Dec (operator: "yes beta downloads must ask for an email", via MARKETING MANAGER)
# "beta": the beta pages' Download button opens the sign-up form for the beta (kind "beta");
# without it, the button links the beta's download page (/download/<app>-beta/).
# The sign-up form's optional "Your console" question (operator OK'd, 6 Dec 2026;
# brief website-release-day-dec-2026 §4): sent as `console`, the slug only, never
# the label; /subscribe ignores a value it doesn't know. On every sign-up kind.
# Empty = the form doesn't ask. The service side deploys on 8 Dec: if it doesn't,
# set this to () before the push.
LIST_CONSOLES = (
    ("dlive", "Allen &amp; Heath dLive"),
    ("avantis", "Allen &amp; Heath Avantis"),
    ("sq", "Allen &amp; Heath SQ / SQ+"),
    ("qu", "Allen &amp; Heath Qu"),
    ("wing", "Behringer WING"),
    ("digico", "DiGiCo SD / Quantum"),
    ("lv1", "Waves LV1"),
    ("yamaha", "Yamaha"),
    ("midas-x32", "Midas M32 / Behringer X32"),
    ("other", "Another console"),
    ("none", "I don&rsquo;t mix on a console"),
)
# The products /subscribe accepts (its contract, 1 Dec 2026). A page whose
# slug isn't here keeps its old links even with the form on.
LIST_PRODUCTS = {"midi-bridge", "talk-light-trigger", "pilot-tone-trigger", "time-code-tool",
                 "console-control", "show-recorder", "mitrokicks", "companion"}
CAL_EMBED   = ("https://calendar.google.com/calendar/appointments/schedules/"
               "AcZssZ0Prpa4yII9D6-eGZGCb-r9gg77xCxOY7JvN0Ds3sARHqH1IINad7mVj0CnI7B6Bieymq1_PFd-?gv=true")
WEB3FORMS_KEY = "d869112c-0f00-4e71-99bb-8bcd1cfe9bf2"

# Lemon Squeezy checkout URLs (per product).
CHECKOUT = {
    "midi-bridge": f"{STORE_URL}/checkout/buy/77778860-577c-4fc6-9f84-59e78db1539b",
    # Console Control "COMING SOON": a $0 product with email marketing on — the
    # notify-me list for the launch (operator, 27 Sept 2026). Nothing to download.
    "console-control-notify": f"{STORE_URL}/checkout/buy/978cd546-2a2f-442e-8c7b-a6f98c1d3515",
    # Console Control BETA: a hidden $0 product that serves the current beta build
    # (dylanmaudio-marketing briefs/console-control-beta-distribution.md). Given
    # to testers only, from the unlisted beta page at /cc-beta (build_beta.py).
    "console-control-beta": f"{STORE_URL}/checkout/buy/c180fa12-d24c-4b2f-a8d2-817cd81d68e4",
    # Show Recorder's beta download (Lemon Squeezy 1434684, the testers' free
    # product, which never unlocks; operator, 23 Oct 2026): /sr-beta's button.
    "show-recorder-beta": f"{STORE_URL}/checkout/buy/acb6ee1d-a737-499e-9ff8-6f5dcaccad4f",
    # Talk Light Trigger: two variants (licence 2024669, free trial 2006006); validated 23 Sept.
    "talk-light-trigger": f"{LICENCE_URL}/buy/talk-light-trigger",
    "talk-light-trigger-trial": f"{STORE_URL}/checkout/buy/5700dc17-83ae-4e2a-8534-29eaddbf51b6?enabled=2006006",
    # Pilot Tone Trigger: two variants (licence 2019975, free trial 2013072); validated 23 Sept.
    "pilot-tone-trigger": f"{LICENCE_URL}/buy/pilot-tone-trigger",
    "pilot-tone-trigger-trial": f"{STORE_URL}/checkout/buy/f1b17f98-2bed-4bef-be31-bf1f0cfb2c5d?enabled=2013072",
    # Time Code Tool: the store product has two variants; `?enabled=<variant>`
    # restricts the checkout to one of them (licence 2024673, free trial 2013074).
    "time-code-tool": f"{LICENCE_URL}/buy/time-code-tool",
    # Mitrokicks, $10 (DEV: Store and licence service, 14 Dec 2026: the live checkout).
    "mitrokicks": f"{LICENCE_URL}/buy/mitrokicks",
    "time-code-tool-trial": f"{STORE_URL}/checkout/buy/52a61e9a-34cd-4ee7-88ca-c859e14fd365?enabled=2013074",
    # Bundles
    "dlive-menubar": f"{LICENCE_URL}/buy/dlive-menubar",  # TLT+PTT (+free Bridge)
    "all-menubar": f"{LICENCE_URL}/buy/all-menubar",    # + Time Code Tool
    # The launch (DEV: Store and licence service, 14 Dec 2026: final slugs). Paddle switches
    # the prices itself at 2027-02-01 12:00 UTC: Console Control to $279, and the
    # bundle's link to /products/console-control/. The links stay as they are, but the
    # site's words don't: on Mon 1 Feb "$199 until 31 January, then $279" becomes "$279"
    # (Console Control's launch dict: price, card; its FAQ and seo_desc), the hero line
    # becomes "Try it free, with up to five cues of each type. $279, or $89 for a month.
    # For Mac." and its buy price "$199" becomes "$279" (the touch row's "Buy Console
    # Control — $279"; the copy bank, "The top of each product page"), and
    # LAUNCH_BUNDLE comes out (MARKETING MANAGER's back-plan, 1 Feb 2027).
    "console-control": f"{LICENCE_URL}/buy/console-control",
    "console-control-month": f"{LICENCE_URL}/buy/console-control-month",
    "console-recorder": f"{LICENCE_URL}/buy/console-recorder",
    "launch-bundle": f"{LICENCE_URL}/buy/launch-bundle",
}

# The launch day (day 2 of the release): the date the pricing page says it was
# updated. Set it to the real day before the launch push goes up.
LAUNCH_DAY = "18 December 2026"

# The Launch Bundle's line (operator, 14 Dec 2026, the copy bank's launch section):
# the pricing page, and under both buy boxes. Ends 31 January; take it out then.
LAUNCH_BUNDLE = dict(
    name="Launch Bundle", price="$279", was="$307", until="31 January",
    line=("<b>Launch Bundle: $279 until 31 January.</b> Console Control, Console Recorder and Time Code Tool, "
          "with a key for each. Bought separately they&rsquo;re $307, and $387 once the launch price ends."),
    key="launch-bundle")

# Discord glyph (inline SVG, uses currentColor).
DISCORD_SVG = ('<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true">'
               '<path d="M20.317 4.369A19.79 19.79 0 0 0 15.885 3c-.21.375-.45.882-.617 1.283a18.27 18.27 0 0 0-5.535 0'
               'A12.6 12.6 0 0 0 9.11 3 19.74 19.74 0 0 0 4.677 4.37C1.9 8.48 1.14 12.49 1.52 16.44a19.9 19.9 0 0 0 '
               '6.05 3.06c.49-.67.925-1.38 1.3-2.13-.716-.27-1.4-.605-2.045-.998.171-.126.34-.257.5-.39a14.2 14.2 0 0 0 '
               '12.35 0c.163.14.332.27.5.39-.646.394-1.333.728-2.048.998.375.75.81 1.46 1.3 2.13a19.87 19.87 0 0 0 '
               '6.053-3.06c.447-4.58-.766-8.55-3.212-12.07ZM8.02 14.01c-1.183 0-2.157-1.085-2.157-2.42 0-1.336.955-2.42 '
               '2.157-2.42 1.21 0 2.176 1.094 2.157 2.42 0 1.335-.955 2.42-2.157 2.42Zm7.96 0c-1.182 0-2.156-1.085-2.156-2.42 '
               '0-1.336.955-2.42 2.157-2.42 1.21 0 2.176 1.094 2.157 2.42 0 1.335-.946 2.42-2.157 2.42Z"/></svg>')

# Tax on top of every price (operator, 14 Dec 2026: "Tax on top, all"; Store switched the
# Paddle prices to external tax that night). The line is MARKETING MANAGER's, word for word:
# once on the pricing page and in each paid app's buy box, nowhere else; prices stay as written.
TAX_LINE = "Prices in US dollars. Local tax is added at checkout where it applies."

# --- Products (drives the per-product pages) --------------------------------
# youtube = None until an intro video exists (then set the 11-char video id).

# status: "free" | "coming" | "buy". store = checkout URL or None.
PRODUCTS = {
    "console-control": dict(
        # Announced 26 Sept 2026: public as coming, never for sale; no price or
        # date until the operator sets them. Name under review — a rename lands
        # at launch (keep this slug and redirect, or add a redirect from it).
        # Copy: dylanmaudio-marketing copy/app-descriptions.md (Console Control)
        # and briefs/console-control-copy-draft.md; the origin story from
        # copy/how-i-use-it.md.
        # Out from the launch (day 2 of the release, operator 13-14 Dec 2026): the copy bank's
        # launch section, "The website's lines". No Windows on either app's page.
        name="Console Control", abbr="", tag="Out now", when="in December", accent="blue",
        icon="console-control.png", affiliated=True, status="buy", store=CHECKOUT["console-control"], youtube=None,
        # gallery off at the launch: assets/cards/console-control/01-ui.png says "Coming in December"
        # and "dLive first · more consoles on the way". Back on with a re-render.
        video=False, gallery=False, manual=False, price="$199",
        launch=dict(
            price="<b>$199</b> until 31 January, then $279. Yours to keep, with new consoles as free 1.x updates.",
            also="Or <b>$89 for a month</b>, which counts toward owning. The month starts when you first activate it.",
            lines=["Works with the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, through the free Console Bridge.",
                   "Try it without a key: build a show with up to five cues of each type, every one sent to your "
                   "console in full. A bigger show opens, edits and saves, and needs a licence to send."],
            buy=[("Buy Console Control", "console-control", "$199"), ("Buy a month", "console-control-month", "$89")],
            # The line above the hero's buttons, and the touch row's "Email me the Mac download" (the
            # copy bank's "The top of each product page", MARKETING MANAGER, 26 Dec 2026).
            hero=("Try it free, with up to five cues of each type. $199 until 31 January, then $279, "
                  "or $89 for a month. For Mac."),
            foot=("Mac, Apple Silicon and Intel. Paddle runs the checkout, so your receipt and card statement say "
                  "Paddle. Refunds within 30 days, or 14 on a month."),
            card="$199 until 31 January, then $279"),
        seo_title="Console Control — timecode show automation for your console",
        seo_desc=("Complete console automation programmed on a timeline, locked to timecode or fired from a "
                  "cue list. $199 until 31 January, then $279. Try it without a key."),
        tagline="Complete console automation programmed on a timeline, locked to timecode or fired from a cue list.",
        lead=("Every fader, mute, Scene, Action and send, programmed on a timeline against your show&rsquo;s own "
              "audio and fired exactly when the show gets there. Drop in anywhere and the desk is right. "
              "Works with the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and "
              "Quantum, and the Waves LV1, through the free Console Bridge."),
        features=[
            "Set up from the console: Sync from Console reads your channel names from the desk, plus colours, scene names and Actions, console by console",
            "Console cues, on a timeline: faders with ramps, mutes, Scenes, Actions and sends, against timecode or via a cue list",
            "Import a live recording and every track lands at its real timecode — a whole set in under a minute",
            "A tempo map from your click in seconds; snap cues to the beat",
            "Chase: locate anywhere and the console conforms",
            "Preflight before doors, Show Mode during, Panic always",
            "Works with Console Bridge, Time Code Tool and your Stream Deck",
        ],
        specs=["timeline", "timecode", "show automation", "chase", "multi-console"],
        glance=[("Platform", "Mac, macOS 11+"), ("Chip", "Apple Silicon &amp; Intel"), ("Consoles", "dLive, Avantis, SQ, Qu, WING, DiGiCo SD &amp; Quantum, LV1"),
                ("Without a key", "Five cues of each type")],
        longform=dict(
            story=dict(kicker="Why I built it", paras=[
                "I&rsquo;ve been automating cues on the dLive for years &mdash; first from QLab, then from Reaper as "
                "the shows got bigger. For music, a timeline makes far more sense than a cue list: punching in "
                "timecode by hand is fine for a dozen cues and punishing for hundreds, and nudging or relocating "
                "a run of them is worse.",
                "Reaper is the tool that made this possible. I was recalling a Scene for every move, until I had "
                "hundreds of Scenes whose only job was to move one fader a little. So I went into the dLive&rsquo;s "
                "MIDI manual, down to the NRPN messages, and wrote a script that turned a simple cue into a fader "
                "move &mdash; then a plugin per track, one for each console channel, that pulled the channel names "
                "and colours from the desk. On one project I programmed over a thousand cues in a few days.",
                "In the end I&rsquo;d scripted more features than I was using of the DAW itself, so it became its "
                "own app: quick to install, fast to program and light &mdash; the same session runs at about a third "
                "of the CPU Reaper needs (3% against 10%, on a Mac mini M4). That app is Console Control.",
            ]),
            what=dict(kicker="In detail", items=[
                ("Console cues, on a timeline.",
                 "Faders with ramps, mutes, Scenes, Actions and sends &mdash; mute groups too &mdash; against "
                 "timecode or via a cue list: LTC or MTC from any interface, the app&rsquo;s own clock while you "
                 "program, or GO when the show has no timecode. Cues sit at timecode, not bars, "
                 "so a vamp or a dropped click moves nothing."),
                ("Bring the show in and program against it.",
                 "Record your reference through the virtual audio device, or import a whole set from a live "
                 "recording: the LTC decoder places every track at its real timecode &mdash; four one-hour files in "
                 "under a minute. Reference audio is locked in place by default, so nothing moves by accident."),
                ("A tempo map without touching a file.",
                 "Import or record a click and it maps the tempo in seconds &mdash; no warping, no moving audio "
                 "&mdash; so markers and cues snap to a beat grid while everything stays on timecode."),
                ("Set up from the console.",
                 "Sync from Console reads the channel names from the connected desk, so you program with the names "
                 "already on it. It does that on the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, "
                 "through the free Console Bridge. Colours come across from the dLive, Avantis, SQ, WING and "
                 "LV1. On the dLive and the DiGiCo it reads the scene names too, and the desk&rsquo;s Actions "
                 "(Macros on a DiGiCo)."),
                ("Any channel, any parameter.",
                 "Add a track for any input, aux, FX send or return, DCA, group, master or matrix for fader and mute "
                 "control, and send lanes for deeper automation. A cue is an absolute value &mdash; &ldquo;fader to "
                 "&minus;6&nbsp;dB&rdquo; &mdash; so the desk lands in the same state whatever came before."),
                ("Fades, multi-select, nudge, relocate.",
                 "A transition between two cues is a duration and a curve. Select a run of cues and drag them, nudge "
                 "by your own increment, or move the lot when the show changes."),
                ("Drop in anywhere and the desk is right.",
                 "Chase works out what every lane should be at the playhead and sends it &mdash; one Scene per track, "
                 "not every Scene in between &mdash; so a cold locate into the second chorus lands the console "
                 "correctly. Switch chase off per lane, or leave it off and Conform Console when you choose. Only "
                 "what you&rsquo;ve automated is touched; everything else stays as the engineer set it."),
                ("Timecode glitches don&rsquo;t reach the console.",
                 "It freewheels through dropouts, starts only on valid timecode, and a single bad frame can&rsquo;t "
                 "move the playhead or the desk."),
                ("Built for show day.",
                 "Preflight runs every check at once and says what&rsquo;s wrong in words; Show Mode locks editing "
                 "behind a large timecode display with status and upcoming cues; Panic is always one press away."),
                ("Automate what&rsquo;s beside the console too.",
                 "Aux MIDI lanes drive external software &mdash; Waves SoundGrid, LiveProfessor and the like &mdash; "
                 "with example maps included."),
                ("Start from what you have.",
                 "Import a Reaper project or a MIDI show as a starting point, and export audio &mdash; with "
                 "generated timecode in the render &mdash; for any rig that chases."),
                ("Works with the apps you already have.",
                 "Every cue reaches the console through the free <a href=\"/products/console-bridge/\">Console Bridge</a>, "
                 "which holds the one connection to the desk and names each cue in its monitor. Console Control "
                 "chases <a href=\"/products/time-code-tool/\">Time Code Tool</a> over LTC or MTC &mdash; no cables on "
                 "the same Mac &mdash; and every keyboard shortcut is a Stream Deck key through the free "
                 "<a href=\"/products/companion/\">Companion module</a>, with sync lock and chase fed back."),
            ]),
            who=dict(kicker="Who it&rsquo;s for", paras=[
                "FOH and monitor engineers running timecode shows; playback and show-control operators; theatre and "
                "touring productions with hundreds of console moves; anyone who has hit the ceiling of a cue list "
                "&mdash; or of a DAW session full of Scenes that each move one fader.",
            ]),
            faq=dict(kicker="Questions", items=[
                ("What does it cost?",
                 "$199 until 31 January, then $279: yours to keep, with new consoles as free 1.x updates. Or $89 "
                 "for a month, which counts toward owning; the month starts when you first activate it, and buying "
                 "another with the same email adds a month. Paddle runs the checkout, so your receipt and card "
                 "statement say Paddle. Refunds within 30 days, or 14 on a month."),
                ("Can I try it first?",
                 "Yes, without a key: build a show with up to five cues of each type, every one sent to your "
                 "console in full. A bigger show opens, edits and saves, and needs a licence to send."),
                ("Which consoles does it work with?",
                 "The Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and "
                 "the Waves LV1, through the free Console Bridge. Tell me which desk you&rsquo;d like next, in the Discord or through the contact form."),
                ("Do I need a console to program?",
                 "No. On the internal clock you move the playhead yourself and program against your reference audio; "
                 "the console only needs to be there when you run the show."),
                ("What happens if the app quits mid-show?",
                 "Nothing more is sent, so the console stays exactly where it was."),
                ("What if timecode drops out?",
                 "It freewheels through short dropouts and only starts on valid timecode, and a single bad frame "
                 "can&rsquo;t move the playhead or the console."),
                ("Does it replace Scenes?",
                 "No &mdash; it fires them, and does the small moves you&rsquo;d otherwise build a Scene for. When you "
                 "locate, it recalls one Scene per track, not every Scene in between."),
                ("How does it talk to the console?",
                 "Through the free Console Bridge, which holds the one network connection to the desk. Your DAW, the other "
                 "dylanmaudio apps and Companion share it, and Console Bridge&rsquo;s monitor shows every cue Console "
                 "Control sends under its own name."),
                ("Can I bring my Reaper sessions in?",
                 "Yes: import a Reaper project (RPP) or a MIDI show as a starting point."),
                ("Which Macs?",
                 "Apple Silicon and Intel Macs, on macOS 11 or later. The virtual audio device it installs needs "
                 "macOS 13 or later."),
            ]),
        ),
    ),
    "show-recorder": dict(
        # Announced 28 Nov 2026 (operator): "Show Recorder coming in December" on the
        # site — a month, no day; still no price (copy bank rules below).
        # Copy: dylanmaudio-marketing copy/app-descriptions.md, "Show Recorder",
        # refreshed 6 Nov against the 0.2.15 beta's CHANGELOG — its rules: any
        # console, never dLive-only (names, colours and scenes: the dLive
        # first); "no paid upgrades" is the headline promise; no price, no
        # date; LiveTrax never named; the free 8-track mode and Stream Deck not
        # said yet; Apple Silicon and Intel, Mac first, Windows to follow (operator, 28 Nov 2026; was
        # Apple Silicon only) (apps
        # repo CLAUDE.md); no plugin hosting, so the "DAW" line is answered in
        # the FAQ. The tagline is the headline on the Reels' end card too
        # (briefs/show-recorder-reels.md §3) — change both together.
        # Get notified: CHECKOUT["show-recorder-notify"] once the $0 COMING SOON
        # product exists (copy/store-pages.md); until then the Discord.
        # Out from the launch (operator, 13-14 Dec 2026), as Console Control.
        name="Console Recorder", abbr="", tag="Out now", when="in December", accent="red", hue="sr",
        icon="show-recorder.png", affiliated=True, status="buy", store=CHECKOUT["console-recorder"], youtube=None,
        price="$39",
        launch=dict(
            price="<b>$39</b>, and every later version is free.",
            lines=["Without a key it records up to 8 tracks, and everything else works in full: playback, editing, "
                   "the mixer, mastering and export."],
            buy=[("Buy Console Recorder", "console-recorder", "$39")],
            hero="Record up to 8 tracks free, with no key. $39 for more, and every later version is free. For Mac.",
            foot=("Mac, Apple Silicon and Intel. Paddle runs the checkout, so your receipt and card statement say "
                  "Paddle. Refunds within 30 days."),
            card="$39"),
        # gallery off from the rename (MARKETING MANAGER, 9 Dec): assets/cards/show-recorder/01-ui.png
        # shows "Show Recorder" in the title bar and its badge. Back on with the renamed build's re-render.
        video=False, gallery=False, manual=False,
        seo_title="Console Recorder (formerly Show Recorder) — the DAW for live sound: multitrack recording and mastering",
        seo_desc=("A DAW built for live sound: every channel from any console to its own file, the 2-track mastered "
                  "as it records, and a virtual soundcheck. $39, and every later version is free."),
        # The two headings the operator chose (6 Nov 2026) and locked in (7 Nov): "a DAW, specifically
        # for live sound" and the mastering chain on the 2-track.
        # 1 Dec 2026 (operator, December announce cards): the headline, then the operator's own
        # subtitle; "Your 2-track, mastered by the time the show ends" moved to the features.
        tagline=("The DAW built for live sound. A robust record and playback solution with direct console "
                 "integration, and in-built mix post-processing."),
        lead=("Console Recorder (formerly Show Recorder) is a DAW built for live sound. Every channel from any console "
              "records to its own file, "
              "through any interface the Mac sees, and it&rsquo;s built to be robust for the whole show. The "
              "desk&rsquo;s 2-track and the crowd mics run through a full mastering chain as the show records, so "
              "the mix is mastered and ready to hand over seconds after you press Stop. Then edit, find the songs, "
              "export the stems, and play the night back through the desk for tomorrow&rsquo;s virtual soundcheck. "
              "One licence covers every future version: no paid upgrades."),
        features=[
            # The December cards' five, in their order (operator, 1 Dec 2026); the rest follow.
            "Set up from the console: your input list and its channel names (and their colours, console by "
            "console), in sync with the desk; its mixes recorded on a separate Sub-Mixer interface; and its "
            "scene recalls as markers (the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, through the free Console Bridge)",
            "Every channel to its own file: from any console, through Dante, MADI, SoundGrid, USB or your interface of choice",
            "Your 2-track, mastered by the time the show ends: a killer mastering chain, built in, live as you "
            "record or offline after the show",
            "Built to be robust: disk-time warnings, a pre-record buffer, a redundant copy, crash recovery, "
            "and every dropout marked",
            "Sample-rate conversion on the fly: record and play back at 48 kHz on a 96 kHz interface, for half the disk space",
            "Edit like a DAW: split, trim, slip, clip gain, ripple-delete a song",
            "Virtual soundcheck: every track back out where it came in",
            "Find Songs, then the mix and stems per song, loudness and true peak measured",
            "Timecode in and out: every night of a run lines up on one timeline",
            "No paid upgrades: one licence, two Macs, every future version",
        ],
        specs=["DAW for live sound", "multitrack", "mastering", "virtual soundcheck", "any console"],
        glance=[("Platform", "Mac, macOS 11+"), ("Chip", "Apple Silicon &amp; Intel"), ("Consoles", "Any"),
                ("Upgrades", "Free, every version"), ("Without a key", "Up to 8 tracks")],
        longform=dict(
            what=dict(kicker="In detail", items=[
                ("Board tapes that don&rsquo;t sound like board tapes.",
                 "The desk&rsquo;s 2-track (or your own mix of the multitrack), with the crowd mics blended in on "
                 "their own Ambient Bus, through a real mastering chain: a 24-band mix EQ with dynamic bands and "
                 "linear phase, a mix compressor with optical and discrete thresholds and a transformer stage, tape "
                 "saturation, a clipper, and a limiter with eight styles and true peak. Switch on Render the mix "
                 "during each take and it&rsquo;s mastered as the show records, a second or so behind: WAV, MP3 or "
                 "both, ready seconds after Stop. The recording itself is never touched. Point the export folder at "
                 "Dropbox, iCloud Drive or Google Drive and the mix is on its way to the band before the "
                 "truck&rsquo;s loaded."),
                ("Every channel, from any console.",
                 "Every armed track records to its own file &mdash; Broadcast WAV, or lossless FLAC at a fraction "
                 "of the disk &mdash; through Dante, MADI, SoundGrid, USB or any audio interface the Mac sees, "
                 "whatever the desk."),
                ("Your recording&rsquo;s sample rate, not the network&rsquo;s.",
                 "A 96&nbsp;kHz Dante network doesn&rsquo;t have to mean 96&nbsp;kHz files. Switch on Sample rate "
                 "conversion and Console Recorder records at the rate you choose, from 44.1 to 192&nbsp;kHz, converted "
                 "on the fly as it records, while the interface and the rest of the network stay exactly where they "
                 "are. Fifty channels of 24-bit audio at 96&nbsp;kHz is about 52&nbsp;GB an hour; at 48&nbsp;kHz "
                 "it&rsquo;s about 26. The top bar shows both rates &mdash; &ldquo;recording 48&nbsp;kHz &middot; "
                 "interface 96&nbsp;kHz&rdquo; &mdash; so there&rsquo;s no doubt what&rsquo;s on disk. If the "
                 "network&rsquo;s rate changes mid-show, say when a Dante clock master changes, the take splits "
                 "there and a new one carries on, with a marker saying where and how long the gap was. Leave it "
                 "off and a session simply runs at the interface&rsquo;s rate."),
                ("Built to be robust.",
                 "Before you start, it tells you how long the disk can record against the show&rsquo;s length, and "
                 "warns you before a FAT32 drive cuts a track short. Pre-record: missing the record button when the "
                 "set drops still captures the time beforehand. A redundant copy is recorded to a backup drive, "
                 "a take is recovered after a crash or a power cut, and every dropout is counted and marked where it "
                 "happened."),
                ("A DAW, built around the show.",
                 "A timeline that draws the waveforms as the take records. Split, trim and slip clips; set a "
                 "clip&rsquo;s gain, mute or polarity; ripple-delete a song or move it, every track with it. "
                 "Markers, regions, and undo for every edit. The Mixer and the mastering chain are heard live as you "
                 "set them, saved with the session and carried night to night, and the FOH meter reads loudness, "
                 "range, true peak and phase."),
                ("Play the night back out.",
                 "A virtual soundcheck: last night&rsquo;s show back through the desk, 1-to-1 with your record inputs. "
                 "Soundcheck mute and solo choose what reaches the desk, and playback can follow the show&rsquo;s "
                 "timecode."),
                ("Every song, found and exported.",
                 "Find Songs splits the 2-track at its gaps, a region per song. Export the mastered mix and the "
                 "stems for the show, each song or a selection, normalised to &minus;14&nbsp;LUFS or your own target "
                 "under a true-peak ceiling, with the loudness, range and true peak of every mix reported."),
                ("Timecode, built in.",
                 "Every take is placed at its timecode to the sample, so every night of a run lines up. Recording "
                 "can start when the code does; in playback, LTC and MTC go out for a desk or show controller to "
                 "chase, and MMC can play, stop and record."),
                ("Your desk&rsquo;s names, colours and scenes.",
                 "On a dLive, New Session from the console builds the session from the desk: every channel named "
                 "and coloured, stereo pairs joined, the desk&rsquo;s mixes ready to record as their own rows. Every "
                 "scene recalled during a take becomes a named marker, and Recall scenes in playback puts the desk "
                 "back in each song&rsquo;s scene. Names and scene markers work the same way on the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, "
                 "through the free <a href=\"/products/console-bridge/\">Console Bridge</a>, and colours on the "
                 "Avantis, SQ, WING and LV1 too."),
                ("Bring work in, take it anywhere.",
                 "Import Audio brings in WAV and FLAC, and Import Mix Settings is there too. Every recording opens in "
                 "Reaper and other DAWs as Broadcast WAV, or FLAC with its timecode tag."),
                ("No paid upgrades.",
                 "One licence, two Macs, this and every future version. It goes online only to activate, never "
                 "during a take."),
            ]),
            who=dict(kicker="Who it&rsquo;s for", paras=[
                "FOH engineers who record every night of a run; touring engineers who owe the band a mix after the "
                "show; house and festival engineers who virtual soundcheck before doors; churches recording every "
                "service; and anyone tired of paying again for a recorder they already own.",
            ]),
            faq=dict(kicker="Questions", items=[
                ("What does it cost?",
                 "$39, and every later version is free. Without a key it records up to 8 tracks, and everything "
                 "else works in full: playback, editing, the mixer, mastering and export. Paddle runs the checkout, "
                 "so your receipt and card statement say Paddle. Refunds within 30 days."),
                ("Which consoles does it work with?",
                 "Any. It records through any audio interface the Mac sees &mdash; Dante, MADI, SoundGrid, USB &mdash; "
                 "whatever the desk. Names and scenes come from the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, "
                 "through the free Console Bridge. Colours come from the dLive, Avantis, SQ, WING and LV1; the "
                 "DiGiCo SD and Quantum have none. The Avantis "
                 "sends no scene names, so its markers read &ldquo;Scene 1&rdquo;, &ldquo;Scene 2&rdquo; and so on."),
                ("Will upgrades cost extra?",
                 "No. One licence covers two Macs and every future version, with no upgrade fees."),
                ("What if it crashes, or the power goes, mid-show?",
                 "The take is recovered when the session next opens: everything written to disk is kept. With a "
                 "redundant copy recorded to a backup drive, a dead main drive doesn&rsquo;t lose the show either."),
                ("Do I have to record at my system&rsquo;s sample rate?",
                 "No. Record at 48&nbsp;kHz from a 96&nbsp;kHz system, converted as it records &mdash; half the "
                 "disk &mdash; and the interface&rsquo;s rate is never touched."),
                ("Is it a full DAW? Does it host plugins?",
                 "It&rsquo;s a DAW built around the live show: record, edit, mix, master and export. It doesn&rsquo;t "
                 "host plugins: the EQ, compressor, tape, clipper and limiter are built in, and the stems export to "
                 "any other DAW when you want one."),
                ("Does it need Console Bridge?",
                 "Only for the console features: names and colours, scene markers and recalling scenes in playback. "
                 "Recording, the mix and timecode need nothing else."),
                ("Which Macs?",
                 "Apple Silicon and Intel Macs, on macOS 11 or later."),
            ]),
        ),
    ),
    "mitrokicks": dict(
        # dylanmaudio's first plugin: a live drum trigger (AU, VST3, Standalone).
        # Coming in December at $10 (operator, 1 Dec 2026). Every claim is the
        # plugin README's (the livetrigger repo, 1.1.0); the headings are the
        # release post's (dylanmaudio-marketing store-assets/build_mitrokicks_assets.py,
        # operator, 30 Nov). The name (operator, 1 Dec): [M]itrokicks in everything
        # people read; Mitrokicks (capital M, the file names' spelling) where search
        # reads it, since brackets split the word: seo_title, seo_desc, seo_name. The
        # slug, the buy URL and the bundle id stay mitrokicks. The moustache joke is said once, as the post does. Not a console
        # app: nothing here is dLive- or console-specific. Windows (operator, 1 Dec:
        # "windows is built"): a 64-bit VST3 and a Standalone app, no AU, Windows 10
        # (1809) and 11 (livetrigger feature/windows-build, README and installer).
        # On sale (MARKETING MANAGER for the operator, 14 Dec 2026: possibly Tue 15 Dec, if
        # Bitfocus hasn't approved the Companion module by then). Buy needs CHECKOUT["mitrokicks"]
        # (Store) and Download needs DOWNLOADS["mitrokicks"] (ROADMAP); the build refuses
        # without them. youtube: the intro (operator, 14 Dec 2026, via MARKETING MANAGER;
        # public, 35 s), with its line under it; it goes up with the sale, not before.
        name="[M]itrokicks", seo_name="Mitrokicks", abbr="", tag="Out now", when="in December", accent="red", hue="mk",
        icon="mitrokicks.png", affiliated=False, status="buy", store=CHECKOUT.get("mitrokicks"), youtube="tJp-9JYvTDQ",
        video_line="A no-fuss, zero-latency sample trigger plugin, built for live sound.",
        video=True, gallery=True, manual=False, trial=True, price="$10", os="macOS 12+, Windows 10 and 11",
        seo_title="Mitrokicks \u2014 a live drum trigger plugin (AU, VST3) with zero latency",
        seo_desc=("A live drum trigger: VST3 and Standalone on Mac and Windows, AU on the Mac. Zero added "
                  "latency, velocity 1:1 in dB. $10, with full-featured 20-minute trial sessions."),
        tagline="A live drum trigger. Zero latency, no fuss.",
        lead=("My first plugin. A drum comes in, [M]itrokicks hears the hit and plays your sample &mdash; "
              "starting on the exact input sample that crosses the threshold, mid-buffer included, so it "
              "reports 0&nbsp;samples of latency to your host. Drop a sample on it, set the threshold, and it "
              "fires. One screen, one control for each job. AU, VST3 and a Standalone "
              "app on the Mac; VST3 and a Standalone app on Windows."),
        features=[
            "Zero added latency: the sample starts on the input sample that crosses the threshold",
            "Sidechain high- and low-pass filters shape what it hears, never the sound; Listen lets you hear it",
            "Velocity follows the drum, 1:1 in dB, or every hit at full level",
            "Overlap fades the last hit as the next lands, so fast doubles don&rsquo;t turn to mud",
            "Retrigger and a 3&nbsp;dB re-arm, so a ringing kick fires once",
            "WAV, AIFF, FLAC, MP3, M4A, CAF or OGG samples, saved inside your session",
            "Mac (AU, VST3, Standalone) and Windows 10 and 11 (VST3, Standalone)",
            "Full-featured 20-minute trial sessions",
        ],
        specs=["drum trigger", "zero latency", "AU", "VST3", "Standalone", "sidechain"],
        glance=[("Formats", "AU &middot; VST3 &middot; Standalone"), ("Platform", "macOS 12+ &middot; Windows 10 &amp; 11"),
                ("Chip", "Apple Silicon, Intel &amp; 64-bit PC"), ("Latency", "0 samples"), ("Price", "$10")],
        longform=dict(
            what=dict(kicker="In detail", items=[
                ("Zero latency. Actually zero.",
                 "[M]itrokicks adds 0&nbsp;samples of latency and reports 0 to the host: the sample starts on the "
                 "exact input sample that crosses the threshold, including mid-buffer. A hit&rsquo;s peak "
                 "isn&rsquo;t known when it crosses the threshold, so the sample starts at the level seen so far "
                 "and rises to the right level over the next 2&nbsp;ms as the peak arrives &mdash; the way a "
                 "drum&rsquo;s attack rises, with nothing delayed. What you hear is your host&rsquo;s buffer: set "
                 "it as small as the machine allows (32&ndash;64 samples)."),
                ("Load a kick. Set the threshold. Play.",
                 "Drop a sample on it or click the waveform to load one, up to 30&nbsp;seconds. Fire plays it once "
                 "to check it without hitting the drum. The IN meter shows the drum with the threshold as a red "
                 "line you drag; every hit leaves a short dash at its peak."),
                ("Hears the kick, not the cymbals.",
                 "High-pass (20&nbsp;Hz&ndash;2&nbsp;kHz) and low-pass (200&nbsp;Hz&ndash;20&nbsp;kHz) filters, "
                 "24&nbsp;dB an octave, shape what the detector hears &mdash; kick bleed out of a snare mic, "
                 "cymbals out of a kick mic &mdash; and never touch the sound. Listen plays the filtered "
                 "sidechain while you set them, and it&rsquo;s never saved with the session, so a recalled show "
                 "never starts with it on."),
                ("Plays it as hard as it&rsquo;s hit.",
                 "Velocity follows the drum 1:1 in dB: hits at or above the blue line play at full level, and a "
                 "hit 10&nbsp;dB under it plays 10&nbsp;dB quieter. Overlap fades earlier hits as a new one "
                 "lands (2&nbsp;ms to 1&nbsp;s), or turn it fully up and let every hit ring. Up to 32 hits sound "
                 "at once; past that the oldest fades over 3&nbsp;ms instead of clicking."),
                ("Fires once per hit.",
                 "Retrigger sets the shortest time between two hits, 5 to 500&nbsp;ms. After a hit it re-arms "
                 "only once that time has passed and the drum has fallen 3&nbsp;dB under the threshold, and a "
                 "short envelope bridges a low drum&rsquo;s zero crossings, so a ringing kick doesn&rsquo;t "
                 "machine-gun."),
                ("Your sample travels with the session.",
                 "The sample is saved inside the session or preset, so a project still opens if the file moves. "
                 "A sample at another rate from the session is resampled in real time."),
                ("Yes, that&rsquo;s a moustache.",
                 "The kick drum in the middle is the trigger light. On every hit its hoop lights red and the "
                 "moustache on the head glows blue, as bright as the hit. Click it to fire the sample. And yes, "
                 "it&rsquo;s nearly my surname."),
            ]),
            faq=dict(kicker="Questions", items=[
                ("What does it cost?",
                 "$10, for a licence with no end date. Download it from this page and try it first."),
                ("Which formats, and which computers?",
                 "On the Mac: AU, VST3 and a Standalone app, on macOS 12 or later, Apple Silicon and Intel. On "
                 "Windows: a 64-bit VST3 and a Standalone app, on Windows 10 and 11."),
                ("Does it pass the mic through?",
                 "No: the output is the sample only. Put [M]itrokicks on a duplicate of the drum channel, or on an "
                 "aux, and blend it with the mic."),
                ("Can I try it first?",
                 "Yes. Everything works for 20 minutes each time it loads; the licence chip turns amber at "
                 "10 minutes and red at 1. Then it stops firing new hits, until it&rsquo;s reloaded or "
                 "activated."),
                ("How does the licence work?",
                 "One licence covers two computers, Mac or PC. Activate once, and after that it never goes online. The AU, "
                 "the VST3 and the Standalone share it, so they use one seat."),
            ]),
        ),
    ),
    "companion": dict(
        name="Companion Module", abbr="", tag="Free", accent="green",
        icon="companion.png", gallery=True, affiliated=True, status="module", youtube=None, video=False,
        store=None, host_url="https://bitfocus.io/companion", host_label="Get Companion",
        manual_url="https://github.com/bitfocus/companion-module-dylanmaudio-apps/blob/main/companion/HELP.md", manual_label="Module help",
        # For Companion's "Import module package" on a show machine with no internet: the module's
        # `yarn package` output, built from the release tag. Linked from the foot of the page
        # (build_products.band) and from the install steps. Replace it with each module release.
        offline_pkg="downloads/companion/dylanmaudio-apps-1.2.1.tgz",
        os="Windows, macOS, Linux (Bitfocus Companion 5.0+)",
        glance=[("Needs", "Companion 5.0+"), ("Surface", "Stream Deck, web, tablet"),
                ("Apps", "on the same computer"), ("Licence", "MIT, open source")],
        seo_title="Stream Deck control for your console — the dylanmaudio Companion module",
        seo_desc=("Free Bitfocus Companion module for your console and the dylanmaudio apps: Stream Deck keys "
                  "with live state for Allen &amp; Heath, Behringer WING, DiGiCo and Waves LV1 consoles — mutes, "
                  "faders, scenes, talkback, failover."),
        tagline="Stream Deck control for your console and every dylanmaudio app — with the state back on the keys.",
        lead=("A free module for Bitfocus Companion. Through Console Bridge it runs your console from a Stream "
              "Deck &mdash; mutes, faders and scenes, and on a dLive timed fades and Actions too &mdash; and the "
              "desk&rsquo;s own state comes back on the keys: names, levels, mutes, the current scene. Console Control, Console Recorder, "
              "Talk Light Trigger, Pilot Tone Trigger and Time Code Tool each get their controls on keys too, lit by "
              "what the app is doing. One "
              "module, installed from inside Companion in a minute."),
        features=[
            "8 console families through Console Bridge: mutes, scenes and levels in dB on the dLive, Avantis, SQ, Qu, WING, DiGiCo SD and Quantum, and LV1",
            "On a dLive, more: faders with timed fades, Actions, sends, assigns, preamps, PEQ and HPF",
            "State back on the keys — channel names, levels, mutes and the current scene (and colours on a dLive)",
            "Console Control: its menus and shortcuts on keys, with timecode, transport, mode and output on status tiles",
            "Console Recorder: record, stop, play, markers and the Master Out mute, with the take, time, dropouts and disk space back as variables",
            "Talk Light Trigger: a Talk flash page that blinks your Stream Deck when someone talks",
            "Pilot Tone Trigger: Run, Auto / Latch, Reset, Flip A/B, with the failover state on the key",
            "Time Code Tool: transport, outputs, generator and a four-key timecode readout",
            "Ready-made presets for everything — drag them onto keys",
            "Free and open source; installed from Companion's Modules tab",
        ],
        specs=["Bitfocus Companion", "Stream Deck", "state feedback", "presets", "free"],
        # Long-form page copy. Source: the module's companion/HELP.md and
        # dylanmaudio-marketing copy bank. Written 25 Sept 2026, module 1.0.1.
        longform=dict(
            story=dict(
                kicker="What it is",
                paras=[
                    "<a href=\"https://bitfocus.io/companion\" target=\"_blank\" rel=\"noopener\">Bitfocus "
                    "Companion</a> is free, open-source software that turns a Stream Deck &mdash; or a web page on a "
                    "phone or tablet &mdash; into a control surface for almost anything in a show: consoles, video "
                    "switchers, playback, lighting. Each thing it controls comes from a <em>module</em>. This is "
                    "mine: one module that controls your console through Console Bridge and every dylanmaudio app on the "
                    "same computer.",
                    "What makes it worth having is the feedback. A key doesn&rsquo;t just send a mute; it shows the "
                    "channel&rsquo;s name and colour off the desk and goes red when it&rsquo;s muted &mdash; whoever "
                    "muted it. Pilot Tone Trigger&rsquo;s key goes amber when it&rsquo;s latched on the backup. Time "
                    "Code Tool&rsquo;s readout goes amber in freewheel. The keys tell you the truth.",
                ],
            ),
            howto=dict(
                kicker="How to install",
                intro=["Never used Companion? This is the whole setup, start to finish. About ten minutes the "
                       "first time; a minute once Companion is installed."],
                items=[
                    ("Install Companion.",
                     "Download it free from <a href=\"https://bitfocus.io/companion\" target=\"_blank\" "
                     "rel=\"noopener\">bitfocus.io/companion</a> and install it on the same computer as the "
                     "dylanmaudio apps. You need <strong>version 5.0 or later</strong>. Launch it and click <strong>Launch "
                     "GUI</strong> &mdash; Companion is set up in a browser window."),
                    ("Install the module.",
                     "In Companion, open the <strong>Modules</strong> tab, search for <code>dylanmaudio</code>, "
                     "and install the latest version. (No internet on the show machine? <a href=\"#offline\">Download "
                     "the module package</a> and use <strong>Import module package</strong> in the same tab.)"),
                    ("Switch on Companion control in the app.",
                     "In each dylanmaudio app you want on keys, open its menu-bar popover and turn on "
                     "<strong>Allow Companion control</strong>. For your console, have Console Bridge running and "
                     "connected to it first."),
                    ("Add a connection for each app.",
                     "In the <strong>Connections</strong> tab, search <code>dylanmaudio</code>, click it, and pick "
                     "the app under <strong>App</strong> (the module in Companion&rsquo;s store still lists Console "
                     "Bridge by its old name, MIDI Bridge). Give each connection a short label &mdash; "
                     "<code>dlive</code>, <code>tlt</code>, <code>ptt</code>, <code>tct</code> &mdash; because "
                     "the label becomes the variable prefix. Leave the port at 0 and the address at "
                     "<code>127.0.0.1</code>; the module knows each app&rsquo;s standard port. The connection "
                     "goes green when it&rsquo;s talking to the app (for Console Bridge: when the bridge <em>and</em> "
                     "the console are both up)."),
                    ("Drag presets onto keys.",
                     "Open the <strong>Buttons</strong> tab, then <strong>Presets</strong> on the right. Each "
                     "connection has ready-made keys &mdash; mute and level keys that label themselves from the "
                     "desk, Scene keys, each app&rsquo;s Run and status keys, styled keys in the app&rsquo;s own "
                     "look. Drag one onto a key and it works. No Stream Deck yet? Companion&rsquo;s "
                     "<strong>Emulator</strong> and web buttons work the same way."),
                    ("For the dLive: load your show file.",
                     "Scene names only exist in the show file &mdash; the console can&rsquo;t send them over MIDI. "
                     "The Console Bridge connection&rsquo;s settings have a link to its own upload page: choose the "
                     "<code>.tar.gz</code> the console writes to USB, or a Director export, and the Scene names and "
                     "named Actions arrive. Only those names are kept; the show itself isn&rsquo;t stored."),
                ],
                outro=["On a dLive, MIDI must be on: <strong>Utility &rarr; Control &rarr; MIDI</strong>, mode "
                       "<strong>On</strong> (not Secure), Global MIDI Send and Receive enabled &mdash; the same "
                       "setup Console Bridge already needs. On another console, the setup Console Bridge asks for "
                       "is all it needs. The module&rsquo;s full help, with every action, feedback "
                       "and variable, is one click away in Companion (the <strong>?</strong> next to the "
                       "connection) and <a href=\"https://github.com/bitfocus/companion-module-dylanmaudio-apps/blob/main/companion/HELP.md\" target=\"_blank\" "
                       "rel=\"noopener\">on GitHub</a>."],
            ),
            what=dict(
                kicker="In detail",
                items=[
                    ("8 console families, through Console Bridge.",
                     "With Console Bridge 1.5.0 or later the module drives the Allen &amp; Heath dLive, Avantis, SQ and Qu (the current range), the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1: mutes, "
                     "scene recalls and levels in dB, with names and state coming back on the keys. A few keys send "
                     "dLive MIDI and work on a dLive only; on another console they send nothing and say why in "
                     "Companion&rsquo;s log. A console Console Bridge hasn&rsquo;t checked on a real desk gets nothing "
                     "from the module: a level meant for one desk lands somewhere else on another."),
                    ("On a dLive, everything, with its state on the keys.",
                     "Through Console Bridge: mute, fader (set, nudge, or fade over a time you choose), send level, "
                     "main / DCA / mute-group assign, preamp gain, pad and 48 V, PEQ and HPF, names and colours, "
                     "Scene recall, and named console Actions. Mutes and Scene changes "
                     "come back the moment the desk makes them; fader levels as soon as a move settles; names and "
                     "colours on connect and whenever a strip is renamed."),
                    ("One connection to the console, shared.",
                     "The module never opens its own connection to the desk. It joins Console Bridge alongside your "
                     "DAW and the other apps, and shows up by name in the bridge&rsquo;s MIDI Monitor &mdash; so "
                     "you can see exactly which key sent what. It can also start, stop and restart the bridge "
                     "itself."),
                    ("Talk Light Trigger: Talk flash.",
                     "When someone talks, your Stream Deck jumps to a TALK page whose keys all blink, and goes back "
                     "to where it was when they stop. EXIT dismisses a call with a cooldown so the next one "
                     "doesn&rsquo;t drag you straight back. It ships as a <a href=\"https://github.com/bitfocus/companion-module-dylanmaudio-apps/blob/main/companion/"
                     "talk-flash.companionconfig\" target=\"_blank\" rel=\"noopener\">ready-made page</a> to "
                     "import."),
                    ("Pilot Tone Trigger: the failover on a key.",
                     "Run, Auto / Latch, Reset and Flip A/B, the tone generator, and a status tile that goes red "
                     "on a lost tone, amber when latched on the backup and violet when Signal Integrity sees "
                     "damage."),
                    ("Time Code Tool: timecode you can read across the room.",
                     "Start / Stop, Read / Generate, input and outputs, the generator&rsquo;s start time and rate, "
                     "and a four-key HH MM SS FF readout &mdash; green while locked, amber in freewheel, dashes "
                     "with no signal."),
                    ("Keys that read at a glance.",
                     "Every preset has a short label sized to fit, on its menu&rsquo;s colour, with a red bar "
                     "across the top when the control is show-critical. Green when on, blue for the chosen "
                     "option, amber when it needs a look. Each app also gets styled keys in its own look: its "
                     "logo, its menu-bar icon mirroring every state, a round Run key and a level meter."),
                    ("Show-safe.",
                     "Each app has a <strong>Lock show-critical controls</strong> switch: while it&rsquo;s on, "
                     "Companion can&rsquo;t stop the app or change Pilot Tone&rsquo;s failback mode. When an app "
                     "says no, its reason goes to Companion&rsquo;s log word for word. And if an app isn&rsquo;t "
                     "running, its keys stay put and say so when pressed."),
                    ("Console Control and Console Recorder: the show on keys.",
                     "Console Control&rsquo;s presets follow its menus, one key per keyboard shortcut, with status "
                     "tiles for timecode, transport, mode and output; in Show Mode, edits are refused with the "
                     "app&rsquo;s own &ldquo;Locked in Show Mode.&rdquo; Console Recorder&rsquo;s keys cover record, "
                     "stop, play and back to the start, markers, the dropout counter and its Master Out mute, and its "
                     "take, time, dropouts and disk space come back as variables. On both, REC turns red while they "
                     "record and PLAY green while they play."),
                    ("New app features appear by themselves.",
                     "Each app tells the module what controls it has. A feature added in an app update shows up "
                     "as actions, feedbacks and presets without a new version of the module."),
                ],
            ),
            who=dict(
                kicker="Who uses it",
                paras=[
                    "Anyone who wants the show-critical controls on physical keys rather than in a menu-bar "
                    "popover: FOH and monitor engineers who want talkback, failover and a timecode readout "
                    "within reach; playback techs who want the backup state lit up where they can see it; and "
                    "anyone who already runs Companion for video or lighting and wants the console on the same "
                    "deck.",
                ],
            ),
            faq=dict(
                kicker="Questions",
                items=[
                    ("Do I need a Stream Deck?",
                     "No. Companion has a built-in emulator and serves its buttons as a web page you can open on "
                     "a phone or tablet. A Stream Deck is nicer to press; it isn&rsquo;t required."),
                    ("Does it cost anything?",
                     "No. Companion is free and open source, and so is this module (MIT). It controls the "
                     "dylanmaudio apps, so the paid apps still need their own licence to do their job &mdash; "
                     "Console Bridge is free."),
                    ("Which versions of the apps does it need?",
                     "It connects to Console Bridge (MIDI Bridge from 1.1.9 on), Talk Light Trigger 1.0.7 or later, Pilot Tone "
                     "Trigger 1.0.5 or later and Time Code Tool 1.1.5 or later &mdash; but the newest keys come with "
                     "the newest apps: Pilot Tone&rsquo;s Flip A/B and Signal Integrity need 1.2.0, for example. "
                     "Update to the current version of each (Console Bridge 1.5.0, Talk Light Trigger 1.4.0, Pilot Tone "
                     f"Trigger 1.4.0, Time Code Tool 1.5.0, Console Control {CC_VERSION}, Console Recorder {CR_VERSION}) and "
                     "everything is there. If an app and the module ever "
                     "disagree, the connection&rsquo;s status says so &mdash; update whichever is older."),
                    ("Does Companion have to run on the same computer?",
                     "Yes. The module talks to Console Bridge and the other apps on the computer they run on, so "
                     "Companion runs on that computer too. A Stream Deck somewhere else can still join it over the "
                     "network with Bitfocus&rsquo;s Companion Satellite."),
                    ("There&rsquo;s already a dLive module in Companion. Why this one?",
                     "The existing Allen &amp; Heath dLive module talks to the console directly, and it&rsquo;s "
                     "good at what it does. This one goes through Console Bridge instead, which is what gives it the "
                     "state feedback &mdash; names, colours, levels and mutes back on the keys, whoever changed "
                     "them &mdash; and lets it share one console connection with your DAW and the other apps. "
                     "Several of its value tables were derived from that module&rsquo;s work, and are credited in "
                     "the source. Use whichever fits your rig."),
                    ("What can&rsquo;t it do?",
                     "Metering &mdash; meters travel on Allen &amp; Heath&rsquo;s own network protocol, not MIDI. "
                     "Scene names need the show file, because the console doesn&rsquo;t send them. SoftKeys "
                     "can&rsquo;t be pressed over MIDI; use a console Action instead. And sends, assigns, preamps "
                     "and HPF show changes made from Companion, but not changes made on the surface &mdash; the "
                     "module lists those in a variable so it&rsquo;s never a surprise."),
                    ("Does it work with Avantis, SQ or other consoles?",
                     "Yes. The module in Companion&rsquo;s store (1.2.1), with Console Bridge 1.5.0 or later, drives "
                     "the Allen &amp; Heath dLive, Avantis, SQ and Qu (the current range), the Behringer WING, the "
                     "DiGiCo SD and Quantum, and the Waves LV1: mutes, scene recalls and levels in dB, with names and "
                     "state back on the keys. A few keys send dLive MIDI and work on a dLive only."),
                    ("Is it made by Bitfocus?",
                     "No &mdash; the module is mine. Bitfocus reviewed it and publishes it in Companion&rsquo;s "
                     "module store. Companion is Bitfocus&rsquo;s software, and Stream Deck is Elgato&rsquo;s."),
                ],
            ),
        ),
    ),
    "midi-bridge": dict(
        # Console Bridge, formerly MIDI Bridge, from 1.5.0 (release day, probably 9 Dec 2026). The slug stays
        # midi-bridge everywhere in code; its pages live at /products/console-bridge/ (PAGE_SLUG). During the
        # switchover the product page, its title and description and the home page's software list say
        # "Console Bridge (formerly MIDI Bridge)" (brief website-release-day-dec-2026 §5). Copy: the copy bank's
        # "Coming with 1.5.0: Console Bridge", checked against CHANGELOG 1.5.0 (beta.9). Rules (brief §6): the
        # eight consoles, the Qu as the current range; Stream Deck on all eight (Companion module 1.2.1, 16 Dec 2026);
        # the DAW on the Allen & Heath desks only; Mac (Apple Silicon and Intel) and Windows 10 and 11 (64-bit).
        name="Console Bridge", abbr="FREE", tag="Free", accent="green",
        icon="midi-bridge.png", gallery=False, affiliated=True, status="free",
        os="macOS 11+, Windows 10 and 11",
        glance=[("Platform", "macOS 11+ &middot; Windows 10 &amp; 11"), ("Chip", "Apple Silicon, Intel &amp; 64-bit PC"),
                ("Consoles", "8 families, 4 manufacturers")],
        store=CHECKOUT["midi-bridge"], youtube="wO4CSK73mss",
        seo_title="Console Bridge (formerly MIDI Bridge) — a free control link for your console",
        seo_desc=("Console Bridge (formerly MIDI Bridge): one free control link between your show computer and your "
                  "console. Allen &amp; Heath dLive, Avantis, SQ and Qu, Behringer WING, DiGiCo SD and Quantum, Waves "
                  "LV1. Mac and Windows."),
        tagline="Console Bridge: one control link between your show computer and your console.",
        lead=("Console Bridge (formerly MIDI Bridge) is the free link between your show computer and your console. "
              "It holds one connection to the desk and shares it: the dylanmaudio apps and, on the Allen &amp; Heath "
              "consoles, your DAW all reach the console through it instead of each opening their own &mdash; and so "
              "does your Stream Deck, through Bitfocus Companion. Pick your console from the list and "
              "the Connection section shows the settings that desk needs, kept for each console, with a Find button "
              "where the desk can be found on the network. &ldquo;Connected&rdquo; means the console is answering, "
              "and when something&rsquo;s wrong it says so in plain language. It carries control, not audio."),
        features=[
            "8 console families from 4 manufacturers: Allen &amp; Heath dLive, Avantis, SQ/SQ+ and Qu; Behringer WING; DiGiCo SD and Quantum; Waves LV1",
            "One connection to the console for everything: your DAW, the dylanmaudio apps and Bitfocus Companion share it",
            "The settings each console needs, kept per console, with a Find button for desks on the network",
            "\"Connected\" means the console is answering — checked every few seconds, reconnects by itself",
            "Errors in words and a session log — every refused request logged with the app, what it asked and why",
            "Safer with more than one console: an app that knows only the dLive is refused on another desk",
            "Live Monitor in console language on the dLive — faders, mutes, Scenes, EQ, HPF, sends, preamp",
            "Carries control, not audio: MIDI, OSC and each console's own protocol",
            "Mac and Windows: macOS 11 or later (Apple Silicon and Intel); Windows 10 and 11 (64-bit)",
            "Free — no licence, no trial timer",
        ],
        specs=["control link", "8 console families", "live monitor", "connection status", "shared connection", "free"],
        # Long-form page copy. Source: dylanmaudio-marketing, briefs/done/midi-bridge-copy-draft.md §3
        # (written against 1.2.1), rewritten for 1.5.0 from the copy bank's Console Bridge block.
        longform=dict(
            story=dict(
                kicker="Why I built it",
                paras=[
                    "Allen &amp; Heath&rsquo;s own MIDI Control app does the job: it makes the ports and connects "
                    "them to the desk. What it doesn&rsquo;t do is tell you anything. There&rsquo;s no status "
                    "beyond opening the app and looking, no error reporting, and no diagnostics &mdash; a button "
                    "flashes for in and a button flashes for out, and that&rsquo;s the monitoring. I&rsquo;m a "
                    "believer in watching MIDI traffic; as rigs get more complex, with software and hardware "
                    "talking over the same wire, a monitor is how you trace signal flow. But every monitor I "
                    "used showed NRPNs and hex. I like the number structures. Most people, reasonably, "
                    "don&rsquo;t &mdash; and that&rsquo;s where a setup stalls. So this decodes everything into "
                    "console language, tags every message with the program that sent it, tells you the moment "
                    "the connection drops and why, and reconnects on its own. Then, as I built the other apps, "
                    "it made sense for all of them to share this one connection and report through it.",
                    "From 1.5.0 it&rsquo;s Console Bridge, because it had outgrown the name: it talks to eight console families "
                    "now, and not only over MIDI. Same bridge, new name, more desks &mdash; and your "
                    "settings carry over.",
                ],
            ),
            what=dict(
                kicker="In detail",
                items=[
                    ("8 console families from 4 manufacturers.",
                     "The Allen &amp; Heath dLive, Avantis, SQ and SQ+, and Qu (the current range, not the Qu-16, "
                     "-24 or -32); the Behringer WING; the DiGiCo SD and Quantum; and the Waves LV1. Pick yours from "
                     "the list and the Connection section shows the settings that desk needs. Each console keeps its "
                     "own, so switching back restores them, and a desk that can be found on the network has a Find "
                     "button beside its address."),
                    ("Connection status that means something.",
                     "The menu-bar disc (a tray icon on Windows) shows stopped, connecting, connected or error, with a flash for activity "
                     "&mdash; and &ldquo;Connected&rdquo; only once the console is actually answering. The bridge "
                     "checks straight away and every few seconds, shows &ldquo;Waiting for a reply from &hellip;&rdquo; "
                     "until it does, notices within about 20 seconds if the console stops, and reconnects by itself."),
                    ("Errors in words.",
                     "Something wrong is named, with the fix: a base-channel mismatch with the channel to switch to, a "
                     "port clash with the program holding it. The panel says so if the running bridge is on a "
                     "different address from the one in the fields, and every request it refuses is logged with the "
                     "app, what it asked and why."),
                    ("Safer with more than one console.",
                     "An app that knows only the dLive is refused on another desk. On the dLive setting it spots an "
                     "Avantis answering the dLive&rsquo;s port, and on an SQ it names the app holding the desk&rsquo;s "
                     "only MIDI connection."),
                    ("A Live Monitor that speaks console.",
                     "On a dLive, every fader, mute, Scene and Action crossing the wire in plain language, colour-coded "
                     "by the program that sent it, with a filter to show just one. Parametric EQ, HPF, aux, FX and "
                     "matrix sends, preamp gain, pad and 48V, names, colours and assignments each read as what they are "
                     "&mdash; &ldquo;Input 3 HPF &rarr; ~85 Hz&rdquo; &mdash; with their own filter. Advanced mode "
                     "shows the full detail, and any row&rsquo;s raw MIDI is one Cmd-click to copy."),
                    ("One connection for everything.",
                     "The dylanmaudio apps and your DAW share Console Bridge&rsquo;s connection to the console instead "
                     "of each opening their own &mdash; and so does Bitfocus Companion &mdash; so "
                     "there&rsquo;s one thing to check when something goes quiet. The log names every app that "
                     "connects, when it leaves, and any message refused after its connection closed."),
                    ("Your DAW, on the Allen &amp; Heath desks.",
                     "On the Mac, MIDI ports that Reaper, Logic, Ableton Live or any MIDI app can use straight away, "
                     "no drivers. A new install names them &ldquo;Console Bridge&rdquo; and &ldquo;Console Bridge "
                     "Return&rdquo;; a setup from before keeps &ldquo;MIDI Bridge&rdquo; (or &ldquo;dLive "
                     "Bridge&rdquo;), so your DAW sessions still find them. On Windows, two ports made in "
                     "loopMIDI do the same job. On a dLive, fader moves made on the desk come back complete through "
                     "the Return port, so automation records what the engineer actually did. The Avantis, SQ and Qu "
                     "take your DAW&rsquo;s MIDI as it is, unmapped, so a session built for a dLive won&rsquo;t carry "
                     "across; the WING, DiGiCo and LV1 don&rsquo;t take it."),
                    ("A log for afterwards.",
                     "Every session is logged; Export log puts a copy on your Desktop, so &ldquo;it stopped working "
                     "after a couple of minutes&rdquo; has something to show."),
                    ("Set it and forget it.",
                     "Starts at login, an optional Dock icon, Check for updates only when you press it, and the "
                     "Quick Reference installed with the app."),
                    ("Stream Deck control, on all 8 console families.",
                     "Run your console from a Stream Deck through Bitfocus Companion &mdash; mutes, scene recalls "
                     "and levels in dB, with names, levels and the current scene back on the keys, and on a dLive "
                     "timed fades, Actions, sends and more &mdash; and the bridge itself started, stopped and "
                     "watched from a key. With the <a href=\"/products/companion/\">free dylanmaudio Companion "
                     "module</a>, 1.2.1 or later."),
                ],
            ),
            who=dict(
                kicker="Who uses it",
                paras=[
                    "Anyone with a console from one of those 8 families and a Mac or a Windows PC: engineers recording console "
                    "automation into a DAW, show-control operators, anyone trying to work out why a setup has gone "
                    "quiet &mdash; and everyone running the other dylanmaudio apps, which reach the console through it.",
                ],
            ),
            faq=dict(
                kicker="Questions",
                items=[
                    ("Which consoles does it work with?",
                     "8 console families from 4 manufacturers: the Allen &amp; Heath dLive, Avantis, SQ and SQ+, and Qu &mdash; the "
                     "current Qu range, not the older Qu-16, Qu-24 or Qu-32 &mdash; the Behringer WING, the DiGiCo SD "
                     "and Quantum, and the Waves LV1. Pick yours from the Console list. <a href=\"/#contact\">Tell "
                     "me</a> which desk you&rsquo;d like next."),
                    ("I use MIDI Bridge. What changes?",
                     "The name, and more consoles. Update to Console Bridge 1.5.0 and your settings and Start at login "
                     "carry over, and your MIDI ports keep their names, so your DAW sessions still find them. On "
                     "Windows, update Talk Light Trigger and Pilot Tone Trigger to 1.4.0 too: 1.3.0 looks for the "
                     "bridge under its old name."),
                    ("Does it carry audio?",
                     "No. Console Bridge carries control (MIDI, OSC and the console&rsquo;s own protocol), not audio. "
                     "Your audio stays on your interface or Dante."),
                    ("Is this a replacement for Allen &amp; Heath MIDI Control?",
                     "For getting MIDI between a computer and the console, yes &mdash; with connection status, error "
                     "reporting and a decoded monitor that MIDI Control doesn&rsquo;t have. It does not do MIDI "
                     "Control&rsquo;s HUI / Mackie Control emulation for driving a DAW from the desk surface; if you "
                     "use that, keep it."),
                    ("Why does the monitor matter?",
                     "Because a dLive fader move is three NRPN messages, and an EQ change looks the same in hex. "
                     "Reading them by hand is how setups stall. The monitor reads them for you, and tags who sent "
                     "them."),
                    ("Does it work with the other dylanmaudio apps?",
                     "They connect through it, share its console connection and show up by name in the monitor "
                     "and the log. Through it, Talk Light Trigger and Pilot Tone Trigger 1.4.0 work on the dLive, "
                     "Avantis, SQ, WING and DiGiCo SD and Quantum."),
                    ("Windows? Intel Macs?",
                     "Both. Console Bridge runs on Windows 10 and 11 (64-bit), and on Apple Silicon and Intel Macs "
                     "with macOS 11 or later &mdash; one free download for each. On Windows, a DAW connects "
                     "through two ports you make in <a href=\"https://www.tobias-erichsen.de/software/"
                     "loopmidi.html\" target=\"_blank\" rel=\"noopener\">loopMIDI</a> (the Quick Reference "
                     "shows how). It&rsquo;s a separate app by Tobias Erichsen, free for private, non-commercial use. If you&rsquo;d use it for paid work, he asks you to email him. "
                     "Bitfocus Companion works without the ports. Talk Light Trigger and Pilot Tone Trigger "
                     "run on Windows too, through it, and so does Time Code Tool."),
                    ("Does it phone home?",
                     "No analytics, no telemetry. Check for updates runs only when you press it. There&rsquo;s no "
                     "licence and no trial timer."),
                ],
            ),
        ),
    ),
    "talk-light-trigger": dict(
        # 1.4.0 (release day): the copy bank's "Coming with 1.4.0" for Talk Light, checked against CHANGELOG
        # 1.4.0. Consoles (brief §6): the dLive, Avantis, SQ, WING and DiGiCo SD and Quantum; never the Qu or LV1.
        name="Talk Light Trigger", abbr="TLT", tag="Multi-console", accent="blue",
        icon="talk-light-trigger.png", gallery=False, affiliated=True, status="buy", trial=True, price="$19",
        store=CHECKOUT["talk-light-trigger"], trial_store=CHECKOUT["talk-light-trigger-trial"], youtube="Sg0M_XPsPys",
        os="macOS 11+, Windows 10 and 11",
        glance=[("Platform", "macOS 11+ &middot; Windows 10 &amp; 11"), ("Chip", "Apple Silicon, Intel &amp; 64-bit PC"),
                ("Consoles", "dLive, Avantis, SQ, WING, DiGiCo SD &amp; Quantum")],
        seo_title="Talk Light Trigger — a talkback light from your console, no hardware",
        seo_desc=("Turn your console's own lights into a talkback or shout light: someone talks on the shout bus, "
                  "the desk flashes. dLive, Avantis, SQ, WING, DiGiCo SD and Quantum. Mac and Windows. Free trial."),
        tagline="A call light that illuminates your console&rsquo;s surface.",
        lead=("Someone talks on the shout bus, the console flashes &mdash; so you know to put the headphones on. No "
              "extra hardware. Talk Light Trigger watches a talkback mic or the shout bus and flashes your "
              "console&rsquo;s own lights while someone is talking: the Surface Illumination of a dLive or an "
              "Avantis, the SQ&rsquo;s light bar, the WING&rsquo;s LEDs and strip displays, or a DiGiCo&rsquo;s "
              "macros. A talkback, shout or call light with nothing to rig, cancelled from the desk. For the FOH "
              "engineer who can&rsquo;t hear the stage until the headphones go on, and for anyone who talks on cue."),
        features=[
            "Your console's own lights flash when someone talks: the surface of a dLive or Avantis, the SQ's light bar, the WING's LEDs and strip displays, a DiGiCo's macros",
            "Flash Rate and Flash Hold — the lights actually flash, and keep going for a few seconds after a pause",
            "Cancel from the desk — a dLive, Avantis or SQ SoftKey, a WING user key or a DiGiCo macro. It resumes after a cooldown if they're still talking",
            "Test Flash and Check level: see it work before doors",
            "Threshold trigger on any audio input — Dante, SoundGrid, MADI, USB, Thunderbolt, PCIe",
            "Tunable sensitivity — no chattering on breaths and pauses",
            "Nothing else on the console changes, and the lights are put right when it stops or quits",
            "Mac and Windows, through the free Console Bridge — one connection to the console for every app",
            "Full-featured 20-minute trial",
        ],
        specs=["talkback light", "shout light", "signal → trigger", "tally", "menu bar"],
        # Long-form page copy. Source: dylanmaudio-marketing,
        # briefs/done/talk-light-trigger-copy-draft.md §3 (written against 1.1.2), rewritten for 1.4.0.
        longform=dict(
            story=dict(
                kicker="Why I built it",
                paras=[
                    "I was mixing FOH without a shout box. The old one hadn&rsquo;t been loud, but it had a "
                    "signal light, and that was the useful part: when the light came on I knew someone on "
                    "stage wanted me, and I&rsquo;d get closer or put the headphones on. Then it broke "
                    "mid-tour. The crew could talk all they liked; I couldn&rsquo;t hear them until the "
                    "headphones went on, and I had no way of knowing when that was &mdash; short of them "
                    "texting me and hoping I&rsquo;d look down. So I sent every talkback mic to a bus, and "
                    "wrote something that watches that bus and flashes the console when there&rsquo;s signal "
                    "on it. The dLive has the lights already. It just needed telling when.",
                ],
            ),
            what=dict(
                kicker="In detail",
                items=[
                    ("Watches the shout bus.",
                     "Any talkback mic, or a bus carrying all of them, on any input of any interface the Mac "
                     "or PC can see &mdash; Dante, SoundGrid, MADI, USB, Thunderbolt, PCIe."),
                    ("Flashes the console&rsquo;s own lights.",
                     "When signal crosses your threshold the console&rsquo;s lights flash, and when it stops they go "
                     "back. Flash Rate sets how fast; Flash Hold keeps them going for a few seconds after a pause."),
                    ("On a dLive or an Avantis: two Scenes.",
                     "It recalls a &ldquo;talk&rdquo; Scene and a &ldquo;quiet&rdquo; Scene in turn, each with a "
                     "different Surface Illumination and its Recall Filter set to illumination only, so nothing else "
                     "on the desk changes, and it ends on the quiet one."),
                    ("On an SQ: the light bar.",
                     "It flashes the light bar between your own level and the far end &mdash; dark if yours is "
                     "bright, full if it&rsquo;s dim &mdash; and puts it back where you had it when talk ends. No "
                     "Scenes to set up. Keep the Flash Rate at 5&nbsp;Hz or below there."),
                    ("On a Behringer WING: the whole surface.",
                     "The colour LEDs and strip displays flash, and the screens and keys brighten in time with them, "
                     "so the page you&rsquo;re mixing on stays readable. When talk ends every light goes back to how "
                     "you had it. An external lamp on the WING can flash too, if you choose."),
                    ("On a DiGiCo SD or Quantum: three macros.",
                     "Build three macros on the desk that set the surface&rsquo;s brightness &mdash; bright, dim and "
                     "your show level &mdash; and choose them by name. Talk Light fires bright and dim in turn and "
                     "ends on your show level. Start checks the desk&rsquo;s macro list first."),
                    ("Cancel from the desk.",
                     "One press stops the flash the instant you&rsquo;ve seen it: a SoftKey set to Custom MIDI on a "
                     "dLive or an Avantis (the panel shows you the exact string), a SoftKey sending a MIDI note on an "
                     "SQ, a WING user key over the network, or a macro on a DiGiCo. Talk Light remembers the choice "
                     "for each console, and on a WING, Start won&rsquo;t arm while the Cancel key is off. If "
                     "they&rsquo;re still talking after the cooldown, it comes back."),
                    ("See it work before doors.",
                     "Test Flash sends one flash and back, so you see on the console what Talk Light will do before "
                     "you arm it. Check level puts the chosen input on the meter for 10 seconds. And Start refuses a "
                     "console it can&rsquo;t light, so nothing is sent to the wrong desk."),
                    ("Doesn&rsquo;t chatter.",
                     "Threshold, attack, release and a minimum retrigger time, tuned to the voice and the room, "
                     "so breaths and pauses don&rsquo;t set it off."),
                    ("Tells you if the lights stop.",
                     "If Console Bridge or the console goes away, the panel turns red and says which, and the "
                     "menu-bar icon pulses amber; a lost audio input pulses amber too. When the connection is back, "
                     "the lights for the current state are sent again, so they&rsquo;re right. Quit, log out or shut "
                     "down mid-flash and the lights are put right first. The session log records every flash sent, "
                     "every failure and every Cancel press, so an exported log shows what happened."),
                    ("Gentle on the show interface.",
                     "One input channel, a large buffer, and it never changes the sample rate."),
                    ("Reaches the console through Console Bridge.",
                     "The free <a href=\"/products/console-bridge/\">Console Bridge</a> holds the one connection to "
                     "the console for all your dylanmaudio apps; the console and its address are set once, there. "
                     "The Cancel key works through it too."),
                    ("Stream Deck control &mdash; and a Stream Deck that flashes too.",
                     "Run and Threshold on Bitfocus Companion keys with the talk state fed back, and a Talk flash "
                     "page: when someone talks your Stream Deck jumps to a page of blinking keys, and goes back when "
                     "they stop. With the <a href=\"/products/companion/\">free dylanmaudio Companion module</a>."),
                ],
            ),
            who=dict(
                kicker="Who uses it",
                paras=[
                    "FOH and monitor engineers who can&rsquo;t hear the stage until the headphones go on. Anyone "
                    "running a shout system, or who lost theirs. Podium, pit and booth setups where a mic going "
                    "live should show on the desk. And as a plain call light: any signal on any input, and the "
                    "console lights up.",
                ],
            ),
            faq=dict(
                kicker="Questions",
                items=[
                    ("Does it need a shout box?",
                     "No &mdash; that&rsquo;s the point. It needs a talkback mic (or the bus they&rsquo;re all on) "
                     "reaching an input the Mac or PC can see, and the console on the network."),
                    ("Which consoles does it work with?",
                     "The Allen &amp; Heath dLive, Avantis and SQ, the Behringer WING, and the DiGiCo SD and Quantum, "
                     "through Console Bridge 1.5.0 or later. On a console it can&rsquo;t light, Start says so and "
                     "doesn&rsquo;t arm. <a href=\"/#contact\">Tell me</a> which desk you&rsquo;d like next."),
                    ("Will it change anything else on the console?",
                     "No. On a dLive or an Avantis, the two Scenes&rsquo; Recall Filters are set to Surface "
                     "Illumination only, the setup the Quick Reference walks through, so they touch the lights and "
                     "nothing else. On an SQ or a WING it changes the lights only and puts them back as you had them; "
                     "on a DiGiCo it fires only the macros you built."),
                    ("How do I stop it flashing once I&rsquo;ve seen it?",
                     "From the desk: a SoftKey on a dLive, an Avantis or an SQ, a user key on a WING, or a macro on a "
                     "DiGiCo. The panel shows you how to set it up. It resumes after the cooldown if they&rsquo;re "
                     "still talking."),
                    ("Can I use it as a cue light or a call light?",
                     "Yes. It doesn&rsquo;t know what the signal is &mdash; any input crossing the threshold "
                     "lights the desk."),
                    ("What does it need?",
                     "One of those consoles; a Mac or a Windows PC on the console&rsquo;s network, with the free "
                     "Console Bridge (1.5.0 or later); the talkback signal on any audio input; and, on a dLive or an "
                     "Avantis, two Scenes with different Surface Illumination (on a DiGiCo, three macros)."),
                    ("Windows? Intel Macs?",
                     "Both. Talk Light Trigger runs on Windows 10 and 11 (64-bit), in the system tray, and on Apple "
                     "Silicon and Intel Macs with macOS 11 or later. On Windows it reaches the console through "
                     "Console Bridge for Windows, and a Dante Virtual Soundcard channel shows as DVS Receive. A "
                     "licence&rsquo;s two activations can be on a Mac or a PC."),
                    ("Does it phone home?",
                     "No analytics, no telemetry. Activating the licence is the only network call; Check for "
                     "updates runs only when you press it. A licence covers two computers, Mac or PC &mdash; show "
                     "machine and spare."),
                ],
            ),
        ),
    ),
    "pilot-tone-trigger": dict(
        # 1.4.0 (release day): the copy bank's "Coming with 1.4.0" for Pilot Tone, checked against CHANGELOG
        # 1.4.0. Consoles (brief §6): the dLive, Avantis, SQ, WING and DiGiCo SD and Quantum; never the Qu or LV1.
        name="Pilot Tone Trigger", abbr="PTT", tag="Multi-console", accent="blue",
        icon="pilot-tone-trigger.png", gallery=False, affiliated=True, status="buy", trial=True, price="$59",
        store=CHECKOUT["pilot-tone-trigger"], trial_store=CHECKOUT["pilot-tone-trigger-trial"], youtube="pWh5j8QKeaY",
        os="macOS 11+, Windows 10 and 11",
        glance=[("Platform", "macOS 11+ &middot; Windows 10 &amp; 11"), ("Chip", "Apple Silicon, Intel &amp; 64-bit PC"),
                ("Consoles", "dLive, Avantis, SQ, WING, DiGiCo SD &amp; Quantum")],
        seo_title="Pilot Tone Trigger — playback &amp; Waves failover for your console",
        seo_desc=("Automatic failover in software. A pilot tone drops and the console switches to your backup rig "
                  "or pulls the inserts. dLive, Avantis, SQ, WING, DiGiCo SD and Quantum. Mac and Windows. Free trial."),
        tagline="Automatic failover for your console, in software.",
        lead=("Software failover &mdash; playback rigs, Waves servers, plugin hosts &mdash; instead of a rack of "
              "switching hardware. Pilot Tone Trigger listens for a pilot tone on the path you can&rsquo;t afford to "
              "lose, and switches the console to your backup the instant it drops: a Scene or an Action on a dLive; "
              "a mute swap on an Avantis; a mute swap or inserts out on an SQ; Main/Alt and inserts on a WING; a "
              "macro and a snapshot on a DiGiCo SD or Quantum. Main/backup playback with no switching hardware, and "
              "the &ldquo;inserts out&rdquo; scene for a dead Waves server, pulled automatically."),
        features=[
            "Detects loss of a pilot tone on any critical path — playback, Waves / SoundGrid, plugin hosts, outboard",
            "Switches the console to your backup in roughly 150–250 ms — a Scene or Action on a dLive, a mute swap on an Avantis or SQ, Main/Alt and inserts on a WING, a macro and snapshot on a DiGiCo",
            "Main / backup playback with no switching hardware — Preamp A to B on a dLive, Main/Alt on a WING, a mute swap on an Avantis or SQ",
            "Pulls the \"inserts out\" scene when SuperRack, LiveProfessor, Gig Performer or MainStage dies",
            "Signal Integrity — catches a tone that's present but damaged, and warns or fails over",
            "Check level before doors; armed with no tone, it fails over at once",
            "Automatic failback, latch until you reset, or Flip A/B by hand",
            "Fails safe — stopping the app never fires a failover",
            "Mac and Windows, through the free Console Bridge — one connection to the console for every app",
            "Full-featured 20-minute trial",
        ],
        specs=["auto-failover", "redundant playback", "Waves failover", "pilot tone", "signal integrity"],
        # Long-form page copy. Source: dylanmaudio-marketing,
        # briefs/done/pilot-tone-trigger-copy-draft.md §3 (written against 1.1.1), rewritten for 1.4.0.
        longform=dict(
            story=dict(
                kicker="Why I built it",
                paras=[
                    "Playback redundancy has always meant hardware. A Radial SW8 is excellent, but it&rsquo;s "
                    "about $1,400, it&rsquo;s heavy, it switches eight analog channels, and it sits between the "
                    "interfaces and the desk &mdash; and everyone knows D-subs are a pain. The PlayAUDIO boxes do "
                    "a similar job for around $1,200; the Dante-capable DirectOut unit is over $3,000. All of "
                    "them need a hardware interface on each machine, and the analog ones can&rsquo;t switch a "
                    "source that arrives at the console digitally. On a dLive you can already build the backup "
                    "&mdash; an Action that moves each channel&rsquo;s input source to the B machine, or a Scene "
                    "that takes every insert out when the plugin server dies. What was missing was something "
                    "that fires it faster than a person can. So I wrote that.",
                ],
            ),
            what=dict(
                kicker="In detail",
                items=[
                    ("Listens for a pilot tone.",
                     "A continuous tone on the path you can&rsquo;t afford to lose &mdash; from the app&rsquo;s own "
                     "generator or your own. Any input on any interface the Mac or PC can see (Dante, SoundGrid, "
                     "MADI, Thunderbolt, USB, PCIe), on any channel."),
                    ("Fires your backup when it drops.",
                     "Sent to the console roughly 150&ndash;250 ms after the tone drops, the way that desk does it. On a dLive, a Scene recall, a "
                     "console Action, or both. On an Avantis, a mute swap &mdash; the A inputs muted and the B inputs "
                     "unmuted, sent together &mdash; with a Scene first if you choose one. On an SQ, a mute swap, "
                     "inserts out, or a Scene. On a WING, a Scene first, then inserts out and Main/Alt. On a DiGiCo "
                     "SD or Quantum, a macro you build, then a snapshot by number. You build the backup once, on the "
                     "console, the way you&rsquo;d build it anyway."),
                    ("Main and backup playback, no switching hardware.",
                     "Both playback machines feed the console directly &mdash; over Dante Virtual Soundcard, the "
                     "SoundGrid driver, or any interface. On a dLive an Action switches each channel&rsquo;s input "
                     "source from Preamp A to B; on a WING the inputs switch to their alt source; on an Avantis or an "
                     "SQ the A inputs mute as the B inputs open. Whatever the tracks run in &mdash; Ableton Live, "
                     "Reaper, Logic, Cubase &mdash; makes no difference."),
                    ("The &ldquo;inserts out&rdquo; scene, automated.",
                     "If you mix through SuperRack, SuperRack Performer, LiveProfessor, Gig Performer, MainStage "
                     "or another plugin host, you already have the Scene that bypasses every insert. Pilot Tone "
                     "Trigger pulls it the instant the server stops passing the tone. On an SQ or a WING it can take "
                     "the inserts out itself, and put them back in on Signal OK."),
                    ("Holds through a Scene recall.",
                     "On an Avantis, an SQ or a WING, a Scene recall can put mutes, inserts and Main/Alt back as the "
                     "Scene stored them, so Pilot Tone sends its side again after every recall Console Bridge hears. "
                     "On a WING it reads each switch back and sends again any the desk didn&rsquo;t take; if it still "
                     "isn&rsquo;t applied, the tile says &ldquo;Not applied on the desk&rdquo; in red."),
                    ("Each console keeps its own outputs.",
                     "Switch Console Bridge between consoles and each one stays set up. Start is refused, saying why, "
                     "until the outputs are set up for the console it&rsquo;s on, so nothing is sent to the wrong desk."),
                    ("Checks the tone is clean, not just present.",
                     "Signal Integrity watches how much of the incoming audio actually sits at the tone&rsquo;s "
                     "frequency, so clicks, dropouts, noise, clipping and a garbled tone all show up &mdash; the "
                     "ways a digital path degrades before it fails outright. Warn only, or fail over. Off by "
                     "default; tune it to your own rig."),
                    ("Fail back your way.",
                     "Automatically when the tone returns, or hold on the backup until you press Reset &mdash; so "
                     "the desk never flips back onto a source that just failed. Reset won&rsquo;t fire while the "
                     "tone is still missing. Flip A/B switches by hand any time, whatever the detector thinks."),
                    ("Catches a feed that&rsquo;s already dead.",
                     "Check level puts the chosen input on the meter for 10 seconds, so you see the tone arriving "
                     "before you press Start. Press Start on a path that&rsquo;s already down and it fails over "
                     "immediately."),
                    ("Fails safe.",
                     "Stopping the app, or the trial ending, sends nothing to the console. If the computer running "
                     "it dies, nothing is sent either &mdash; the show stays exactly where it was."),
                    ("Never switches late on its own.",
                     "If Console Bridge or the console is briefly away, a failover goes the moment the connection is "
                     "back, within 10 seconds. After that it&rsquo;s held: the tile reads Failover not delivered "
                     "and the bar becomes Send failover now, so you decide whether the console should still "
                     "switch. A side the console already has is never sent again."),
                    ("Know it works before doors.",
                     "The Connection line says whether the console is reached, through the free "
                     "<a href=\"/products/console-bridge/\">Console Bridge</a>. The menu-bar icon (a tray icon on "
                     "Windows) shows tone present, tone lost, degraded, and restored but still on the backup, and "
                     "pulses amber while the console can&rsquo;t be reached."),
                    ("Gentle on the show interface.",
                     "One input channel, a large buffer, and it never changes the sample rate."),
                    ("Stream Deck control.",
                     "Run, Auto / Latch, Reset, Flip A/B and the tone generator on Bitfocus Companion keys, with a "
                     "status tile that goes red on a lost tone, amber when latched on the backup and violet when "
                     "Signal Integrity sees damage. With the <a href=\"/products/companion/\">free dylanmaudio Companion module</a>."),
                ],
            ),
            who=dict(
                kicker="Who uses it",
                paras=[
                    "Playback engineers and techs running tracks into a dLive, an Avantis, an SQ, a WING or a "
                    "DiGiCo; FOH and monitor engineers mixing through Waves or a native plugin host; theatre and "
                    "worship productions with a backup machine and nobody spare to watch it. It needs one of those "
                    "consoles, a Mac or a Windows PC on the network with the free Console Bridge, and the backup "
                    "path already patched to the console.",
                ],
            ),
            faq=dict(
                kicker="Questions",
                items=[
                    ("Does this replace a Radial SW8 or an iConnectivity PlayAUDIO?",
                     "On a console it works with, yes &mdash; that&rsquo;s what it&rsquo;s for. Those boxes switch "
                     "analog outputs upstream of any console, and if that&rsquo;s what you need, they&rsquo;re the "
                     "right tool. Pilot Tone Trigger switches at the console instead, so it costs nothing in "
                     "hardware, works with digital sources, and needs the backup path patched to spare inputs."),
                    ("Which consoles does it work with?",
                     "The Allen &amp; Heath dLive, Avantis and SQ, the Behringer WING, and the DiGiCo SD and Quantum, "
                     "through Console Bridge 1.5.0 or later. The Avantis and the SQ have no Actions, so there a "
                     "failover is a mute swap (on the SQ, inserts out too), with a Scene if you choose one. "
                     "<a href=\"/#contact\">Tell me</a> which desk you&rsquo;d like next. (Time Code Tool already "
                     "works with anything.)"),
                    ("My playback comes in over Dante Virtual Soundcard. Can hardware switchers handle that?",
                     "Not the analog ones. This can: the tone is just another channel, and the switch happens on "
                     "the console."),
                    ("What happens when the Waves server crashes mid-show?",
                     "If it stops passing the tone, Pilot Tone Trigger pulls the backup you built: the Scene with "
                     "every insert out, the inserts themselves on an SQ or a WING, or your macro on a DiGiCo. Audio "
                     "carries on through the console; nobody has to find the panic button."),
                    ("Isn&rsquo;t another computer just another thing that can fail?",
                     "If Pilot Tone Trigger stops &mdash; or the computer does &mdash; nothing is sent, and the console "
                     "stays on the main rig exactly as it was. It can only ever fire the backup you built."),
                    ("How fast is it?",
                     "Roughly 150&ndash;250 ms from the tone dropping to the switch, with the detector&rsquo;s "
                     "defaults: a 50 ms dropout hold and a 30 ms envelope release. That&rsquo;s an estimate, "
                     "not a figure measured on a console."),
                    ("What does it need?",
                     "One of those consoles, a Mac or a Windows PC on the console&rsquo;s network with the free "
                     "Console Bridge (1.5.0 or later), a pilot-tone feed into any audio input, and the backup built "
                     "on the console."),
                    ("Windows? Intel Macs?",
                     "Both. Pilot Tone Trigger runs on Windows 10 and 11 (64-bit), in the system tray, and on Apple "
                     "Silicon and Intel Macs with macOS 11 or later. On Windows it reaches the console through "
                     "Console Bridge for Windows, and Dante Virtual Soundcard channels show as DVS Receive and DVS "
                     "Transmit. A licence&rsquo;s two activations can be on a Mac or a PC."),
                    ("Does it phone home?",
                     "No analytics, no telemetry. Activating the licence is the only network call; Check for updates "
                     "runs only when you press it, and nothing goes online while a trigger is armed. A licence "
                     "covers two computers, Mac or PC &mdash; show machine and spare."),
                ],
            ),
        ),
    ),
    "time-code-tool": dict(
        name="Time Code Tool", abbr="TCT", tag="Universal", accent="blue", hue="tct",   # violet from 1.5.0 (4 Dec)
        icon="time-code-tool.png", gallery=True, affiliated=False, status="buy", trial=True, price="$69",
        store=CHECKOUT["time-code-tool"], trial_store=CHECKOUT["time-code-tool-trial"], youtube="jzz60YskJdg",
        os="macOS 11+, Windows 10 and 11",
        glance=[("Platform", "macOS 11+ &middot; Windows 10 &amp; 11"), ("Chip", "Apple Silicon, Intel &amp; 64-bit PC")],
        # Search-facing title/description (the page <title> and meta description).
        seo_title="Time Code Tool — SMPTE timecode generator &amp; monitor for Mac and Windows",
        seo_desc=("SMPTE timecode generator, monitor and converter for Mac and Windows. Read LTC or MTC, check its "
                  "health, convert at any frame rate, render LTC to WAV. Free trial."),
        tagline="SMPTE timecode generator, monitor and converter — on your Mac or PC.",
        lead=("Generate, monitor and convert SMPTE timecode — LTC and MTC — with an app that does the job "
              "of a rack timecode clock and shows you what your timecode is actually doing. Read incoming LTC or MTC and "
              "see exactly how healthy it is; send it on clean as LTC, MTC or both, at the same frame "
              "rate or a different one; or run it as the timecode master and render sample-accurate "
              "LTC to a WAV. A far steadier endpoint than piping LTC straight into a DAW. Works with "
              "any console or application that needs timecode."),
        features=[
            "Read + monitor LTC or MTC — lock, frame rate, freewheel, missed / misread / jumped frames",
            "Convert in any direction — LTC → MTC, MTC → LTC, LTC → LTC, MTC → MTC — or both outputs at once",
            "Frame-rate conversion on either output (23.976 / 24 / 25 / 29.97 DF / NDF / 30)",
            "Generate mode — LTC and MTC from one clock; render sample-accurate LTC to a WAV",
            "Virtual audio and MIDI ports, in and out — timecode between apps on one Mac (on Windows, MTC through loopMIDI)",
            "Works with any console or application that needs timecode — audio, lighting, video, playback, pyro",
            "Mac and Windows — Apple Silicon and Intel Macs, and Windows 10 and 11 in the system tray",
            "Full-featured 20-minute trial",
        ],
        specs=["LTC → MTC", "MTC → LTC", "frame-rate convert", "timecode monitor", "LTC→WAV", "universal"],
        # Long-form page copy (rendered by build_products.longform). Source:
        # dylanmaudio-marketing, briefs/done/time-code-tool-copy-draft.md §3.
        longform=dict(
            story=dict(
                kicker="Why I built it",
                paras=[
                    "I was sending LTC into my DAW over an audio network driver and it kept dropping the "
                    "odd frame. I fixed it the usual way: a hardware timecode clock in the rack, which "
                    "would freewheel, convert frame rates and turn LTC into MTC. It was rock solid. It was "
                    "also about $1,000 for something that mostly sat there looking nice, and when a tour "
                    "came along where I needed a smaller rack, I wrote the software version. It turned out "
                    "to be better at the part the box couldn&rsquo;t do &mdash; telling me <em>what</em> "
                    "was wrong with the timecode.",
                ],
            ),
            what=dict(
                kicker="In detail",
                items=[
                    ("Reads LTC or MTC, and tells you how healthy it is.",
                     "Linear timecode (LTC, the SMPTE audio signal) from any audio input, or MIDI Time Code "
                     "(MTC) from any MIDI port. A large readout, lock and freewheel state, the detected frame "
                     "rate, and separate counts of missed, misread and jumped frames &mdash; so you can tell a "
                     "bad source from a bad path."),
                    ("Converts in any direction.",
                     "LTC to MTC, MTC to LTC, LTC to LTC, MTC to MTC. Run both outputs together and one "
                     "incoming feed leaves as LTC for video and MTC for lighting."),
                    ("Converts frame rates.",
                     "Each output follows the input or converts to the rate you set: 23.976, 24, 25, 29.97 "
                     "drop-frame and non-drop, 30."),
                    ("Cleans up what it&rsquo;s given.",
                     "A single misread frame is ridden through instead of sending everything downstream to "
                     "the wrong place and back. A dropout is freewheeled. A real relocate still follows, one "
                     "frame later, and is written to the log with the reason."),
                    ("Generates timecode.",
                     "With no input, it free-runs as the timecode master &mdash; LTC and MTC from one clock, "
                     "at the start time, frame rate and level you choose."),
                    ("Renders LTC to a WAV.",
                     "Sample-accurate LTC files with your choice of start, length, frame rate, sample rate, "
                     "bit depth and level. Drop it on a track in your playback session."),
                    ("Passes timecode between apps on one Mac.",
                     "An optional virtual audio device carries LTC in and out, and virtual MIDI ports carry "
                     "MTC in and out. No loopback cables, no separate routing utility. (The virtual audio "
                     "device needs macOS 13 or later. On Windows there isn&rsquo;t one, and MTC goes through "
                     "ports you make in loopMIDI.)"),
                    ("Stream Deck control.",
                     "Transport, mode, inputs and outputs and the generator on Bitfocus Companion keys, and a "
                     "four-key HH MM SS FF readout &mdash; green while locked, amber in freewheel. With the "
                     "<a href=\"/products/companion/\">free dylanmaudio Companion module</a>."),
                ],
            ),
            who=dict(
                kicker="Who uses it",
                paras=[
                    "Anyone who sends or chases timecode from a Mac or a PC: playback engineers running Ableton Live "
                    "or Reaper; lighting programmers whose software wants MTC when the show sends LTC; video "
                    "and media-server operators; theatre sound with QLab; pyro and show control; FOH and "
                    "monitor engineers running timecode-driven console automation. It doesn&rsquo;t care what "
                    "console, desk or application is on the other end.",
                ],
            ),
            faq=dict(
                kicker="Questions",
                items=[
                    ("My DAW drops or misreads LTC frames arriving over an audio network driver. Will this help?",
                     "That&rsquo;s the problem it was built for. Read the LTC in Time Code Tool instead and give "
                     "the DAW clean MTC on the virtual port, or regenerated LTC. The frame counters will also "
                     "show you whether frames are being lost on the way in."),
                    ("Can it convert LTC to MTC for lighting software that only takes MIDI timecode?",
                     "Yes &mdash; to a virtual MIDI port for software on the same Mac (a loopMIDI port on Windows), "
                     "or to any MIDI interface for a console or another computer."),
                    ("Is it a replacement for a hardware timecode clock such as a Rosendahl MIF4 or a CB Electronics TC-5?",
                     "For reading, converting LTC and MTC, frame-rate conversion, freewheeling and regenerating "
                     "clean timecode, on a computer that&rsquo;s already in your rig &mdash; that&rsquo;s what I use it "
                     "for. Those boxes are excellent, and they do two things this doesn&rsquo;t: word clock and "
                     "video reference. Time Code Tool is LTC and MTC only. If you need those, or timecode with "
                     "no computer involved, buy the box."),
                    ("I used Lockstep. Is this a replacement?",
                     "It does what Lockstep did &mdash; LTC in, MTC out &mdash; and the other directions, "
                     "natively on Apple Silicon, and it&rsquo;s maintained."),
                    ("Can I just make an LTC WAV file?",
                     "Yes, offline, at any frame rate including drop-frame. Or download a ready-made hour "
                     "from the <a href=\"/ltc-wav/\">free LTC WAV files</a>."),
                    ("Windows? Intel Macs?",
                     "Both. Time Code Tool runs on Windows 10 and 11 (64-bit), in the system tray, and on Apple "
                     "Silicon and Intel Macs with macOS 11 or later. On Windows it reads and generates LTC and MTC "
                     "as on the Mac, on any audio interface or Dante Virtual Soundcard channel; there&rsquo;s no "
                     "Time Code Tool LTC device, and the MTC ports are ones you make in <a "
                     "href=\"https://www.tobias-erichsen.de/software/loopmidi.html\" target=\"_blank\" "
                     "rel=\"noopener\">loopMIDI</a> (the Quick Reference shows how). "
                     "It&rsquo;s a separate app by Tobias Erichsen, free for private, non-commercial use. If you&rsquo;d use it for paid work, he asks you to email him. A licence&rsquo;s two "
                     "activations can be on a Mac or a PC."),
                    ("Does it phone home?",
                     "No analytics, no telemetry. Activating the licence is the only network call, and a "
                     "licence covers two computers, Mac or PC &mdash; the show machine and the spare."),
                ],
            ),
        ),
    ),
}

# Each app's own colour, from the apps repo's shared/brand.py (BRAND, the main
# colour; on main since 17 Nov 2026). A product page takes its app's hue when
# its PRODUCTS entry sets hue=<id>: app by app, as each app ships in its colours
# (operator, 1 Dec 2026). The site's own blue (#4fa3f7) stays for everything
# dylanmaudio: the wordmark, the nav, the home page. Buttons keep the site's dark
# text on every hue: the apps' white text is under WCAG AA on teal, violet, blue
# and red (about 4:1); the dark text is 4.7:1 or better on all six.
HUES = {
    "bridge": "#4db0ec",   # Console Bridge (MIDI Bridge), light blue
    "tlt":    "#edd473",   # Talk Light Trigger, soft yellow
    "ptt":    "#0b8ba2",   # Pilot Tone Trigger, teal
    "tct":    "#9d5bf4",   # Time Code Tool, violet
    "cxc":    "#2e80f2",   # Console Control, the family blue
    "sr":     "#ea3c43",   # Show Recorder, record red
    "mk":     "#ea3c43",   # mitrokicks: its own record red (the plugin's Source/Theme.h `red`)
}

REQUIREMENTS = "macOS 11 or later &middot; Apple Silicon and Intel"


# Cloudflare Web Analytics beacon token (cookieless, no consent banner needed).
# Paste the token from cloudflare.com/web-analytics here, then rebuild + deploy.
# Empty = analytics off (pages build byte-identical without it).
CF_BEACON_TOKEN = "d20d574500344548bef2df8dba76b57d"


def inject_analytics(html_str: str) -> str:
    """Insert the Cloudflare Web Analytics beacon before </body>, if a token is set."""
    if not CF_BEACON_TOKEN:
        return html_str
    snippet = ('<script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
               'data-cf-beacon=\'{"token": "' + CF_BEACON_TOKEN + '"}\'></script>\n')
    return html_str.replace("</body>", snippet + "</body>", 1)


# Self-timed sale guard. A sale's elements are built hidden (.sale-only) beside
# the regular price (.sale-reg), so the page shows the regular price without
# JavaScript, before the sale and after it. Between [data-sale-from] (00:00) and
# [data-sale-until] (23:59:59), in the visitor's own time zone, it swaps them,
# and puts the code into each Buy link marked data-sale-code, so a buyer from
# the site doesn't have to type it (Lemon Squeezy's checkout[discount_code]).
# One push before the sale covers its start and its end. Uses the native
# `hidden` attribute (see the [hidden]{display:none!important} rule in the CSS).
SALE_GUARD_JS = (
    "(function(){var s=document.querySelector('[data-sale-until]');if(!s)return;"
    "var now=Date.now(),end=new Date(s.getAttribute('data-sale-until')+'T23:59:59').getTime(),"
    "f=s.getAttribute('data-sale-from'),on=now<=end&&(!f||now>=new Date(f+'T00:00:00').getTime());"
    "document.querySelectorAll('.sale-only').forEach(function(e){e.hidden=!on;});"
    "document.querySelectorAll('.sale-reg').forEach(function(e){e.hidden=on;});"
    "if(on){document.querySelectorAll('a[data-sale-code]').forEach(function(a){try{var u=new URL(a.href);"
    "u.searchParams.set('checkout[discount_code]',a.getAttribute('data-sale-code'));a.href=u.toString();}catch(e){}});}})();"
)


# UTM pass-through: copies utm_* (and gclid) from the page URL onto every
# store checkout link as Lemon Squeezy custom data, so an order can be traced
# to the ad that sent it. Stores nothing on the visitor's device, loads nothing
# from third parties, and only acts on the current page load — a visitor who
# comes back later by typing the address counts as organic. The values come
# back on the order_created webhook as meta.custom_data. Operator-approved
# 2026-09-23 (dylanmaudio-marketing, briefs/paid-advertising.md §4.3).
# Links to the licence service's /buy/<slug> get the tags as plain utm_* /
# gclid instead: that route reads them and puts them on whichever checkout
# it sends the buyer to (services/licence-worker/README.md, apps repo).
# Links to the site's own pages carry them too, in the address, so a visitor
# who lands on one page from an ad and clicks through to another still buys
# or signs up tagged (MARKETING MANAGER, 26 Dec 2026). Left alone: "#" links,
# same-page anchors, files (a .pdf, .dmg, .png …), links marked download, and
# every other outside link. Only UTM_KEYS — never fbclid, which identifies a
# click, not a campaign; the privacy page promises campaign tags only.
# with_utm() puts it on a page that doesn't build it in; build_redirects passes
# the same keys on to a site destination.
UTM_KEYS = ("utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid")
_UTM_KEYS_JS = "[" + ",".join(f"'{k}'" for k in UTM_KEYS) + "]"
UTM_PASS_JS = (
    "(function(){try{var q=new URLSearchParams(location.search),keys=" + _UTM_KEYS_JS + ",got=[];"
    "keys.forEach(function(k){var v=q.get(k);if(v){got.push([k,v.slice(0,100)]);}});if(!got.length)return;"
    "document.querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href'),u;"
    "if(!h||h.charAt(0)==='#')return;try{u=new URL(a.href);}catch(e){return;}"
    "if(h.indexOf('" + STORE_URL + "/checkout/')===0||h.indexOf('" + LICENCE_URL + "/buy/')===0){"
    "var ls=u.origin==='" + STORE_URL + "';"
    "got.forEach(function(kv){u.searchParams.set(ls?'checkout[custom]['+kv[0]+']':kv[0],kv[1]);});"
    "a.href=u.toString();return;}"
    "if(u.origin!==location.origin||a.hasAttribute('download'))return;"
    "var seg=u.pathname.split('/').pop();if(seg.indexOf('.')>=0&&!/\\.html?$/i.test(seg))return;"
    "if(u.pathname===location.pathname&&u.hash)return;"
    "got.forEach(function(kv){u.searchParams.set(kv[0],kv[1]);});a.href=u.toString();});}catch(e){}})();"
)


def with_utm(html_str: str) -> str:
    """Add UTM_PASS_JS before </body>, unless the page already carries it."""
    if UTM_PASS_JS in html_str:
        return html_str
    return html_str.replace("</body>", "<script>" + UTM_PASS_JS + "</script>\n</body>", 1)


def abs_url(path: str) -> str:
    return SITE_ROOT.rstrip("/") + "/" + path.lstrip("/")


def seo_head(canonical: str, title: str, description: str, *, image: str = OG_IMAGE,
             og_type: str = "website", noindex: bool = False, ld=None) -> str:
    """Canonical + Open Graph + Twitter Card (+ optional JSON-LD) tags for one page.

    `canonical` is a site-relative path ("/", "about.html", "products/x/").
    `noindex` keeps a page out of search (parked product pages) — the page stays
    crawlable so Google can *see* the noindex; it's simply left out of sitemap.xml.
    """
    url, img = abs_url(canonical), abs_url(image)
    parts = []
    if noindex:
        parts.append('<meta name="robots" content="noindex, follow">')
    parts += [
        f'<link rel="canonical" href="{url}">',
        f'<meta property="og:type" content="{og_type}">',
        '<meta property="og:site_name" content="Dylan [M] Audio">',
        f'<meta property="og:title" content="{title}">',
        f'<meta property="og:description" content="{description}">',
        f'<meta property="og:url" content="{url}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{title}">',
        f'<meta name="twitter:description" content="{description}">',
        f'<meta name="twitter:image" content="{img}">',
    ]
    if ld is not None:
        parts.append('<script type="application/ld+json">'
                     + json.dumps(ld, separators=(",", ":")) + '</script>')
    return "\n".join(parts)


def write(rel_path: str, html: str):
    """Write html to a repo-relative path, creating parent dirs."""
    dest = ROOT / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(html, encoding="utf-8")
    print("wrote", dest.relative_to(ROOT), f"({len(html)} bytes)")

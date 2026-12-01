#!/usr/bin/env python3
"""Generate the Show Recorder beta page -> sr-beta/index.html, served at
dylanmaudio.com/sr-beta.

For Show Recorder's beta testers (operator, 23 Oct 2026): what the app does,
how to get the beta, and how to use it - the getting-started guide as a web
page, as /cc-beta is Console Control's.

Unlisted: noindex, left out of sitemap.xml, and nothing on the site links
here. The operator sends the link. Show Recorder is not announced: the
operator chose to publish the page anyway (23 Oct), knowing the site's repo
is public. So the product's details live here, not in common.PRODUCTS,
where the home page, the nav and the other pages would pick them up; and
the page says nothing the copy bank keeps back - no price, no release date,
no free tier, no Stream Deck (the Companion module doesn't support it yet).

What comes from where:
- The tagline, lead and feature list: the marketing repo's copy bank
  (copy/app-descriptions.md, "Show Recorder": Tagline, Short, Store
  bullets; "chase" is "follow" since 0.2.7).
- The carousel is the beta's store set (hero and slides 02-10), in
  assets/cards/show-recorder-beta/: rendered by the marketing repo's
  build_sr_beta_slides.py and copied by its publish_site_cards.py.
- The guide is the same copy as those slides (checked against 0.2.14's
  apps/show-recorder/docs/REFERENCE.md); change both.
- The Quick Reference and Reference Manual are the PDFs the apps repo
  publishes into guides/ with each build.
"""
import common as C
import build_products as P
import build_beta as B          # the guide's building blocks and styles, shared with /cc-beta

SLUG = "sr-beta"
NAME = "Show Recorder"
ICON = "show-recorder.png"
VERSION = "0.2.17 BETA"          # with the MIDI Bridge 1.5.0 beta, a second file on the store page (since 0.2.15, 28 Oct 2026)
BETA_UNTIL = "1 January 2027"    # 0.2.17's own date (its CHANGELOG); earlier betas stop recording after 30 Nov
DOWNLOAD = C.CHECKOUT["show-recorder-beta"]
CARDS = "show-recorder-beta"
FEEDBACK = "mailto:dylan@dylanmaudio.com?subject=Show%20Recorder%20beta"
MANUAL = "/guides/show-recorder-reference-manual.pdf"
QUICK_REF = "/guides/show-recorder-quick-reference.pdf"

TAGLINE = "The DAW built for live sound. Your 2-track, mastered by the time the show ends."   # locked in 7 Nov 2026
LEAD = ("Multitrack recording for live shows, built for FOH. Record every channel from any console, play it back "
        "for a virtual soundcheck, and leave the gig with a finished stereo mix and stems, mixed and mastered "
        "inside the app.")
FEATURES = [
    "Any console, any audio interface: Dante, MADI, USB",
    "Virtual soundcheck: every track back out its own output",
    "The finished mix built in: EQ, compression, tape, clipper and limiter on the buses and master",
    "Find Songs, then export the stereo mix and stems per song, loudness measured",
    "Record at 48 kHz from a 96 kHz system, converted as it records",
    "Show-safe: disk time and FAT32 warnings, crash recovery, dropouts marked, Lock",
    "Timecode in and out: stamped takes, record on timecode, follow in playback",
]

# ---------------------------------------------------------------- the guide
# The beta slides' copy (dylanmaudio-marketing store-assets/build_sr_beta_slides.py).

NEW = [  # 0.2.17 against 0.2.15 (what testers held): the CHANGELOGs of 0.2.16 and 0.2.17 as built (f9b26552),
         # chosen by STRATEGY: Show Recorder release, 18 Nov 2026; the same points as the testers' upload note
    ("Every channel its own, at any rate.",
     "At a session rate different from the interface&rsquo;s &mdash; 48 kHz from a 96 kHz Dante network, say "
     "&mdash; each track now records its own input, past 32 channels too, and plays back only where it&rsquo;s "
     "patched. Earlier betas could record the wrong input, or a mix of inputs, on some tracks. The interface label "
     "shows both rates: &ldquo;recording 48 kHz &middot; interface 96 kHz&rdquo;."),
    ("Sample rate conversion, your choice.",
     "A new setting, in the Recording panel and <b>Settings &rarr; Recording</b>. Off, a session runs at the "
     "interface&rsquo;s rate; On, you can record at another rate, as before. If you already use Show Recorder it "
     "starts On, so nothing changes until you choose; on a new install it starts Off. New sessions also have a rate "
     "of their own: <b>Settings &rarr; Recording &rarr; New sessions record at</b>. During a take, don&rsquo;t "
     "change the interface&rsquo;s sample rate or its clock master: if it changes, press Stop and then Record."),
    ("256-channel interfaces.",
     "A 256-channel interface, a DAD Core 256 for example, now records and plays. Converting between rates at the "
     "full 256 channels in and 256 out drops audio on an M1 Pro: if you need every channel, run the session at the "
     "interface&rsquo;s own rate."),
    ("Takes that come back.",
     "Each track holds 10 seconds of audio on its way to the disk, so a drive held up for a few seconds no longer "
     "costs audio. After a crash or a power cut the take comes back with its markers and renamed tracks, and a take "
     "Stop couldn&rsquo;t save, on a full disk say, comes back when the session next opens."),
    ("Markers and regions.",
     "A click on a region selects it and leaves the playhead where it is; double-click to rename it. A click on a "
     "marker goes to it; right-click to rename or delete. <kbd>[</kbd> twice while playing goes back two markers."),
    ("And more.",
     "New Session asks where to save the show; <b>Mute all</b> for the Sub-Mixer and Sync and the Multitrack "
     "outputs; holding Space no longer stops a take and then plays; Record, Stop and Play no longer wait for an "
     "Import Audio or a Save As that&rsquo;s copying files."),
]

WHAT = [
    ("Every input, its own file.",
     "Broadcast WAV or FLAC, 44.1 to 192 kHz: record at 48 kHz from a 96 kHz system, converted as it records. "
     "Every file is stamped with where it starts."),
    ("Built for the whole show.",
     "Disk time against the show&rsquo;s length before you start, a take recovered after a crash, every dropout "
     "counted and marked."),
    ("The mix, ready at Stop.",
     "Render the mix during each take, WAV and MP3, through the Mixer and the mastering chain: hand it over that "
     "night."),
    ("Songs, mix and stems.",
     "Find Songs splits the show at its gaps; export the stereo mix and the stems for the show, each song or a "
     "selection."),
]

FIRST_SESSION = [
    ("Choose the interfaces",
     "<b>Settings &rarr; Audio</b> (<kbd>⌘,</kbd>): the Multitrack interface every track records from, and "
     "Sub-Mixer and Sync out for the mix, click and timecode."),
    ("Start a session",
     "<b>New Session</b> (<kbd>⌘N</kbd>): empty, from last night&rsquo;s session, from a template, or from the "
     "console."),
    ("Bring in the console&rsquo;s names",
     "<b>Sync from Console</b> (<kbd>⌃⌥R</kbd>) reads every channel&rsquo;s name and colour from a dLive, an SQ, "
     "a Wing or a DiGiCo SD, through the MIDI Bridge 1.5 beta (a second download with this one), and shows what would change first."),
    ("Patch",
     "Select tracks, type the first channel, then <b>Inputs</b> to cascade them, or click and drag in the Patch "
     "Matrix."),
    ("Arm",
     "Click <b>Arm</b> at the top of the arm column, or <kbd>⌃⌥A</kbd>. <kbd>⌥</kbd>-click a track&rsquo;s arm "
     "button to make it rec-safe."),
    ("Check before you record",
     "The Recording panel: time left on the disk against the show&rsquo;s length. <b>Before You Record</b> "
     "(<kbd>⌃⌥P</kbd>) lists anything that would make the take wrong."),
    ("Record",
     "<kbd>⌃⌥Space</kbd>, or 3 on the number pad. During a take Space only ever stops. At Stop the take is placed "
     "on its tracks and the session saved."),
    ("Find the songs, export",
     "<b>Find Songs</b> (the Markers menu) makes a region for every song; <b>Export</b> (<kbd>⌘E</kbd>) writes "
     "the mix and the stems."),
]

SHOW_SAFE = [
    ("A take is never lost.",
     "If the app or the Mac stops mid-take, the take is recovered when the session next opens, up to the last "
     "moment written."),
    ("Dropouts, counted and marked.",
     "The counter in the toolbar is zero in a quiet show. Each dropout is a &#9888; marker where it happened."),
    ("Every take, written twice.",
     "<b>Settings &rarr; Recording</b>: a second drive gets the whole session. A slow or unplugged copy never "
     "touches the main recording."),
    ("The downbeat you were late for.",
     "Pre-record: Off, 2, 5 or 10 s. Every take starts with the seconds before you pressed Record."),
]

TIMECODE = [
    ("Every take at its code.",
     "The first take that sees code sets the timeline to the hour; takes land at their code to the sample, so a "
     "run&rsquo;s nights line up."),
    ("Record when timecode runs: AUTO.",
     "The <b>AUTO</b> button in the transport row. A take starts when the code locks and stops when it&rsquo;s been "
     "gone 5 seconds, or keeps recording until you stop it."),
    ("Playback follows the show.",
     "<b>Follow timecode</b> in playback: a virtual soundcheck driven by the show&rsquo;s own code. Never during "
     "a take."),
    ("LTC and MTC for the desk.",
     "Play timecode on the LTC row&rsquo;s output, or MTC out, so a console or show controller can chase Show "
     "Recorder."),
]

SOUNDCHECK = [
    ("Out where it came in.",
     "One click sets every track&rsquo;s output to its input: the virtual soundcheck patch."),
    ("Soundcheck mute and solo.",
     "Beside each output: what plays to the console. They change nothing recorded or exported."),
    ("The desk follows the show.",
     "Scene recalls become markers during a take, named as the desk shows them; <b>Recall scenes in playback</b> "
     "puts the console in the right scene wherever you jump. On a dLive, a Wing or a DiGiCo SD, through MIDI "
     "Bridge."),
    ("Gapless, to the sample.",
     "Drag across the ruler to loop a section; <kbd>⇧L</kbd> switches it off and on. A take always runs straight "
     "through."),
]

AFTER = [
    ("A region for every song.",
     "<b>Find Songs</b> splits at the L/R Mix&rsquo;s quiet gaps, ready to rename. Run it again and the regions "
     "you placed are kept."),
    ("A mastering chain.",
     "EQ, compressor, tape, clipper and limiter on the master; EQ and a compressor on each bus. Every stage heard "
     "live."),
    ("Mix and stems, per song.",
     "WAV or MP3, normalized to a LUFS target under a true-peak ceiling if you like, with a CUE sheet for the "
     "whole show."),
    ("Loudness and phase.",
     "The FOH meter: momentary, short-term and integrated loudness, true peak and correlation, of the L/R Mix as "
     "it comes in, or the master in playback."),
]

KEYS = [  # 0.2.14's defaults (REFERENCE.md, "Keyboard shortcuts"): Console Control's since 0.2.7
    (["Space"], "Play / stop (a take: stop only)"),
    (["⌃⌥Space"], "Record"),
    (["Home"], "Go to start"),
    (["T"], "Go to a timecode or a time"),
    (["⌘N", "⌘O", "⌘S"], "New / open / save"),
    (["⌃⌥A", "⌃⌥D"], "Arm / disarm every track"),
    (["⇧A"], "Arm the selected tracks"),
    (["⌥M", "⌥⇧M"], "Marker / named marker"),
    (["[", "]"], "Previous / next marker or region"),
    (["⇧L"], "Loop off / on"),
    (["S"], "Split clips at the playhead"),
    (["⌃⌥R"], "Sync from Console"),
    (["⌃⌥P"], "Before You Record"),
    (["⌘E"], "Export"),
    (["⇧⌘M"], "Meters"),
    (["0", "3"], "Number pad: play-stop / record"),
]

TROUBLE = [
    ("var(--green)", "Zero", "Nothing lost: the disk, the interface and the engine all kept up."),
    ("var(--amber)", "A number", "Something cost the recording audio. Each is a &#9888; marker where it happened."),
    ("var(--red)", "NOT RECORDING", "The take&rsquo;s time stood still. Stop and start the take; if it happens "
                                    "again, a bigger buffer (Settings &rarr; Audio), and send the log."),
    ("var(--red)", "A red input", "Patched past the interface&rsquo;s inputs: it records nothing. Record names it."),
    ("var(--amber)", "Load amber or red", "The engine is near its deadline: a bigger buffer in Settings &rarr; "
                                          "Audio. It monitors nothing, so you hear no difference."),
]
TROUBLE_NOTE = ("<b>Something went wrong?</b> Click <b>Export log</b> in the footer: a diagnostics zip lands on your "
                "Desktop. Send it with <b>Send feedback</b> beside it, or to "
                f'<a href="{FEEDBACK}">dylan@dylanmaudio.com</a>. Nothing leaves your Mac unless you send it.')

THE_BETA = [
    ("Until the date, everything works.",
     "On any number of tracks. The end date is on the window from the first launch, and the last two weeks warn "
     "at every launch."),
    ("After the date, it opens, plays, edits and exports.",
     "Your sessions stay yours. It starts no new recording until you install the current version."),
    ("A show is never interrupted.",
     "The date is checked once, at launch: a session that runs past midnight on the last day keeps recording."),
    ("You need a Mac and an audio interface.",
     "macOS 11 or later, Apple Silicon. Any interface the Mac sees: Dante, MADI, USB. The MIDI Bridge 1.5 beta, a "
     "second download with this one, for the console features. No analytics, no telemetry."),
]


def ctas(discord_label="Beta feedback"):
    return (f'<a href="{DOWNLOAD}" target="_blank" rel="noopener" class="btn btn-primary">Download the beta &mdash; free '
            f'<span class="arw">&rarr;</span></a>'
            f'<a href="{QUICK_REF}" class="btn btn-ghost" target="_blank" rel="noopener">Quick Reference (PDF) &#8599;</a>'
            f'<a href="{MANUAL}" class="btn btn-ghost" target="_blank" rel="noopener">Reference Manual (PDF) &#8599;</a>'
            f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} '
            f'{discord_label}</a>')


def build():
    p = dict(name=NAME, icon=ICON, gallery=True)
    title = f"{NAME} beta — Dylan [M] Audio"
    desc = (f"The {NAME} beta: multitrack recording for live shows, free until {BETA_UNTIL}. "
            "What it does, how to get it, and your first session.")
    seo = C.seo_head(f"{SLUG}/", title, desc, image=f"assets/{ICON}", noindex=True)
    features = "".join(f"<li>{P.CK}<span>{f}</span></li>" for f in FEATURES)
    glance = [("Version", VERSION), ("Beta until", BETA_UNTIL), ("Price", "Free during the beta"),
              ("Platform", "macOS 11+"), ("Chip", "Apple Silicon"),
              ("Interfaces", "Any the Mac sees: Dante, MADI, USB"),
              ("Console", "Any; names and scenes from the dLive, SQ, Wing and DiGiCo SD"),
              ("Needs", "MIDI Bridge 1.5 beta, a second download, for the console features")]
    glance_rows = "".join(f'<div class="srow"><span class="k">{k}</span><span class="v">{v}</span></div>'
                          for k, v in glance)

    guide = "".join([
        B.block(B.kick(f"New in {VERSION.replace(' BETA', '')}")
                + "<p>Since 0.2.15. The full list comes with the download.</p>" + B.items(NEW), "new"),
        B.block(B.kick("What it is")
                + "<p>A multitrack recorder for front of house, from any console through any audio interface. Built "
                  "to be left running for a whole show and trusted, with the after-show work in the same window.</p>"
                + B.items(WHAT)),
        B.block(B.kick("Your first session, in eight steps")
                + "<p>Set it up before doors, at the desk or at home with the interface.</p>"
                + B.steps(FIRST_SESSION), "start"),
        B.block(B.kick("Built to be left running all night")
                + "<p>What it does so you can watch the show, not the recorder.</p>" + B.items(SHOW_SAFE)),
        B.block(B.kick("Timecode, built in")
                + "<p>Patch the LTC row to the input carrying code, or follow MTC, and the header shows it: green "
                  "when locked.</p>" + B.items(TIMECODE)),
        B.block(B.kick("Virtual soundcheck, through the desk")
                + "<p>Every track plays back out its patched output: patch them to the console&rsquo;s inputs and "
                  "the show plays through the desk.</p>" + B.items(SOUNDCHECK)),
        B.block(B.kick("The mix and stems, before you leave")
                + "<p>The Mixer is the export mix: it never touches the recording or the console.</p>"
                + B.items(AFTER)),
        B.block(B.kick("The keys worth learning first")
                + "<p>Console Control&rsquo;s keys, since 0.2.7. Change any of them in Keyboard Shortcuts "
                  "(<kbd>⌃⌥K</kbd>), and hover over a button to see its key. All of them are in the "
                  f'<a href="{QUICK_REF}" target="_blank" rel="noopener">Quick Reference</a>.</p>'
                + B.keys(KEYS), "keys"),
        B.block(B.kick("Read the counter at the top of the window")
                + "<p>Zero in a quiet show. Click it for the details, and Reset.</p>"
                + B.states(TROUBLE, TROUBLE_NOTE)),
        B.block(B.kick(f"The beta, until {BETA_UNTIL}")
                + f"<p>This is {VERSION}: a full-featured beta. Every track, nothing switched off.</p>"
                + B.items(THE_BETA), "beta"),
    ])

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="description" content="{desc}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="icon" href="/assets/logo.png">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
{seo}
<style>{P.CSS}{B.CSS}</style>
</head>
<body class="product">
{P.nav("software")}

<section class="p-hero">
  <div class="p-hero-inner">
    <div class="p-id">
      <img src="/assets/{ICON}" alt="{NAME} app icon" width="72" height="72" />
      <div>
        <h1>{NAME}</h1>
        <div class="p-badges"><span class="tag">Beta &middot; {VERSION.replace(' BETA', '')}</span></div>
      </div>
    </div>
    <p class="p-tagline">{TAGLINE} Free to try until {BETA_UNTIL}.</p>
    <div class="p-cta-row">{ctas()}</div>
    <p class="beta-note">The download is a free checkout on the store: the links come by email, and <b>Check for
      Updates</b> in the app tells you when a new beta is out. <b>Already a tester?</b> The newest beta is in
      <a href="/orders/">your order</a>: sign in with the email you used, with no second checkout. For the console features &mdash; names, colours
      and scenes from the desk &mdash; <b>the MIDI Bridge 1.5 beta comes with it, as a second download</b>: install that too.
      Then see <a href="#new">what&rsquo;s new</a>, or start with <a href="#start">your first session</a>. The
      <a href="{QUICK_REF}" target="_blank" rel="noopener">Quick Reference</a> and the full
      <a href="{MANUAL}" target="_blank" rel="noopener">Reference Manual</a> are PDFs, also in the disk image.</p>
  </div>
</section>

{P.gallery_block(CARDS, p)}

<section><div class="wrap p-grid">
  <div class="p-body">
    <div class="kicker p-sec-k"><span class="tick">//</span>&nbsp; What it does</div>
    <p class="p-lead">{LEAD}</p>
  </div>
  <div>
    <ul class="feature-list">{features}</ul>
    <div class="side" style="margin-top:24px;">
      <div class="h">// The beta</div>
      {glance_rows}
    </div>
  </div>
</div></section>

<section class="lf"><div class="wrap">{guide}</div></section>

<section class="p-band"><div class="wrap"><div class="kicker" style="display:inline-block;">
  <span class="tick">//</span>&nbsp; {NAME} beta</div>
  <h2>Record your next show with it.</h2>
  <p>Free until {BETA_UNTIL}. Tell me what works, what doesn&rsquo;t and what you&rsquo;d want next &mdash; in the
    Discord, with Send feedback in the app, or at <a href="{FEEDBACK}">dylan@dylanmaudio.com</a>.</p>
  <div class="p-cta-row">{ctas("Join the Discord")}</div>
</div></section>

{P.FOOTER}

<script>
  {C.UTM_PASS_JS}
  {P.GALLERY_JS}
</script>
</body>
</html>"""
    C.write(f"{SLUG}/index.html", C.inject_analytics(html))


if __name__ == "__main__":
    build()

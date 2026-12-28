#!/usr/bin/env python3
"""Generate per-product pages at products/<slug>/index.html.

Data-driven from common.PRODUCTS. Set BUILD to the slugs to generate (others
are scaffolded later once their videos/copy are ready). Drop a YouTube id into a
product's `youtube` field in common.py and the facade becomes a lazy-loaded,
privacy-mode embed automatically.
"""
import html as htmlmod
import re
import common as C

# Which product pages to generate this run. All are built; nothing on the site
# links to a page until its product ships (home cards flip to "Learn more" then).
# Console Control is not in BUILD: its product page stays down until it
# launches (operator, 2026-09-21). The home page's "Coming soon" flagship
# card is separate (build_site.py) and stays. Add the slug back at launch.
BUILD = ["console-control", "midi-bridge", "talk-light-trigger", "pilot-tone-trigger", "time-code-tool", "companion",
         "show-recorder", "mitrokicks"]

# Slugs allowed into search results. Empty = every product page is parked
# (noindex + absent from sitemap). At launch, add the slug here AND to
# build_seo.PAGES so Google can index it.
INDEXED = {"console-control", "talk-light-trigger", "midi-bridge", "pilot-tone-trigger", "time-code-tool", "companion",
           "show-recorder", "mitrokicks"}

# An app's old name, shown beside the new one in its page's heading during a
# switchover (brief website-release-day-dec-2026 §5: "Console Bridge (formerly
# MIDI Bridge)" on the product page, its title and description, and the home
# page's software list). Drop the entry when the switchover ends.
FORMERLY = {"midi-bridge": "MIDI Bridge"}

CSS = """
  :root{--bg:#0b0e12;--surface:#12171d;--surface-2:#161b21;--border:#232b34;--hairline:#1a212a;
    --text:#e6edf3;--muted:#8b949e;--dim:#5a6573;--blue:#4fa3f7;--ac:var(--blue);--ac-rgb:79,163,247;--ac-hi:#6cb4fa;--green:#62d27a;--amber:#e89e3c;--red:#e85c5c;
    --sans:-apple-system,BlinkMacSystemFont,"SF Pro Display","SF Pro Text","Helvetica Neue",Arial,sans-serif;
    --mono:ui-monospace,"SF Mono",Menlo,Monaco,Consolas,monospace;--maxw:1120px;--pad:clamp(20px,5vw,48px);}
  *{box-sizing:border-box;} html{scroll-behavior:smooth;} html,body{margin:0;}
  body{background:var(--bg);color:var(--text);font-family:var(--sans);font-size:16px;line-height:1.6;
    -webkit-font-smoothing:antialiased;overflow-x:hidden;}
  a{color:inherit;text-decoration:none;} ::selection{background:rgba(79,163,247,0.28);}
  .wrap{max-width:var(--maxw);margin:0 auto;padding-inline:var(--pad);}
  .kicker{font-family:var(--mono);font-size:12px;letter-spacing:0.14em;text-transform:uppercase;color:var(--ac);}
  .kicker .tick{color:var(--dim);}
  /* toolbar */
  header.bar{position:sticky;top:0;z-index:50;background:rgba(11,14,18,0.82);backdrop-filter:blur(12px);
    -webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--hairline);}
  .bar-inner{max-width:var(--maxw);margin:0 auto;padding:12px var(--pad);display:flex;align-items:center;gap:20px;}
  .wordmark{font-weight:600;font-size:15px;letter-spacing:0.09em;text-transform:uppercase;display:flex;align-items:center;gap:10px;white-space:nowrap;}
  .wordmark .logo-mark{width:26px;height:26px;border-radius:50%;display:block;}
  .wordmark .br{color:var(--blue);font-weight:700;letter-spacing:0;margin:0 -0.18em;}
  .bar nav{margin-left:auto;display:flex;align-items:center;gap:6px;}
  .bar nav a{font-size:13px;color:var(--muted);padding:6px 12px;border-radius:7px;transition:color .15s,background .15s;}
  .bar nav a:hover{color:var(--text);background:var(--surface-2);} .bar nav a.active{color:var(--text);}
  .nav-icon{display:inline-flex;align-items:center;padding:6px 9px;}
  .nav-icon:hover{color:#5865F2;background:var(--surface-2);}
  .bar .store-btn{font-family:var(--mono);font-size:12px;letter-spacing:0.03em;color:var(--text);border:1px solid var(--border);
    padding:7px 13px;border-radius:8px;margin-left:6px;transition:border-color .15s,color .15s;}
  .bar .store-btn:hover{border-color:var(--blue);color:var(--blue);}
  @media (max-width:760px){.bar nav a:not(.store-btn):not(.nav-icon){display:none;}}
  /* buttons */
  .btn{display:inline-flex;align-items:center;gap:9px;font-size:14px;font-weight:500;padding:11px 18px;border-radius:9px;
    border:1px solid transparent;cursor:pointer;transition:all .15s;font-family:inherit;}
  .btn .arw{transition:transform .18s;} .btn:hover .arw{transform:translateX(3px);}
  .btn-primary{background:var(--ac);color:#06121f;font-weight:600;} .btn-primary:hover{background:var(--ac-hi);}
  .btn-ghost{border-color:var(--border);color:var(--text);} .btn-ghost:hover{border-color:var(--muted);background:var(--surface);}
  button.btn-ghost{background:transparent;font-family:inherit;cursor:pointer;}
  .btn-discord{background:#5865F2;color:#fff;font-weight:600;} .btn-discord:hover{background:#6b76f0;}
  .btn.disabled{opacity:.55;pointer-events:none;}
  [hidden]{display:none!important;}
  /* a product's own hue: body.hue-<id>, from common.HUES (appended below); the site chrome stays blue */
  .sale-banner{display:inline-flex;flex-wrap:wrap;align-items:baseline;gap:8px 12px;margin:22px 0 0;padding:12px 16px;
    border-radius:11px;border:1px solid color-mix(in srgb,var(--green) 40%,var(--border));background:rgba(98,210,122,0.08);}
  .sale-banner .s-hi{font-weight:640;color:var(--green);font-size:1.02rem;}
  .sale-banner .s-sub{font-family:var(--mono);font-size:12px;color:var(--muted);letter-spacing:0.02em;}
  .sale-banner code, .p-band code{font-family:var(--mono);color:var(--text);background:var(--bg);border:1px solid var(--border);border-radius:5px;padding:1px 6px;}
  .srow s, .p-band s{color:var(--dim);}
  section{padding-block:clamp(52px,8vw,96px);}
  /* product hero */
  .p-hero{border-bottom:1px solid var(--hairline);position:relative;overflow:hidden;}
  .p-hero::after{content:"";position:absolute;inset:0;pointer-events:none;
    background:radial-gradient(90% 60% at 20% 0%,rgba(var(--ac-rgb),0.10),transparent 55%);}
  .p-hero-inner{position:relative;z-index:2;max-width:var(--maxw);margin:0 auto;padding:clamp(40px,6vw,64px) var(--pad) clamp(36px,5vw,56px);}
  .crumb{font-family:var(--mono);font-size:12px;color:var(--dim);display:inline-flex;gap:7px;align-items:center;letter-spacing:0.03em;}
  .crumb:hover{color:var(--ac);}
  .p-id{display:flex;align-items:center;gap:18px;margin-top:22px;}
  .p-id img{width:72px;height:72px;border-radius:16px;box-shadow:0 6px 18px rgba(0,0,0,0.45);flex-shrink:0;}
  .p-id h1{margin:0;font-size:clamp(2rem,4.6vw,3rem);letter-spacing:-0.02em;font-weight:650;}
  .p-id .abbr{color:var(--dim);font-weight:500;font-size:0.5em;margin-left:8px;letter-spacing:0.04em;}
  .p-badges{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap;}
  .tag{font-family:var(--mono);font-size:10.5px;letter-spacing:0.08em;text-transform:uppercase;padding:3px 9px;border-radius:999px;
    border:1px solid color-mix(in srgb,var(--ac) 32%,var(--border));color:var(--ac);background:rgba(var(--ac-rgb),0.08);}
  .tag.free{border-color:color-mix(in srgb,var(--green) 38%,var(--border));color:var(--green);background:rgba(98,210,122,0.08);}
  .soon{font-family:var(--mono);font-size:11px;letter-spacing:0.06em;text-transform:uppercase;color:var(--amber);
    border:1px solid color-mix(in srgb,var(--amber) 38%,var(--border));background:rgba(232,158,60,0.09);border-radius:999px;padding:4px 10px;}
  .p-tagline{margin:24px 0 0;max-width:56ch;font-size:clamp(1.15rem,2vw,1.4rem);line-height:1.4;color:var(--text);}
  .p-cta-row{margin-top:30px;display:flex;flex-wrap:wrap;gap:12px;align-items:center;}
  .p-price{margin:20px 0 0;max-width:60ch;font-size:1rem;line-height:1.5;color:var(--muted);}
  .p-price + .p-cta-row{margin-top:20px;}
  .p-cta-touch{display:none;}
  @media (hover:none) and (pointer:coarse){ .p-cta-desk{display:none;} .p-cta-touch{display:flex;} }
  /* phones: the hero starts nearer the header, so the price and the first button sit
     in an in-app browser's first screen (MARKETING MANAGER, 26 Dec 2026) */
  @media (max-width:640px){ .p-hero{padding-top:0;} .p-hero-inner{padding-top:24px;} }
  /* video */
  .video-wrap{max-width:var(--maxw);margin:0 auto;padding-inline:var(--pad);}
  .video-line{margin:16px auto 0;text-align:center;color:var(--muted);font-size:15px;max-width:60ch;}
  .video-frame{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;border:1px solid var(--border);
    background:linear-gradient(180deg,#10151b,#0b0e12);}
  .video-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
  .video-facade{position:absolute;inset:0;display:grid;place-items:center;cursor:pointer;}
  .video-facade img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
  .video-facade .play{position:relative;z-index:2;width:76px;height:76px;border-radius:50%;display:grid;place-items:center;
    background:rgba(11,14,18,0.7);border:1px solid rgba(255,255,255,0.25);backdrop-filter:blur(4px);}
  .video-facade .play svg{width:30px;height:30px;fill:#fff;margin-left:4px;}
  .video-soon{position:absolute;inset:0;display:flex;flex-direction:column;gap:14px;align-items:center;justify-content:center;color:var(--dim);}
  .video-soon .ring{width:64px;height:64px;border-radius:50%;border:1px solid var(--border);display:grid;place-items:center;color:var(--muted);}
  .video-soon .ring svg{width:26px;height:26px;fill:currentColor;margin-left:3px;}
  .video-soon .lbl{font-family:var(--mono);font-size:12px;letter-spacing:0.08em;text-transform:uppercase;}
  /* store gallery (the LS product images, shown at a proper size in a scroller) */
  .p-gallery .wrap{display:flex;justify-content:center;}
  .g-wrap{width:100%;max-width:760px;}
  .g-wrap.g-tall{max-width:560px;}   /* 4:5 cards: as tall as a 16:9 slide is wide */
  /* isolation + translateZ: iOS Safari can leave part of an image unpainted inside a
     rounded overflow:hidden box around a scroller; its own layer avoids that. */
  .gallery{position:relative;width:100%;border-radius:16px;overflow:hidden;isolation:isolate;transform:translateZ(0);
    border:1px solid var(--border);box-shadow:0 18px 48px rgba(0,0,0,0.5);}
  .g-track{display:flex;overflow-x:auto;overflow-y:hidden;scroll-snap-type:x mandatory;
    scrollbar-width:none;}
  .g-track::-webkit-scrollbar{display:none;}
  .g-slide{flex:0 0 100%;scroll-snap-align:start;margin:0;}
  .g-slide img,.g-slide video{display:block;width:100%;height:auto;background:#0b0e12;}
  .g-nav{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:40px;height:40px;
    border-radius:50%;display:grid;place-items:center;cursor:pointer;color:var(--text);
    background:rgba(11,14,18,0.66);border:1px solid rgba(255,255,255,0.22);backdrop-filter:blur(6px);
    -webkit-backdrop-filter:blur(6px);transition:background .15s,opacity .15s;}
  .g-nav:hover{background:rgba(11,14,18,0.85);} .g-nav svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;}
  .g-nav:disabled{opacity:0;pointer-events:none;} .g-prev{left:12px;} .g-next{right:12px;}
  .g-dots{display:flex;gap:8px;justify-content:center;margin-top:16px;}
  .g-dot{width:8px;height:8px;padding:0;border-radius:50%;cursor:pointer;border:0;background:var(--border);transition:background .15s,transform .15s;}
  .g-dot[aria-current="true"]{background:var(--ac);transform:scale(1.25);}
  @media (hover:none){.g-nav{display:none;}}
  /* overview */
  .p-grid{display:grid;grid-template-columns:1.1fr 0.9fr;gap:clamp(28px,5vw,60px);align-items:start;}
  @media (max-width:820px){.p-grid{grid-template-columns:1fr;gap:28px;}}
  .p-lead{font-size:1.14rem;line-height:1.55;color:var(--text);margin:0 0 22px;}
  .p-body p{color:var(--muted);margin:0 0 16px;max-width:60ch;}
  .p-sec-k{margin-bottom:16px;}
  .feature-list{list-style:none;padding:0;margin:0;display:flex;flex-direction:column;gap:14px;}
  .feature-list li{display:flex;gap:12px;align-items:flex-start;color:var(--text);font-size:0.98rem;}
  .feature-list .ck{color:var(--green);flex-shrink:0;margin-top:2px;}
  .feature-list .ck svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:2.4;}
  .side{background:var(--surface);border:1px solid var(--border);border-radius:14px;padding:22px;font-family:var(--mono);font-size:13px;}
  .side .h{color:var(--dim);font-size:11px;letter-spacing:0.1em;text-transform:uppercase;padding-bottom:12px;margin-bottom:12px;border-bottom:1px solid var(--hairline);}
  .srow{display:flex;justify-content:space-between;gap:14px;padding:6px 0;}
  .srow .k{color:var(--dim);} .srow .v{color:var(--text);text-align:right;} .srow .v.g{color:var(--green);}
  .srow .v a{color:var(--ac);} .srow .v a:hover{text-decoration:underline;}
  .chips{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px;}
  .chips .spec{font-family:var(--mono);font-size:11px;color:var(--dim);border:1px solid var(--hairline);border-radius:6px;padding:3px 8px;background:var(--bg);}
  /* long-form (optional per product: common.PRODUCTS[slug]["longform"]) */
  .lf{border-top:1px solid var(--hairline);}
  .lf .wrap{max-width:820px;}
  .lf-block{margin-bottom:clamp(40px,6vw,64px);} .lf-block:last-child{margin-bottom:0;}
  .lf p{color:var(--muted);margin:0 0 16px;max-width:68ch;} .lf p:last-child{margin-bottom:0;}
  .lf h3{font-size:1.05rem;font-weight:620;letter-spacing:-0.01em;margin:26px 0 8px;color:var(--text);}
  .lf .lf-item:first-of-type h3{margin-top:0;}
  .lf em{color:var(--text);font-style:italic;}
  .lf-steps{counter-reset:step;list-style:none;padding:0;margin:0 0 16px;}
  .lf-steps li{counter-increment:step;position:relative;padding-left:44px;margin-bottom:18px;}
  .lf-steps li::before{content:counter(step);position:absolute;left:0;top:0;width:28px;height:28px;border-radius:50%;
    display:grid;place-items:center;font-family:var(--mono);font-size:13px;color:var(--ac);
    border:1px solid color-mix(in srgb,var(--ac) 40%,var(--border));background:rgba(var(--ac-rgb),0.08);}
  .lf-steps li h3{margin-top:2px;}
  .lf code{font-family:var(--mono);font-size:0.9em;color:var(--text);background:var(--surface);border:1px solid var(--border);border-radius:5px;padding:1px 6px;}
  #install{scroll-margin-top:80px;} .lf a{color:var(--ac);} .lf a:hover{text-decoration:underline;}
  /* what's new */
  .wn{border-top:1px solid var(--hairline);}
  .wn .wrap{max-width:820px;}
  .wn-h{font-size:1.3rem;font-weight:640;letter-spacing:-0.01em;margin:0 0 16px;}
  .wn-date{color:var(--dim);font-weight:500;font-size:0.8em;}
  .wn-list{margin:0;padding-left:20px;color:var(--muted);}
  .wn-list li{margin:0 0 10px;max-width:68ch;}
  .wn-more summary{cursor:pointer;color:var(--ac);font-family:var(--mono);font-size:13px;margin:6px 0 14px;}
  /* cta band */
  .p-band{border-top:1px solid var(--hairline);text-align:center;}
  .p-band h2{font-size:clamp(1.6rem,3.4vw,2.3rem);letter-spacing:-0.02em;font-weight:640;margin:14px 0 0;text-wrap:balance;}
  .p-band p{color:var(--muted);margin:14px auto 0;max-width:46ch;}
  .p-band .p-cta-row{justify-content:center;}
  .p-band .lb-price{font-size:1.08rem;color:var(--text);max-width:52ch;}
  .p-band .lb-price b,.p-band .lb-bundle b{font-weight:640;}
  .p-band p.lb-foot{font-size:13.5px;color:var(--dim);max-width:60ch;margin-top:22px;}
  .p-band p.lb-bundle{max-width:60ch;margin:36px auto 0;padding-top:20px;border-top:1px solid var(--hairline);font-size:14.5px;}
  .p-band .lb-bundle a{color:var(--ac);white-space:nowrap;} .p-band .lb-bundle a:hover{text-decoration:underline;}
  .p-band p.p-tax{font-size:13px;color:var(--dim);margin-top:18px;max-width:64ch;}
  .p-band .p-offline{max-width:62ch;margin:44px auto 0;padding-top:20px;border-top:1px solid var(--hairline);font-size:13.5px;scroll-margin-top:80px;}
  .p-offline .k{display:block;margin-bottom:8px;font-family:var(--mono);font-size:11px;letter-spacing:0.1em;text-transform:uppercase;color:var(--dim);}
  .p-offline a{color:var(--ac);font-family:var(--mono);font-size:0.95em;white-space:nowrap;} .p-offline a:hover{text-decoration:underline;}
  /* footer */
  footer.site{border-top:1px solid var(--hairline);padding:34px var(--pad);}
  .foot-inner{max-width:var(--maxw);margin:0 auto;display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:13px;color:var(--dim);}
  .foot-inner .fl{display:flex;gap:20px;flex-wrap:wrap;} .foot-inner a:hover{color:var(--text);}
  .foot-inner .fl .di:hover{color:#5865F2;}
  .foot-mono{font-family:var(--mono);font-size:12px;}
  .foot-legal{max-width:78ch;margin:20px auto 0;padding-top:18px;border-top:1px solid var(--hairline);font-size:11.5px;line-height:1.5;color:var(--dim);}
  @media (prefers-reduced-motion:reduce){*{animation:none!important;scroll-behavior:auto!important;}}
"""

# One rule per app hue: the accent, its rgb for tints, and a lighter hover.
def _rgb(h): return ",".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))
CSS += "".join(f"  body.hue-{k}{{--ac:{v};--ac-rgb:{_rgb(v)};--ac-hi:color-mix(in srgb,{v} 78%,#fff);}}\n"
               for k, v in C.HUES.items())


def nav(active="software"):
    def cls(k): return ' class="active"' if k == active else ""
    return f"""<header class="bar">
  <div class="bar-inner">
    <a href="/" class="wordmark"><img class="logo-mark" src="/assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</a>
    <nav>
      <a href="/#software"{cls('software')}>Software</a>
      <a href="/about.html"{cls('about')}>About</a>
      <a href="/#book">Book</a>
      <a href="/#contact">Contact</a>
      <a href="{C.DISCORD_URL}" class="nav-icon" aria-label="Join the Discord" target="_blank" rel="noopener">{C.DISCORD_SVG}</a>
      <a href="/pricing/" class="store-btn">Store</a>
    </nav>
  </div>
</header>"""

FOOTER = f"""<footer class="site">
  <div class="foot-inner">
    <div class="wordmark"><img class="logo-mark" src="/assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</div>
    <div class="fl"><a href="/#software">Software</a><a href="/about.html">About</a><a href="/#book">Book</a><a href="/#contact">Contact</a><a class="di" href="{C.DISCORD_URL}" target="_blank" rel="noopener">Discord</a><a href="/pricing/">Pricing</a>{C.tips_foot_link()}<a href="/find-my-key/">Find my key</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/refunds/">Refunds</a></div>
    <div class="foot-mono">&copy; 2026 Dylan Mitrovich</div>
  </div>
</footer>"""

CK = '<span class="ck"><svg viewBox="0 0 24 24" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></span>'
PLAY = '<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>'

# Store-image gallery: a scroll-snap strip driven by prev/next buttons and dots.
# No dependencies; works as a plain horizontal scroller (swipe / trackpad) even
# with JS off — the script adds the buttons, the dot state, the animated cards
# and the auto-advance:
# - Advances every 5 s while at least half the gallery is on screen, wrapping
#   from the last card to the first. An animated card plays from the start and
#   the gallery moves on when it ends (after 5 s at least — short clips repeat).
# - Holds while the mouse or keyboard focus is on it; stops for good the
#   moment someone uses it (arrow, dot, sideways swipe or scroll, a key). A
#   vertical page scroll that starts on it doesn't count (phones).
# - With "reduce motion" set, nothing moves by itself: no auto-advance, and the
#   animated cards get play controls instead of autoplaying.
GALLERY_JS = """
(function(){
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches,DWELL=5000;
document.querySelectorAll('[data-gallery]').forEach(function(g){
  var track=g.querySelector('.g-track'),slides=[].slice.call(track.children),n=slides.length,
      dots=g.querySelectorAll('.g-dot'),prev=g.querySelector('.g-prev'),next=g.querySelector('.g-next'),
      cur=0,auto=!reduce,inView=!('IntersectionObserver' in window),held=false,timer=null,plays=0,t;
  function vid(i){return slides[i].querySelector('video');}
  function at(){return Math.round(track.scrollLeft/track.clientWidth);}
  function show(i){track.scrollTo({left:i*track.clientWidth,behavior:reduce?'auto':'smooth'});}
  function running(){return auto&&inView&&!held&&!document.hidden;}
  function advance(){if(running())show((cur+1)%n);}
  function schedule(){clearTimeout(timer);if(running()&&!vid(cur))timer=setTimeout(advance,DWELL);}
  function play(v){v.muted=true;var p=v.play();if(p&&p.catch)p.catch(function(){clearTimeout(timer);timer=setTimeout(advance,DWELL);});}
  function activate(){slides.forEach(function(s,j){var v=vid(j);if(!v)return;
    if(j===cur&&inView&&!reduce){v.currentTime=0;plays=0;play(v);}else v.pause();});
    var nv=vid((cur+1)%n);if(nv)nv.preload='auto';}
  function stop(){auto=false;clearTimeout(timer);}
  slides.forEach(function(s,j){var v=vid(j);if(!v)return;
    if(reduce){v.controls=true;v.preload='metadata';}
    v.addEventListener('ended',function(){plays++;
      if(running()&&plays*v.duration*1000>=DWELL)advance();else if(!reduce){v.currentTime=0;play(v);}});});
  prev.addEventListener('click',function(){stop();show(Math.max(0,at()-1));});
  next.addEventListener('click',function(){stop();show(Math.min(n-1,at()+1));});
  dots.forEach(function(d,i){d.addEventListener('click',function(){stop();show(i);});});
  var tx=0,ty=0;
  track.addEventListener('touchstart',function(e){tx=e.touches[0].clientX;ty=e.touches[0].clientY;},{passive:true});
  track.addEventListener('touchmove',function(e){var dx=Math.abs(e.touches[0].clientX-tx),dy=Math.abs(e.touches[0].clientY-ty);
    if(dx>10&&dx>dy)stop();},{passive:true});
  track.addEventListener('pointerdown',function(e){if(e.pointerType==='mouse')stop();});
  track.addEventListener('keydown',stop);
  track.addEventListener('wheel',function(e){if(Math.abs(e.deltaX)>Math.abs(e.deltaY))stop();},{passive:true});
  g.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){held=true;schedule();}});
  g.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'){held=false;schedule();}});
  g.addEventListener('focusin',function(){held=true;schedule();});
  g.addEventListener('focusout',function(){held=false;schedule();});
  document.addEventListener('visibilitychange',schedule);
  if(!inView)new IntersectionObserver(function(es){inView=es[0].isIntersecting;activate();schedule();},{threshold:0.5}).observe(g);
  track.addEventListener('scroll',function(){clearTimeout(t);t=setTimeout(function(){
    var c=at();dots.forEach(function(d,i){d.setAttribute('aria-current',i===c?'true':'false');});
    prev.disabled=c<=0;next.disabled=c>=n-1;
    if(c!==cur){cur=c;activate();}schedule();},60);},{passive:true});
  prev.disabled=true;activate();schedule();
});
})();
"""


def video_block(p):
    if p.get("video") is False:        # e.g. the Companion module page: no intro video planned yet
        return ""
    if p["youtube"]:
        # Direct (lazy) embed: the viewer's single click lands on YouTube's own
        # play button and starts with sound every time — no autoplay-policy
        # second click. Privacy via youtube-nocookie.
        inner = (f'<iframe class="video-embed" src="https://www.youtube-nocookie.com/embed/{p["youtube"]}?rel=0" '
                 f'title="{p["name"]} intro video" loading="lazy" '
                 f'allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; web-share" '
                 f'allowfullscreen></iframe>')
    else:
        inner = (f'<div class="video-soon"><span class="ring">{PLAY}</span>'
                 f'<span class="lbl">Intro video coming soon</span></div>')
    line = f'<p class="video-line">{p["video_line"]}</p>' if p.get("video_line") and p["youtube"] else ""
    return f'<section><div class="video-wrap"><div class="video-frame">{inner}</div>{line}</div></section>'


# The tips cards (common.TIPS): shared by the product pages' Tips row and /tips/
# (build_tips.py). A card is a button over the tip's own cover; pressing it swaps
# in the youtube-nocookie player in place, at 9:16, so nothing loads from YouTube
# until then (the privacy page covers youtube-nocookie).
TIPS_CSS = """
  .tips-row{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(200px,40vw),1fr));gap:22px 16px;}
  .tip{margin:0;display:flex;flex-direction:column;gap:10px;}
  .tip-frame{position:relative;aspect-ratio:9/16;border-radius:16px;overflow:hidden;border:1px solid var(--border);
    background:#000;}
  .tip-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
  .tip-play{all:unset;position:absolute;inset:0;cursor:pointer;display:block;}
  .tip-play img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;}
  .tip-play .play{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:60px;height:60px;
    border-radius:50%;display:grid;place-items:center;background:rgba(0,0,0,0.55);border:1px solid rgba(255,255,255,0.35);
    transition:transform .15s ease,background .15s ease;}
  .tip-play .play svg{width:24px;height:24px;fill:#fff;margin-left:3px;}
  .tip-play:hover .play,.tip-play:focus-visible .play{transform:translate(-50%,-50%) scale(1.08);background:var(--ac);}
  .tip-play:focus-visible{outline:2px solid var(--ac);outline-offset:-2px;border-radius:16px;}
  .tip-len{position:absolute;right:10px;bottom:10px;font-family:var(--mono);font-size:12px;color:#fff;
    background:rgba(0,0,0,0.6);padding:3px 7px;border-radius:6px;}
  .tip figcaption{display:flex;flex-direction:column;gap:4px;}
  .tip-t{font-weight:600;color:var(--text);line-height:1.3;}
  .tip-t .n{color:var(--ac);}
  .tip-l{font-size:0.9rem;color:var(--muted);line-height:1.45;}
  .tips-all{display:inline-block;margin-top:20px;color:var(--blue);} .tips-all:hover{text-decoration:underline;}
"""

TIPS_JS = r"""
(function(){
  document.querySelectorAll('.tip-play[data-yt]').forEach(function(b){
    b.addEventListener('click',function(){
      var f=document.createElement('iframe');
      f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(b.dataset.yt)+'?autoplay=1&playsinline=1&rel=0';
      f.title=b.dataset.title||'Tip video';
      f.allow='accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';
      f.allowFullscreen=true;
      b.replaceWith(f);
    });
  });
})();
"""


def tip_card(t):
    app = C.PRODUCTS[t["app"]]["name"]
    title = htmlmod.escape(f'{app} tip {t["n"]}: {htmlmod.unescape(t["title"])}', quote=True)
    return (f'<figure class="tip"><div class="tip-frame">'
            f'<button type="button" class="tip-play" data-yt="{htmlmod.escape(t["youtube"], quote=True)}" '
            f'data-title="{title}" aria-label="Play {title} ({t["length"]})">'
            f'<img src="/assets/{t["cover"]}" alt="" loading="lazy" width="360" height="640" />'
            f'<span class="play">{PLAY}</span><span class="tip-len">{t["length"]}</span></button></div>'
            f'<figcaption><span class="tip-t"><span class="n">Tip {t["n"]} &middot;</span> {t["title"]}</span>'
            f'<span class="tip-l">{t["line"]}</span></figcaption></figure>')


def tip_cards(tips):
    return '<div class="tips-row">' + "".join(tip_card(t) for t in tips) + "</div>"


def tips_block(slug):
    """The product page's Tips row: that app's tips, and a link to its section of /tips/."""
    tips = C.tips_for(slug)
    if not tips:
        return ""
    return (f'<section class="p-tips"><div class="wrap">'
            f'<div class="kicker p-sec-k"><span class="tick">//</span>&nbsp; Tips</div>'
            f'{tip_cards(tips)}<a class="tips-all" href="/tips/#{C.page_slug(slug)}">All tips &rarr;</a>'
            f'</div></section>\n\n')


CHEV_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>'
CHEV_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>'


def gallery_block(slug, p):
    """A scrolling window of the product's store images (the same 1600x1200
    slides that are tiny on the Lemon Squeezy listing). Set `gallery=True` in
    common.PRODUCTS and drop the images into /assets/cards/<slug>/ — every image
    there is shown, in filename order; an MP4 with the same name as a PNG plays
    in its place, the PNG as its poster. Skipped for products without a gallery.
    The marketing repo's store-assets/publish_site_cards.py fills the folders."""
    if not p.get("gallery"):
        return ""
    folder = C.ROOT / "assets" / "cards" / slug
    imgs = sorted(q.name for q in folder.glob("*.png")) if folder.is_dir() else []
    if not imgs:
        return ""
    slides, dots, tall = [], [], True
    for i, name in enumerate(imgs):
        head = (folder / name).read_bytes()[16:24]                 # PNG IHDR: width, height
        w, h = int.from_bytes(head[:4], "big"), int.from_bytes(head[4:], "big")
        tall = tall and h > w
        src, label = f"/assets/cards/{slug}/{name}", f'{p["name"]} — image {i + 1} of {len(imgs)}'
        if (folder / name).with_suffix(".mp4").exists():      # an animated card: the PNG is its poster
            media = (f'<video src="{src[:-4]}.mp4" poster="{src}" muted playsinline preload="none" '
                     f'width="{w}" height="{h}" aria-label="{label}"></video>')
        else:
            media = (f'<img src="{src}" alt="{label}" width="{w}" height="{h}"'
                     + (' loading="eager" fetchpriority="high">' if i == 0 else ' loading="lazy" decoding="async">'))
        slides.append(f'<figure class="g-slide">{media}</figure>')
        dots.append(f'<button class="g-dot" type="button" aria-label="Go to image {i + 1}"'
                    f'{" aria-current=\"true\"" if i == 0 else ""}></button>')
    if len(imgs) == 1:                    # a single image needs no controls
        return (f'<section class="p-gallery"><div class="wrap"><div class="g-wrap{" g-tall" if tall else ""}"><div class="gallery">'
                f'<div class="g-track">{"".join(slides)}</div></div></div></div></section>')
    return (f'<section class="p-gallery" aria-label="{p["name"]} gallery"><div class="wrap">'
            f'<div class="g-wrap{" g-tall" if tall else ""}" data-gallery>'
            f'<div class="gallery">'
            f'<div class="g-track" tabindex="0">{"".join(slides)}</div>'
            f'<button class="g-nav g-prev" type="button" aria-label="Previous image">{CHEV_L}</button>'
            f'<button class="g-nav g-next" type="button" aria-label="Next image">{CHEV_R}</button>'
            f'</div><div class="g-dots">{"".join(dots)}</div></div></div></section>')


def module_ctas(p, discord_label="Get help"):
    """A free module installed from inside a host app (Companion): the primary
    button jumps to the install steps on this page, the second fetches the host."""
    return (f'<a href="#install" class="btn btn-primary">How to install <span class="arw">&darr;</span></a>'
            f'<a href="{p["host_url"]}" target="_blank" rel="noopener" class="btn btn-ghost">{p["host_label"]} &#8599;</a>'
            f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} {discord_label}</a>')


def sale_attrs(sale):
    """The dates SALE_GUARD_JS reads, on every element of a sale."""
    a = f'data-sale-until="{sale["until"]}"'
    return a + (f' data-sale-from="{sale["from"]}"' if sale.get("from") else "")


def sale_label(sale):
    return sale.get("label", "Intro sale")


def btn_price(p):
    """A Buy button's price: the sale price during a sale, the regular one otherwise."""
    sale = p.get("sale")
    if not sale:
        return p["price"]
    return (f'<span class="sale-reg">{p["price"]}</span>'
            f'<span class="sale-only" {sale_attrs(sale)} hidden>{sale["now"]}</span>')


def sale_code_attr(p):
    """Marks a Buy link so SALE_GUARD_JS adds the code to it during the sale."""
    sale = p.get("sale")
    return f' data-sale-code="{sale["code"]}"' if sale and sale.get("code") else ""


def coming(p, cap=False):
    """The status line: 'coming soon', or 'coming in December' for a product that sets `when`."""
    return ("Coming " if cap else "coming ") + p.get("when", "soon")


def signup_kind(slug, p):
    """Which sign-up a page's primary button opens when the form is on
    (C.LIST_ENDPOINT set): 'free', 'trial' or 'notify'. None = today's links."""
    if not C.LIST_ENDPOINT or slug not in C.LIST_PRODUCTS:
        return None
    kind = ("free" if p["status"] == "free" else
            "trial" if p["status"] == "buy" and (p.get("trial") or p.get("launch")) else
            "notify" if p["status"] == "coming" else None)
    if kind in ("free", "trial") and slug not in C.DOWNLOADS:
        return None   # no hosted files yet: its old link stays
    return kind if kind in C.LIST_KINDS else None


def dl_href(slug, p):
    """Where a free or free-trial Download button goes without the form: the
    app's own download page once its files are hosted (C.DOWNLOADS), else the
    Lemon Squeezy checkout as before."""
    return C.download_page(slug) or p.get("trial_store") or p["store"]


def tgt(href):
    """New tab for the store, same tab for our own pages."""
    return ' target="_blank" rel="noopener"' if href.startswith("http") else ""


SIGNUP_BTN = {"free": "Download &mdash; Free", "trial": "Download the free trial", "notify": "Get notified &mdash; free"}


def launch_check(slug, p):
    """A launch app (Console Control, Console Recorder) needs its checkout links and
    hosted files before its page can build: no guessed links, no dead Download."""
    for _, key, _price in p["launch"]["buy"]:
        if not C.CHECKOUT.get(key):
            raise SystemExit(f"build_products: {slug} buys through CHECKOUT[{key!r}], which isn't set")
    if slug not in C.DOWNLOADS:
        raise SystemExit(f"build_products: {slug} is out but has no DOWNLOADS entry (its 1.0 files)")


def launch_download(slug, p, cls="btn-ghost"):
    """Download: the sign-up dialog with the form on (an email first, as for every
    free download), else the app's download page."""
    if signup_kind(slug, p):
        return f'<button type="button" class="btn {cls}" data-signup>Download</button>'
    href = C.download_page(slug)
    return f'<a href="{href}" class="btn {cls}">Download</a>'


def launch_ctas(slug, p, discord_label):
    L = p["launch"]
    arw = ' <span class="arw">&rarr;</span>'
    out = "".join(f'<a href="{C.CHECKOUT[key]}"{tgt(C.CHECKOUT[key])} class="btn {"btn-primary" if i == 0 else "btn-ghost"}">{label}'
                  f'{arw if i == 0 else ""}</a>'
                  for i, (label, key, _price) in enumerate(L["buy"]))
    out += launch_download(slug, p)
    return out + f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} {discord_label}</a>'


def launch_hero(slug, p):
    """The top of a launch app's page (the copy bank's "The top of each product page",
    MARKETING MANAGER, 26 Dec 2026): the price line above the buttons, at every size.
    Computers keep today's row. Phones and tablets (a coarse pointer, no hover) get
    "Email me the Mac download" first, opening the same sign-up form, then Buy with
    its price; no Get help there, since the Discord is in the header and by the buy box."""
    L = p["launch"]
    # "Manual (PDF)" after the buttons, as the utilities have it: the Reference Manual
    # (MARKETING MANAGER, 28 Dec 2026). The Guides row in At a glance has both guides.
    manual = (f'<a class="btn btn-ghost" href="/guides/{C.page_slug(slug)}-reference-manual.pdf" '
              f'target="_blank" rel="noopener">Manual (PDF) &#8599;</a>')
    desk = f'<div class="p-cta-row p-cta-desk">{launch_ctas(slug, p, "Get help")}{manual}</div>'
    if not signup_kind(slug, p):
        return f'<p class="p-price">{L["hero"]}</p>\n    ' + desk.replace(" p-cta-desk", "")
    touch = ('<button type="button" class="btn btn-primary" data-signup>Email me the Mac download '
             '<span class="arw">&rarr;</span></button>')
    touch += "".join(f'<a href="{C.CHECKOUT[key]}"{tgt(C.CHECKOUT[key])} class="btn btn-ghost">{label} &mdash; {price}</a>'
                     for label, key, price in L["buy"])
    touch += manual
    return (f'<p class="p-price">{L["hero"]}</p>\n    {desk}\n'
            f'    <div class="p-cta-row p-cta-touch">{touch}</div>')


def launch_band(slug, p):
    """The buy box (the copy bank's launch section, word for word)."""
    L = p["launch"]
    lines = "".join(f"<p>{x}</p>" for x in L["lines"])
    also = f'<p class="lb-price">{L["also"]}</p>' if L.get("also") else ""
    b = C.LAUNCH_BUNDLE
    bundle = (f'<p class="lb-bundle">{b["line"]} <a href="{C.CHECKOUT[b["key"]]}"{tgt(C.CHECKOUT[b["key"]])}>Get the bundle &rarr;</a></p>')
    return (f'<section class="p-band" id="buy"><div class="wrap"><div class="kicker" style="display:inline-block;">'
            f'<span class="tick">//</span>&nbsp; {p["name"]}</div><h2>Get {p["name"]}.</h2>'
            f'<p class="lb-price">{L["price"]}</p>{also}{lines}'
            f'<div class="p-cta-row">{launch_ctas(slug, p, "Get help")}</div>{tax_note(p)}'
            f'<p class="lb-foot">{L["foot"]}</p>{bundle}</div></section>')


def signup_ctas(slug, p, discord_label):
    """The CTA row with the form on: the primary button opens the sign-up
    dialog (signup_dialog); Buy and Discord stay links."""
    kind = signup_kind(slug, p)
    out = (f'<button type="button" class="btn btn-primary" data-signup>{SIGNUP_BTN[kind]} '
           f'<span class="arw">&rarr;</span></button>')
    if kind == "trial":
        price = f' &mdash; {btn_price(p)}' if p.get("price") else ""
        out += f'<a href="{p["store"]}"{sale_code_attr(p)} target="_blank" rel="noopener" class="btn btn-ghost">Buy a licence{price}</a>'
    return out + f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} {discord_label}</a>'


def console_select():
    """The optional console question (C.LIST_CONSOLES); empty first option, unselected."""
    if not C.LIST_CONSOLES:
        return ""
    opts = "".join(f'<option value="{v}">{lbl}</option>' for v, lbl in C.LIST_CONSOLES)
    return ('<label class="su-lbl" for="su-console">Your console (optional)</label>'
            '<select id="su-console" name="console" class="su-console">'
            f'<option value="" selected>Your console (optional)</option>{opts}</select>')


def signup_dialog(slug, p, kind=None, dl=None):
    """The one sign-up dialog a page's [data-signup] buttons open. Its consent
    text ([data-consent], verbatim) is what /subscribe records as consent.
    The beta pages pass kind="beta" and the beta's files (C.BETAS)."""
    kind = kind or signup_kind(slug, p)
    if not kind:
        return ""
    n = p["name"]
    box = C.LIST_NEWS_BOX and kind != "notify"
    if kind == "notify":
        h, lede, go = (f"Get notified about {n}",
                       f"It&rsquo;s {coming(p)}. Leave your email and I&rsquo;ll tell you the day it launches.",
                       "Notify me")
        consent = "I&rsquo;ll email you launch news. Unsubscribe any time."
        done = (f"You&rsquo;re on the list. A confirmation is on its way to <b></b>.")
    else:
        what = {"free": "the download", "trial": "the free trial", "beta": "the beta"}[kind]
        h = {"free": f"Download {n}", "trial": f"Try {n} free", "beta": f"Download the {n} beta"}[kind]
        if p.get("launch") and kind == "trial":    # it isn't a timed trial: the app, with its no-key limits
            what, h = "the download", f"Download {n}"
        lede = f"Where should I send {what}?"
        go = {"free": "Send me the download", "trial": "Send me the trial", "beta": "Send me the beta"}[kind]
        if p.get("launch") and kind == "trial":
            go = "Send me the download"
        consent = ("I&rsquo;ll email you the download." if box else
                   "I&rsquo;ll email you the download, and update and launch news. Unsubscribe any time.")
        dl = dl or C.DOWNLOADS.get(slug) or {}
        links = "".join(f'<a class="btn btn-ghost" data-os="{k}" href="{dl[k]}">Download for {lbl}</a>'
                        for k, lbl in (("mac", "Mac"), ("win", "Windows")) if dl.get(k))
        # A phone or tablet, or a computer with no file for it, downloads nothing: the
        # inbox line, with where to open it (the copy bank, MARKETING MANAGER 26 Dec 2026).
        away = ("Check your inbox: the download link is on its way to <b></b>. "
                + ("Open it on the Mac or Windows PC you&rsquo;ll use it on." if dl.get("win") else
                   "Open it on your Mac." if dl.get("mac") else ""))
        done = ((f'<span class="su-here">Your download should start now. The link is in your inbox too, at <b></b>.'
                 f'<span class="su-dl">{links}</span></span><span class="su-away" hidden>{away.strip()}</span>')
                if links else "Check your inbox: the download link is on its way to <b></b>.")
    news = ('<label class="su-news"><input type="checkbox" name="news"> <span data-consent>Also send me update '
            'and launch news. Unsubscribe any time.</span></label>') if box else ""
    return (f'<dialog class="su" id="signup" aria-labelledby="su-h" data-kind="{kind}" data-product="{slug}">'
            f'<button type="button" class="su-x" aria-label="Close">&times;</button>'
            f'<h2 id="su-h">{h}</h2>'
            f'<form novalidate><p>{lede}</p>'
            f'<label class="su-lbl" for="su-email">Email</label>'
            f'<div class="su-row"><input id="su-email" type="email" name="email" required autocomplete="email" '
            f'inputmode="email" placeholder="you@example.com">'
            f'<button type="submit" class="btn btn-primary">{go}</button></div>'
            f'{console_select()}'
            f'<div class="su-hp" aria-hidden="true"><label>Leave this empty <input name="hp" tabindex="-1" autocomplete="off"></label></div>'
            f'<p class="su-consent"><span data-consent>{consent}</span> <a href="/privacy/">Privacy</a></p>'
            f'{news}'
            f'<p class="su-status" role="status" aria-live="polite"></p></form>'
            f'<div class="su-done" hidden><p>{done}</p><p class="su-small">Nothing there in a few minutes? '
            f'Check your spam folder, or email <a href="mailto:dylan@dylanmaudio.com">dylan@dylanmaudio.com</a>.</p></div>'
            f'</dialog>')


SIGNUP_CSS = """
  /* the email sign-up dialog (C.LIST_ENDPOINT) */
  dialog.su{background:var(--surface);color:var(--text);border:1px solid var(--border);border-radius:14px;
    padding:28px 26px 22px;width:min(460px,calc(100vw - 32px));box-shadow:0 24px 60px rgba(0,0,0,.5);}
  dialog.su::backdrop{background:rgba(5,7,10,.72);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px);}
  .su h2{font-size:1.3rem;line-height:1.25;font-weight:640;margin:0 28px 6px 0;letter-spacing:-0.01em;}
  .su p{color:var(--muted);margin:0 0 14px;font-size:0.95rem;}
  .su .su-lbl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);}
  .su .su-row{display:flex;flex-wrap:wrap;gap:10px;}
  .su input[type=email]{flex:1 1 200px;min-width:0;font:inherit;font-size:15px;padding:10px 13px;border-radius:9px;
    border:1px solid var(--border);background:var(--bg);color:var(--text);}
  .su input[type=email]:focus{outline:2px solid var(--ac);outline-offset:1px;}
  .su .su-row .btn{flex:0 0 auto;justify-content:center;}
  .su .su-console{display:block;width:100%;margin:10px 0 0;padding:10px 13px;border-radius:9px;font:inherit;font-size:15px;
    background:var(--bg);color:var(--text);border:1px solid var(--border);}
  .su .su-console:focus{outline:2px solid var(--ac);outline-offset:1px;}
  .su .su-hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden;}
  .su .su-news{display:flex;gap:9px;align-items:flex-start;font-size:13px;color:var(--muted);margin:14px 0 0;cursor:pointer;}
  .su .su-news input{margin-top:3px;accent-color:var(--ac);}
  .su .su-consent{font-size:12.5px;color:var(--dim);margin:14px 0 0;}
  .su a{color:var(--ac);text-decoration:underline;text-underline-offset:2px;}
  .su .su-status{font-size:13px;color:var(--amber);min-height:1.3em;margin:8px 0 0;}
  .su .su-status:empty{margin:0;min-height:0;}
  .su .su-fix{font:inherit;color:var(--ac);background:none;border:0;padding:0;cursor:pointer;
    text-decoration:underline;text-underline-offset:2px;overflow-wrap:anywhere;}
  .su .su-done b{color:var(--text);font-weight:600;overflow-wrap:anywhere;}
  .su .su-dl{display:flex;flex-wrap:wrap;gap:10px;margin-top:14px;} .su .su-dl a{text-decoration:none;}
  .su .su-small{font-size:12.5px;color:var(--dim);margin:0;}
  .su .su-x{position:absolute;top:10px;right:10px;background:none;border:0;color:var(--dim);font-size:24px;
    line-height:1;padding:4px 9px;border-radius:7px;cursor:pointer;}
  .su .su-x:hover{color:var(--text);background:var(--surface-2);}
"""

# Opens the dialog and POSTs the sign-up as JSON to /subscribe (its contract:
# any 2xx = done, 400 = malformed). No cookies, no third-party script.
SIGNUP_JS = r"""(function(){
    var d=document.getElementById('signup'); if(!d||typeof d.showModal!=='function') return;
    var f=d.querySelector('form'), st=d.querySelector('.su-status'), done=d.querySelector('.su-done');
    document.querySelectorAll('[data-signup]').forEach(function(b){
      b.addEventListener('click',function(){ d.showModal(); if(!f.hidden) f.email.focus(); });
    });
    // #signup opens it on arrival: other pages' trial links (the LTC page) come here, not to the files.
    if(location.hash==='#signup'&&document.querySelector('[data-signup]')){ d.showModal(); if(!f.hidden) f.email.focus(); }
    d.querySelector('.su-x').addEventListener('click',function(){ d.close(); });
    d.addEventListener('click',function(e){ if(e.target===d) d.close(); });
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var email=f.email.value.trim(), go=f.querySelector('[type=submit]');
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){ st.textContent='That email address doesn’t look right.'; f.email.focus(); return; }
      var consent=[].map.call(d.querySelectorAll('[data-consent]'),function(n){ return n.textContent.replace(/\s+/g,' ').trim(); }).join(' ');
      // The page's campaign tags ride on page, so a sign-up records which ad or post sent it (privacy page, "Where you came from").
      var q=new URLSearchParams(location.search),t=new URLSearchParams();
      ['utm_source','utm_medium','utm_campaign','utm_term','utm_content'].forEach(function(k){ var v=q.get(k); if(v) t.set(k,v.slice(0,100)); });
      var tags=t.toString(), page=(location.pathname+(tags?'?'+tags:'')).slice(0,200);
      var body={email:email,product:d.dataset.product,kind:d.dataset.kind,page:page,consent:consent,hp:f.hp.value};
      if(f.news) body.news=f.news.checked;
      if(f.console&&f.console.value) body.console=f.console.value;
      go.disabled=true; st.textContent='Sending…';
      fetch('__LIST_ENDPOINT__',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)})
        .then(function(r){
          if(r.ok){
            f.hidden=true; done.hidden=false;
            [].forEach.call(done.querySelectorAll('b'),function(b){ b.textContent=email; });
            // Only a computer that can run the file starts it: Windows, or a Mac that isn't an
            // iPad (whose browser calls itself a Mac, so check for touch). Anything else, a
            // phone included, gets the inbox line and no buttons.
            var ua=navigator.userAgent, os=/Windows NT/.test(ua)?'win':
                (/Macintosh/.test(ua)&&!(navigator.maxTouchPoints>1))?'mac':'';
            var a=os&&done.querySelector('[data-os='+os+']'), here=done.querySelector('.su-here'), away=done.querySelector('.su-away');
            if(a){ location.href=a.href; }
            else if(here&&away){ here.hidden=true; away.hidden=false; }
            return;
          }
          go.disabled=false;
          if(r.status===400&&/json/.test(r.headers.get('Content-Type')||'')){
            return r.json().then(function(j){
              // /subscribe's typo answer (Store 21fff60d): offer its fix; send only on the visitor's click.
              if(j&&j.error==='email-typo'&&j.suggest){
                var s=String(j.suggest), fx=document.createElement('button');
                fx.type='button'; fx.className='su-fix'; fx.textContent=s;
                fx.addEventListener('click',function(){ f.email.value=s; st.textContent=''; go.click(); });
                st.textContent='Did you mean '; st.appendChild(fx); st.appendChild(document.createTextNode('?'));
                return;
              }
              st.textContent='That email address doesn’t look right.';
            },function(){ st.textContent='That email address doesn’t look right.'; });
          }
          st.textContent=r.status===400?'That email address doesn’t look right.':'That didn’t go through. Try again in a minute, or email dylan@dylanmaudio.com.';
        })
        .catch(function(){ st.textContent='That didn’t go through. Check your connection and try again.'; go.disabled=false; });
    });
  })();"""


def signup_js(slug, p):
    return ("\n  " + SIGNUP_JS.replace("__LIST_ENDPOINT__", C.LIST_ENDPOINT)) if signup_kind(slug, p) else ""


def hero_cta(p, slug=None):
    if p.get("launch"):
        return launch_ctas(slug, p, "Get help")
    if signup_kind(slug, p):
        return signup_ctas(slug, p, "Join the Discord" if p["status"] == "coming" else "Get help")
    if p["status"] == "module":
        return module_ctas(p)
    if p["status"] == "free":
        href = dl_href(slug, p)
        return (f'<a href="{href}"{tgt(href)} class="btn btn-primary">Download &mdash; Free <span class="arw">&rarr;</span></a>'
                f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get help</a>')
    if p["status"] == "buy":
        # The store page carries the trial and the licence together; the trial
        # download is the conversion a search visitor is most likely to make.
        if p.get("trial"):
            price = f' &mdash; {btn_price(p)}' if p.get("price") else ""
            href = dl_href(slug, p)
            return (f'<a href="{href}"{tgt(href)} class="btn btn-primary">Download the free trial <span class="arw">&rarr;</span></a>'
                    f'<a href="{p["store"]}"{sale_code_attr(p)} target="_blank" rel="noopener" class="btn btn-ghost">Buy a licence{price}</a>'
                    f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get help</a>')
        return (f'<a href="{p["store"]}" target="_blank" rel="noopener" class="btn btn-primary">View in store <span class="arw">&rarr;</span></a>'
                f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get help</a>')
    # coming
    if p.get("notify"):
        return (f'<a href="{p["notify"]}" target="_blank" rel="noopener" class="btn btn-primary">Get notified &mdash; free <span class="arw">&rarr;</span></a>'
                f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Join the Discord</a>')
    return (f'<span class="btn btn-ghost disabled">{coming(p, cap=True)}</span>'
            f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get notified</a>')


def offline_note(p):
    """The .tgz for Companion's Import module package, for a show machine
    with no internet: a line under the band's buttons, which the install
    steps link to as #offline. The build fails if the file is missing, so
    the page never links to a 404."""
    rel = p.get("offline_pkg")
    if not rel:
        return ""
    path = C.ROOT / rel
    if not path.exists():
        raise SystemExit(f"build_products: {rel} is missing - run `corepack yarn package` in the "
                         "module repo at its release tag and copy the .tgz here")
    return (f'<p class="p-offline" id="offline"><span class="k">Offline install</span>'
            f'No internet on the show machine? Download <a href="/{rel}" download>{path.name}</a> '
            f'({path.stat().st_size / 1e3:.0f}&nbsp;KB) on another computer, bring it over, and choose '
            '<strong>Import module package</strong> in Companion&rsquo;s <strong>Modules</strong> tab. If '
            'Safari unpacks it into a folder, switch off <strong>Open &ldquo;safe&rdquo; files after '
            'downloading</strong> in its General settings and download it again.</p>')


def band(p, slug=None):
    if p.get("launch"):
        return launch_band(slug, p)
    kind = signup_kind(slug, p)
    if p["status"] == "module":
        h = f"{p['name']} is free."
        sub = p.get("band_sub", "Install it from inside Companion, and drop into the Discord if you hit a snag.")
        cta = module_ctas(p, "Join the Discord")
    elif p["status"] == "free":
        h, sub = f"{p['name']} is free.", "Download it, and drop into the Discord if you hit a snag or have a request."
        href = dl_href(slug, p)
        cta = (f'<a href="{href}"{tgt(href)} class="btn btn-primary">Download &mdash; Free <span class="arw">&rarr;</span></a>'
               f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Join the Discord</a>')
    elif p["status"] == "buy":
        price = p.get("price", "")
        sale = p.get("sale")
        h = f"Get {p['name']}."
        reg_sub = ("Buy a licence" + (f" &mdash; {price}" if price else "")
                   + ", or try it free first with 20-minute sessions.")
        if sale:
            sub = (f'<span class="sale-only" {sale_attrs(sale)} hidden><b>{sale_label(sale)} &mdash; {sale["now"]}</b> '
                   f'with code <code>{sale["code"]}</code> until {sale["until_label"]} '
                   f'<s>(was {sale["was"]})</s>. Or try it free first, 20-minute sessions.</span>'
                   f'<span class="sale-reg">{reg_sub}</span>')
        else:
            sub = reg_sub
        if p.get("trial_store"):
            href = dl_href(slug, p)
            cta = (f'<a href="{href}"{tgt(href)} class="btn btn-primary">Download the free trial <span class="arw">&rarr;</span></a>'
                   f'<a href="{p["store"]}"{sale_code_attr(p)} target="_blank" rel="noopener" class="btn btn-ghost">Buy a licence{(" &mdash; " + btn_price(p)) if price else ""}</a>'
                   f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get help</a>')
        else:
            cta = (f'<a href="{p["store"]}" target="_blank" rel="noopener" class="btn btn-primary">View in store <span class="arw">&rarr;</span></a>'
                   f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get help</a>')
    elif p.get("notify") or kind == "notify":
        h = f"{p['name']} is {coming(p)}."
        sub = ("Get notified &mdash; it&rsquo;s free. You&rsquo;ll hear the moment it launches, plus a few previews "
               "on the way. Nothing to pay, and you can unsubscribe any time.")
        if kind:   # the form's consent covers launch news, not previews
            sub = ("Get notified &mdash; it&rsquo;s free. I&rsquo;ll email you the day it launches. "
                   "Nothing to pay, and you can unsubscribe any time.")
        cta = (f'<a href="{p.get("notify")}" target="_blank" rel="noopener" class="btn btn-primary">Get notified &mdash; free <span class="arw">&rarr;</span></a>'
               f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Join the Discord</a>')
    else:
        h, sub = f"{p['name']} is {coming(p)}.", "Join the Discord to hear the moment it lands — and help shape it."
        cta = (f'<a href="{C.DISCORD_URL}" class="btn btn-discord" target="_blank" rel="noopener">{C.DISCORD_SVG} Get notified</a>'
               f'<a href="/#contact" class="btn btn-ghost">Contact</a>')
    if kind:
        cta = signup_ctas(slug, p, "Get help" if kind == "trial" else "Join the Discord")
    return (f'<section class="p-band"><div class="wrap"><div class="kicker" style="display:inline-block;">'
            f'<span class="tick">//</span>&nbsp; {p["name"]}</div><h2>{h}</h2><p>{sub}</p>'
            f'<div class="p-cta-row">{cta}</div>{tax_note(p)}{offline_note(p)}</div></section>')


def tax_note(p):
    """C.TAX_LINE under a paid app's buy buttons (operator, 14 Dec 2026: tax on top)."""
    return f'<p class="p-tax">{C.TAX_LINE}</p>' if p["status"] == "buy" else ""


def status_row(p):
    if p["status"] in ("free", "module"):
        return '<div class="srow"><span class="k">Price</span><span class="v g">Free</span></div>'
    if p.get("launch"):
        return f'<div class="srow"><span class="k">Price</span><span class="v">{p["launch"]["card"]}</span></div>'
    if p["status"] == "buy":
        sale = p.get("sale")
        if sale:
            v = (f'<span class="sale-only" {sale_attrs(sale)} hidden><s>{sale["was"]}</s> '
                 f'<b style="color:var(--green)">{sale["now"]}</b></span>'
                 f'<span class="sale-reg">{p.get("price", "")}</span>')
        else:
            v = p.get("price", "In store")
        return f'<div class="srow"><span class="k">Price</span><span class="v">{v}</span></div>'
    return f'<div class="srow"><span class="k">Status</span><span class="v">{coming(p, cap=True)}</span></div>'


def longform(p):
    """Optional long-form copy: story, what-it-does, who-uses-it, FAQ."""
    lf = p.get("longform")
    if not lf:
        return ""
    def kick(t): return f'<div class="kicker p-sec-k"><span class="tick">//</span>&nbsp; {t}</div>'
    def paras(b): return "".join(f"<p>{x}</p>" for x in b["paras"])
    def items(b): return "".join(f'<div class="lf-item"><h3>{h}</h3><p>{t}</p></div>' for h, t in b["items"])
    def steps(b):
        intro = "".join(f"<p>{x}</p>" for x in b.get("intro", []))
        lis = "".join(f'<li><h3>{h}</h3><p>{t}</p></li>' for h, t in b["items"])
        outro = "".join(f"<p>{x}</p>" for x in b.get("outro", []))
        return f'{intro}<ol class="lf-steps">{lis}</ol>{outro}'
    blocks = []
    if "story" in lf: blocks.append(kick(lf["story"]["kicker"]) + paras(lf["story"]))
    if "howto" in lf: blocks.append(kick(lf["howto"]["kicker"]) + steps(lf["howto"]))
    if "what" in lf:  blocks.append(kick(lf["what"]["kicker"]) + items(lf["what"]))
    if "who" in lf:   blocks.append(kick(lf["who"]["kicker"]) + paras(lf["who"]))
    if "faq" in lf:   blocks.append(kick(lf["faq"]["kicker"]) + items(lf["faq"]))
    ids = [("howto" if "lf-steps" in b else "") for b in blocks]
    inner = "".join((f'<div class="lf-block" id="install">{b}</div>' if i == "howto" else f'<div class="lf-block">{b}</div>')
                    for b, i in zip(blocks, ids))
    return f'<section class="lf"><div class="wrap">{inner}</div></section>'


# ------------------------------------------------------------ what's new
# changelog/<slug>.md is a copy of the app's CHANGELOG.md from the apps repo
# (customer-facing; its top entry is the release being prepared). The page
# carries that entry hidden, and a few lines of script show it only when the
# live update manifest (updates/<slug>.json, published by the apps repo's
# /release-live on release day) has the same version — so notes for a build
# that isn't on the store yet never show, and the release-day push of the
# manifest switches them on with no rebuild.

WHATS_NEW_VISIBLE = 6       # bullets before "All changes" (the Quick Reference cover shows six too)
_VER_RE = re.compile(r"^v(\d+\.\d+\.\d+)( - .*)?$")


def changelog_top(slug):
    """(version, [bullet, ...]) for the top entry of changelog/<slug>.md, or None."""
    f = C.ROOT / "changelog" / f"{slug}.md"
    if not f.exists():
        return None
    version, bullets, cur = None, [], None
    for line in f.read_text(encoding="utf-8").splitlines():
        m = _VER_RE.match(line.strip())
        if m:
            if version:
                break
            version = m.group(1)
            continue
        if not version:
            continue
        if line.startswith("- "):
            cur = [line[2:].strip()]
            bullets.append(cur)
        elif line.startswith("  ") and cur is not None and line.strip():
            cur.append(line.strip())
        elif not line.strip():
            cur = None
    if not version or not bullets:
        return None
    return version, [" ".join(b) for b in bullets]


def whats_new(slug, p):
    top = changelog_top(slug)
    if not top:
        return ""
    version, bullets = top
    esc = lambda t: htmlmod.escape(t, quote=False)
    lis = [f"<li>{esc(b)}</li>" for b in bullets]
    shown, rest = lis[:WHATS_NEW_VISIBLE], lis[WHATS_NEW_VISIBLE:]
    more = (f'<details class="wn-more"><summary>All {len(lis)} changes in {version}</summary>'
            f'<ul class="wn-list">{"".join(rest)}</ul></details>') if rest else ""
    return (f'<section class="wn" id="whats-new" data-slug="{slug}" data-version="{version}" hidden>'
            f'<div class="wrap"><div class="kicker p-sec-k"><span class="tick">//</span>&nbsp; What&rsquo;s new</div>'
            f'<h2 class="wn-h">{htmlmod.escape(p["name"])} {version}<span class="wn-date"></span></h2>'
            f'<ul class="wn-list">{"".join(shown)}</ul>{more}</div></section>')


WHATS_NEW_JS = (
    "(function(){var s=document.getElementById('whats-new');if(!s)return;"
    "fetch('/updates/'+s.dataset.slug+'.json',{cache:'no-store'})"
    ".then(function(r){return r.ok?r.json():null;})"
    ".then(function(m){if(!m||m.version!==s.dataset.version)return;"
    "if(m.released){var d=new Date(m.released+'T12:00:00');"
    "s.querySelector('.wn-date').textContent=' \u00b7 released '+d.toLocaleDateString('en-GB',"
    "{day:'numeric',month:'long',year:'numeric'});}"
    "s.hidden=false;if(location.hash==='#whats-new')s.scrollIntoView();})"
    ".catch(function(){});})();"
)


def faq_ld(p):
    """schema.org FAQPage for a product's long-form FAQ, or None."""
    items = (p.get("longform") or {}).get("faq", {}).get("items")
    if not items:
        return None
    strip = lambda t: htmlmod.unescape(t)
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": strip(q),
         "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


def build_page(slug, p):
    if p.get("launch"):
        launch_check(slug, p)
    if slug == "mitrokicks" and p["status"] == "buy" and not (p.get("store") and slug in C.DOWNLOADS):
        raise SystemExit("build_products: mitrokicks is on sale but CHECKOUT['mitrokicks'] or "
                         "DOWNLOADS['mitrokicks'] isn't set (Store's buy slug, ROADMAP's file names)")
    tagcls = " free" if p["tag"] == "Free" else ""
    abbr = f'<span class="abbr">{p["abbr"]}</span>' if p["abbr"] else ""
    formerly = (f'<span class="formerly" style="color:var(--muted);font-weight:500;font-size:0.45em;margin-left:10px;'
                f'letter-spacing:0;white-space:nowrap;">(formerly {FORMERLY[slug]})</span>') if slug in FORMERLY else ""
    features = "".join(f'<li>{CK}<span>{f}</span></li>' for f in p["features"])
    chips = "".join(f'<span class="spec">{s}</span>' for s in p["specs"])
    trial = ('<div class="srow"><span class="k">Trial</span><span class="v">20-min sessions</span></div>'
             if p.get("trial") else "")
    maker = '<div class="srow"><span class="k">Maker</span><span class="v">dylanmaudio</span></div>'
    # A launch app's two guides, current to its version (the post-launch review: nothing
    # linked them once the beta pages went; MARKETING MANAGER, 28 Dec 2026).
    g = f"/guides/{C.page_slug(slug)}"
    guides = ('<div class="srow"><span class="k">Guides</span><span class="v">'
              f'<a href="{g}-quick-reference.pdf" target="_blank" rel="noopener">Quick Reference</a> &middot; '
              f'<a href="{g}-reference-manual.pdf" target="_blank" rel="noopener">Manual</a> (PDF)</span></div>'
              if p.get("launch") else "")

    p_title = p.get("seo_title") or f"{p['name']} — Dylan [M] Audio"
    p_desc = p.get("seo_desc") or f"{p['name']} — {p['tagline']}"      # <meta name=description>
    og_desc = p.get("seo_desc") or p["tagline"]                          # og / twitter description
    ld = {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": p.get("seo_name", p["name"]),
          "operatingSystem": p.get("os", "macOS 11+"), "applicationCategory": "MultimediaApplication",
          "description": htmlmod.unescape(p["tagline"]), "url": C.abs_url(C.product_page(slug).lstrip("/")),
          "author": {"@type": "Person", "name": "Dylan Mitrovich", "url": C.SITE_ROOT + "/"}}
    if p["status"] in ("free", "module"):
        ld["offers"] = {"@type": "Offer", "price": "0", "priceCurrency": "USD"}
    elif p["status"] == "buy" and p.get("price"):
        sale = p.get("sale")
        if sale and not sale.get("from"):
            ld["offers"] = {"@type": "Offer", "price": sale["now"].lstrip("$"), "priceCurrency": "USD",
                            "url": p["store"], "priceValidUntil": sale["until"]}
        else:
            ld["offers"] = {"@type": "Offer", "price": p["price"].lstrip("$"),
                            "priceCurrency": "USD", "url": p["store"]}
    sale = p.get("sale")
    sale_banner = ("" if not sale else
                   f'<div class="sale-banner sale-only" {sale_attrs(sale)} hidden>'
                   f'<span class="s-hi">{sale_label(sale)} &mdash; {sale["now"]}</span>'
                   f'<span class="s-sub"><s>was {sale["was"]}</s> &middot; code <b>{sale["code"]}</b> &middot; until {sale["until_label"]}</span>'
                   f'</div>')
    manual_btn = ("" if p.get("manual") is False else
                  f'<a class="btn btn-ghost" href="{p.get("manual_url") or f"/guides/{slug}-quick-reference.pdf"}" '
                  f'target="_blank" rel="noopener">{p.get("manual_label", "Manual (PDF)")} &#8599;</a>')
    glance = p.get("glance") or [("Platform", "macOS 11+"), ("Chip", "Apple Silicon &amp; Intel")]
    glance_rows = "".join(f'<div class="srow"><span class="k">{k}</span><span class="v">{v}</span></div>'
                          for k, v in glance)
    fld = faq_ld(p)
    if fld:
        ld = {"@context": "https://schema.org", "@graph": [{k: v for k, v in ld.items() if k != "@context"}, fld]}
    seo = C.seo_head(C.product_page(slug).lstrip("/"), p_title, og_desc,
                     image=f"assets/{p['icon']}", noindex=(slug not in INDEXED), ld=ld)

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="description" content="{p_desc}">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="/assets/favicon-180.png">
<link rel="icon" href="/assets/logo.png">
<title>{p_title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
{seo}
<style>{CSS}{SIGNUP_CSS if signup_kind(slug, p) else ''}{TIPS_CSS if C.tips_for(slug) else ''}</style>
</head>
<body class="product{(' hue-' + p['hue']) if p.get('hue') else ''}">
{nav("software")}

<section class="p-hero">
  <div class="p-hero-inner">
    <a class="crumb" href="/#software">&larr; All software</a>
    <div class="p-id">
      <img src="/assets/{p['icon']}" alt="{p['name']} app icon" width="72" height="72" />
      <div>
        <h1>{p['name']}{formerly}{abbr}</h1>
        <div class="p-badges"><span class="tag{tagcls}">{p['tag']}</span></div>
      </div>
    </div>
    <p class="p-tagline">{p['tagline']}</p>
    {sale_banner}
    {launch_hero(slug, p) if p.get("launch") else f'<div class="p-cta-row">{hero_cta(p, slug)}{manual_btn}</div>'}
  </div>
</section>

{video_block(p)}

{tips_block(slug)}{gallery_block(slug, p)}

<section><div class="wrap p-grid">
  <div class="p-body">
    <div class="kicker p-sec-k"><span class="tick">//</span>&nbsp; What it does</div>
    <p class="p-lead">{p['lead']}</p>
  </div>
  <div>
    <ul class="feature-list">{features}</ul>
    <div class="side" style="margin-top:24px;">
      <div class="h">// At a glance</div>
      {status_row(p)}
      {glance_rows}
      {trial}
      {guides}
      {maker}
      <div class="chips">{chips}</div>
    </div>
  </div>
</div></section>

{longform(p)}

{whats_new(slug, p)}

{band(p, slug)}{signup_dialog(slug, p)}

{FOOTER}

<script>
  {WHATS_NEW_JS}
  {C.SALE_GUARD_JS}
  {C.UTM_PASS_JS}
  {GALLERY_JS}{signup_js(slug, p)}{TIPS_JS if C.tips_for(slug) else ''}
</script>
</body>
</html>"""
    C.write(f"products/{C.page_slug(slug)}/index.html", C.inject_analytics(html))


if __name__ == "__main__":
    for slug in BUILD:
        build_page(slug, C.PRODUCTS[slug])

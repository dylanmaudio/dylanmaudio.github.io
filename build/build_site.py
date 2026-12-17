#!/usr/bin/env python3
"""Generate the home page -> index.html.

Faithful reproduction of the deployed home page, with the shared Discord URL /
glyph injected from common. Edit content here; run build_all.py to regenerate.
"""
import common as C

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="description" content="__DESC__">
<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="assets/favicon-16.png">
<link rel="apple-touch-icon" sizes="180x180" href="assets/favicon-180.png">
<link rel="icon" href="assets/logo.png">
<title>__TITLE__</title>
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
__SEO__
<style>
  :root {
    --bg:        #0b0e12;
    --surface:   #12171d;
    --surface-2: #161b21;
    --border:    #232b34;
    --hairline:  #1a212a;
    --text:      #e6edf3;
    --muted:     #8b949e;
    --dim:       #5a6573;
    --blue:      #4fa3f7;
    --green:     #62d27a;
    --amber:     #e89e3c;
    --red:       #e85c5c;
    --blue-soft: rgba(79,163,247,0.10);
    --sans: -apple-system, BlinkMacSystemFont, "SF Pro Display", "SF Pro Text", "Helvetica Neue", Arial, sans-serif;
    --mono: ui-monospace, "SF Mono", Menlo, Monaco, Consolas, monospace;
    --maxw: 1120px;
    --pad: clamp(20px, 5vw, 48px);
  }
  * { box-sizing: border-box; }
  html { scroll-behavior: smooth; }
  html, body { margin: 0; }
  body {
    background: var(--bg); color: var(--text); font-family: var(--sans);
    font-size: 16px; line-height: 1.6; -webkit-font-smoothing: antialiased;
    text-rendering: optimizeLegibility; overflow-x: hidden;
  }
  a { color: inherit; text-decoration: none; }
  ::selection { background: rgba(79,163,247,0.28); }
  .wrap { max-width: var(--maxw); margin: 0 auto; padding-inline: var(--pad); }
  .kicker { font-family: var(--mono); font-size: 12px; letter-spacing: 0.14em; text-transform: uppercase; color: var(--blue); }
  .kicker .tick { color: var(--dim); }

  /* Toolbar */
  header.bar { position: sticky; top: 0; z-index: 50; background: rgba(11,14,18,0.82);
    backdrop-filter: blur(12px); -webkit-backdrop-filter: blur(12px); border-bottom: 1px solid var(--hairline); }
  .bar-inner { max-width: var(--maxw); margin: 0 auto; padding: 12px var(--pad); display: flex; align-items: center; gap: 20px; }
  .wordmark { font-weight: 600; font-size: 15px; letter-spacing: 0.09em; text-transform: uppercase; display: flex; align-items: center; gap: 10px; white-space: nowrap; }
  .wordmark .logo-mark { width: 26px; height: 26px; border-radius: 50%; display: block; }
  .wordmark .br { color: var(--blue); font-weight: 700; letter-spacing: 0; margin: 0 -0.18em; }
  .bar nav { margin-left: auto; display: flex; align-items: center; gap: 6px; }
  .bar nav a { font-size: 13px; color: var(--muted); padding: 6px 12px; border-radius: 7px; transition: color .15s, background .15s; }
  .bar nav a:hover { color: var(--text); background: var(--surface-2); }
  .nav-icon { display: inline-flex; align-items: center; padding: 6px 9px; }
  .nav-icon:hover { color: #5865F2; background: var(--surface-2); }
  .bar .store-btn { font-family: var(--mono); font-size: 12px; letter-spacing: 0.03em; color: var(--text);
    border: 1px solid var(--border); padding: 7px 13px; border-radius: 8px; margin-left: 6px; transition: border-color .15s, color .15s; }
  .bar .store-btn:hover { border-color: var(--blue); color: var(--blue); }
  @media (max-width: 760px) { .bar nav a:not(.store-btn):not(.nav-icon) { display: none; } }

  /* Hero */
  .hero { position: relative; overflow: hidden; border-bottom: 1px solid var(--hairline); }
  .hero canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0.5; pointer-events: none; }
  .hero::after { content: ""; position: absolute; inset: 0; pointer-events: none;
    background: radial-gradient(120% 80% at 50% -10%, rgba(79,163,247,0.10), transparent 60%),
      linear-gradient(to bottom, transparent 55%, var(--bg) 100%); }
  .hero-inner { position: relative; z-index: 2; max-width: var(--maxw); margin: 0 auto; padding: clamp(72px,13vw,150px) var(--pad) clamp(60px,10vw,110px); }
  .hero h1 { font-size: clamp(2.5rem, 6.4vw, 4.6rem); line-height: 1.04; letter-spacing: -0.02em; font-weight: 650; margin: 20px 0 0; max-width: 16ch; text-wrap: balance; }
  .hero h1 em { font-style: normal; color: var(--blue); }
  .hero .lede { margin: 22px 0 0; max-width: 54ch; font-size: clamp(1rem,1.6vw,1.18rem); color: var(--muted); }
  .cursor { display: inline-block; width: 8px; height: 1.05em; vertical-align: -0.16em; background: var(--blue); margin-left: 3px; animation: blink 1.1s steps(1) infinite; }
  @keyframes blink { 50% { opacity: 0; } }
  .cta-row { margin-top: 34px; display: flex; flex-wrap: wrap; gap: 12px; }
  .btn { display: inline-flex; align-items: center; gap: 9px; font-size: 14px; font-weight: 500; padding: 11px 18px; border-radius: 9px;
    border: 1px solid transparent; cursor: pointer; transition: all .15s; font-family: inherit; }
  .btn .arw { transition: transform .18s; }
  .btn:hover .arw { transform: translateX(3px); }
  .btn-primary { background: var(--blue); color: #06121f; font-weight: 600; }
  .btn-primary:hover { background: #6cb4fa; }
  .btn-ghost { border-color: var(--border); color: var(--text); }
  .btn-ghost:hover { border-color: var(--muted); background: var(--surface); }
  .btn-discord { background: #5865F2; color: #fff; font-weight: 600; }
  .btn-discord:hover { background: #6b76f0; }
  .hero-strip { margin-top: 46px; display: flex; flex-wrap: wrap; gap: 10px 26px; font-family: var(--mono); font-size: 12px; color: var(--dim); letter-spacing: 0.03em; }
  .hero-strip b { color: var(--muted); font-weight: 500; }
  .hero-strip .sep { color: var(--border); }

  /* Sections */
  section { padding-block: clamp(64px, 10vw, 120px); }
  .sec-head { max-width: 62ch; }
  .sec-head h2 { font-size: clamp(1.7rem, 3.4vw, 2.5rem); letter-spacing: -0.015em; font-weight: 620; margin: 14px 0 0; text-wrap: balance; }
  .sec-head p { color: var(--muted); margin: 16px 0 0; font-size: 1.04rem; }
  #software, #about, #book, #contact { border-bottom: 1px solid var(--hairline); }

  /* Flagship */
  .flagship { --fl: var(--blue); --fl-rgb: 79,163,247; position: relative; margin-top: 44px; display: flex; gap: 26px; align-items: center; flex-wrap: wrap;
    background: linear-gradient(180deg, rgba(var(--fl-rgb),0.07), transparent), var(--surface);
    border: 1px solid color-mix(in srgb, var(--fl) 30%, var(--border)); border-radius: 16px; padding: 28px; transition: border-color .18s; }
  .flagship:hover { border-color: color-mix(in srgb, var(--fl) 55%, var(--border)); }
  .flagship::before { content: ""; position: absolute; left: 28px; right: 28px; top: 0; height: 1px;
    background: linear-gradient(90deg, transparent, var(--fl), transparent); opacity: 0.6; }
  .flagship .fl-icon { width: 88px; height: 88px; border-radius: 20px; box-shadow: 0 8px 24px rgba(0,0,0,0.5); flex-shrink: 0; display: block; }
  .flagship .fl-main { flex: 1; min-width: 260px; }
  .flagship .fl-badge { font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--fl);
    border: 1px solid color-mix(in srgb, var(--fl) 40%, var(--border)); background: rgba(var(--fl-rgb),0.1); border-radius: 999px; padding: 3px 10px; display: inline-block; }
  .flagship h3 { margin: 12px 0 8px; font-size: 1.5rem; font-weight: 640; letter-spacing: -0.01em; }
  .flagship .fl-main > p { margin: 0 0 14px; color: var(--muted); font-size: 1.02rem; max-width: 54ch; }
  .flagship .fl-cta { display: flex; flex-direction: column; align-items: flex-end; justify-content: center; gap: 10px; }
  @media (max-width: 720px) { .flagship .fl-cta { align-items: flex-start; } }
  .flagship .card-link { color: var(--fl); }
  .flagship.fl-red { --fl: #ea3c43; --fl-rgb: 234,60,67; }   /* Show Recorder's app red (common.HUES sr), where Console Control is blue */
  .flagship + .flagship { margin-top: 18px; }
  .flagship.fl-bridge { --fl: #4db0ec; --fl-rgb: 77,176,236; padding-top: 24px; padding-bottom: 24px; }   /* Console Bridge's light blue (common.HUES bridge) */
  .flagship.fl-bridge .fl-icon { width: 72px; height: 72px; border-radius: 17px; }
  @media (min-width: 721px) { .flagship.fl-bridge .fl-icon { margin: 0 8px; } }   /* centred in the 88px column, so its text lines up with the flagships above */
  .flagship.fl-bridge h3 { font-size: 1.3rem; }
  .flagship.fl-bridge .price { font-family: var(--mono); color: var(--green); }

  .sub-head { margin-top: 48px; display: flex; align-items: baseline; gap: 14px; flex-wrap: wrap; }
  .sub-head .sub-note { color: var(--dim); font-size: 0.92rem; }
  .sub-head + .apps, .sub-head + .bundles, .sub-head + .companion { margin-top: 18px; }

  /* App cards */
  .apps { margin-top: 44px; display: grid; grid-template-columns: repeat(2, 1fr); gap: 18px; }
  @media (max-width: 760px) { .apps { grid-template-columns: 1fr; } }
  .apps.three { grid-template-columns: repeat(3, 1fr); }
  @media (max-width: 980px) { .apps.three { grid-template-columns: 1fr; } }
  .card { position: relative; background: var(--surface); border: 1px solid var(--border);
    border-radius: 14px; padding: 24px; display: flex; flex-direction: column; gap: 16px; transition: border-color .18s, transform .18s; }
  .card::before { content: ""; position: absolute; left: 24px; right: 24px; top: 0; height: 1px;
    background: linear-gradient(90deg, transparent, var(--blue), transparent); opacity: 0; transition: opacity .18s; }
  .card:hover { border-color: color-mix(in srgb, var(--blue) 50%, var(--border)); transform: translateY(-3px); }
  .card:hover::before { opacity: 0.6; }
  .card-top { display: flex; align-items: center; gap: 15px; }
  .app-icon { width: 56px; height: 56px; flex-shrink: 0; border-radius: 13px; display: block; box-shadow: 0 4px 14px rgba(0,0,0,0.4); }
  .card h3 { margin: 0; font-size: 1.12rem; font-weight: 600; letter-spacing: -0.01em; }
  .card .abbr { color: var(--dim); font-weight: 500; font-size: 0.82em; margin-left: 4px; }
  .tag { font-family: var(--mono); font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase;
    padding: 3px 8px; border-radius: 999px; margin-top: 6px; display: inline-block;
    border: 1px solid color-mix(in srgb, var(--blue) 32%, var(--border)); color: var(--blue); background: rgba(79,163,247,0.08); }
  /* A release note beside an app's tag, in its hue (TCT 1.5.0's violet, operator 5 Dec). */
  .tag.nv { margin-left: 6px; border-color: color-mix(in srgb, #9d5bf4 45%, var(--border)); color: #b58af7; background: rgba(157,91,244,0.12); }
  .tag.free { border-color: color-mix(in srgb, var(--green) 38%, var(--border)); color: var(--green); background: rgba(98,210,122,0.08); }
  .card p { margin: 0; color: var(--muted); font-size: 0.95rem; line-height: 1.58; }
  .specs { display: flex; flex-wrap: wrap; gap: 6px; }
  .spec { font-family: var(--mono); font-size: 11px; color: var(--dim); border: 1px solid var(--hairline); border-radius: 6px; padding: 3px 8px; background: var(--bg); }
  .card-foot { margin-top: auto; padding-top: 6px; display: flex; align-items: center; justify-content: space-between; gap: 12px; }
  .price { font-family: var(--mono); font-size: 15px; color: var(--text); font-variant-numeric: tabular-nums; }
  .price.free { color: var(--green); }
  .price s { color: var(--dim); font-size: 0.82em; margin-right: 2px; }
  [hidden] { display: none !important; }
  .card-link { font-size: 13px; font-weight: 500; color: var(--blue); display: inline-flex; align-items: center; gap: 6px; }
  .card-link .arw { transition: transform .18s; }
  .card:hover .card-link .arw { transform: translateX(3px); }
  .soon { font-family: var(--mono); font-size: 12px; letter-spacing: 0.06em; text-transform: uppercase;
    color: var(--amber); border: 1px solid color-mix(in srgb, var(--amber) 38%, var(--border));
    background: rgba(232,158,60,0.09); border-radius: 999px; padding: 5px 12px; white-space: nowrap; }
  .card-foot .soon { margin-left: auto; }
  .out { font-family: var(--mono); font-size: 12px; letter-spacing: 0.06em; text-transform: uppercase;
    color: var(--green); border: 1px solid color-mix(in srgb, var(--green) 38%, var(--border));
    background: color-mix(in srgb, var(--green) 9%, transparent); border-radius: 999px; padding: 5px 12px; white-space: nowrap; }
  .flagship .fl-cta .price { text-align: right; }
  @media (max-width: 720px) { .flagship .fl-cta .price { text-align: left; } }

  /* Bundles */
  .bundles { margin-top: 18px; display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
  @media (max-width: 760px) { .bundles { grid-template-columns: 1fr; } }
  .bundle { background: linear-gradient(180deg, var(--blue-soft), transparent), var(--surface);
    border: 1px solid var(--border); border-radius: 14px; padding: 22px 24px; display: flex; align-items: stretch; gap: 18px; flex-wrap: wrap; transition: border-color .18s; }
  .bundle.best { border-color: color-mix(in srgb, var(--green) 45%, var(--border)); }
  .bundle:hover { border-color: color-mix(in srgb, var(--blue) 50%, var(--border)); }
  .bundle .b-main { flex: 1; min-width: 220px; }
  .bundle h4 { margin: 0; font-size: 1.05rem; font-weight: 600; display: flex; align-items: center; gap: 10px; }
  .bundle p { margin: 6px 0 0; color: var(--muted); font-size: 0.9rem; }
  .bundle .b-buy { display: flex; flex-direction: column; justify-content: flex-end; align-items: flex-end; gap: 6px; }
  /* The Launch Bundle (C.LAUNCH_BUNDLE, until 31 January): the flagships' blue, full width, first. */
  .bundle.launch { grid-column: 1 / -1; position: relative; --fl-rgb: 79,163,247;
    background: linear-gradient(180deg, rgba(var(--fl-rgb),0.07), transparent), var(--surface);
    border-color: color-mix(in srgb, var(--blue) 30%, var(--border)); }
  .bundle.launch::before { content: ""; position: absolute; left: 28px; right: 28px; top: 0; height: 1px;
    background: linear-gradient(90deg, transparent, var(--blue), transparent); opacity: 0.6; }
  .bundle.launch .save { color: var(--blue); }
  .bundle .save { font-family: var(--mono); font-size: 10px; letter-spacing: 0.06em; text-transform: uppercase;
    color: var(--green); border: 1px solid color-mix(in srgb, var(--green) 40%, var(--border));
    background: rgba(98,210,122,0.10); padding: 2px 7px; border-radius: 999px; }
  .bundle .b-price { font-family: var(--mono); font-size: 17px; font-variant-numeric: tabular-nums; }
  .bundle .b-price .was { color: var(--dim); text-decoration: line-through; font-size: 0.78em; margin-right: 4px; }

  /* Companion module strip */
  .companion { margin-top: 18px; display: flex; align-items: center; gap: 20px; flex-wrap: wrap;
    background: var(--surface); border: 1px solid var(--border); border-radius: 14px; padding: 20px 24px; transition: border-color .18s; }
  .companion:hover { border-color: color-mix(in srgb, var(--green) 45%, var(--border)); }
  .companion img { width: 56px; height: 56px; border-radius: 13px; flex-shrink: 0; }
  .companion .c-main { flex: 1; min-width: 240px; }
  .companion h4 { margin: 0; font-size: 1.05rem; font-weight: 600; display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
  .companion p { margin: 6px 0 0; color: var(--muted); font-size: 0.9rem; }
  .companion .new { font-family: var(--mono); font-size: 10px; letter-spacing: 0.06em; text-transform: uppercase;
    color: var(--green); border: 1px solid color-mix(in srgb, var(--green) 40%, var(--border));
    background: rgba(98,210,122,0.10); padding: 2px 7px; border-radius: 999px; }

  .note { margin-top: 30px; font-family: var(--mono); font-size: 12px; color: var(--dim); display: flex; align-items: center; gap: 9px; }
  .note .d { width: 6px; height: 6px; border-radius: 50%; background: var(--amber); flex-shrink: 0; }

  /* About teaser */
  .about-teaser { display: grid; grid-template-columns: 0.72fr 1fr; gap: clamp(28px,5vw,56px); align-items: center; }
  @media (max-width: 780px) { .about-teaser { grid-template-columns: 1fr; gap: 26px; } }
  .at-photo { position: relative; display: block; border-radius: 16px; overflow: hidden;
    border: 1px solid var(--border); box-shadow: 0 16px 40px rgba(0,0,0,0.45); aspect-ratio: 4/5; max-width: 360px; }
  @media (max-width: 780px) { .at-photo { max-width: 300px; } }
  .at-photo img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .4s ease; }
  .at-photo:hover img { transform: scale(1.03); }
  .at-photo::after { content: ""; position: absolute; inset: 0; background: linear-gradient(to top, rgba(11,14,18,0.6), transparent 45%); }
  .at-photo-cap { position: absolute; left: 14px; bottom: 12px; z-index: 2; }
  .at-photo-cap .mono { font-family: var(--mono); font-size: 11px; color: var(--muted); letter-spacing: 0.08em; }
  .at-copy h2 { font-size: clamp(1.7rem,3.4vw,2.4rem); letter-spacing: -0.015em; font-weight: 620; margin: 14px 0 0; text-wrap: balance; max-width: 20ch; }
  .at-copy p { color: var(--muted); margin: 18px 0 0; font-size: 1.06rem; max-width: 58ch; }
  .at-creds { margin-top: 22px; display: flex; flex-wrap: wrap; gap: 9px; }
  .at-creds .cred { font-family: var(--mono); font-size: 12px; color: var(--muted); border: 1px solid var(--border); border-radius: 999px; padding: 6px 12px; background: var(--surface); }
  .at-creds .cred b { color: var(--text); font-weight: 500; }

  /* Booking */
  .book-grid { margin-top: 44px; display: grid; grid-template-columns: 1fr 1.1fr; gap: 40px; align-items: stretch; }
  @media (max-width: 860px) { .book-grid { grid-template-columns: 1fr; gap: 28px; } }
  .book-copy h3 { margin: 0 0 14px; font-size: 1.3rem; font-weight: 620; letter-spacing: -0.01em; }
  .book-copy p { color: var(--muted); margin: 0 0 20px; max-width: 46ch; }
  .book-list { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 12px; }
  .book-list li { display: flex; gap: 12px; align-items: flex-start; color: var(--text); font-size: 0.98rem; }
  .book-list .bullet { color: var(--blue); font-family: var(--mono); flex-shrink: 0; }
  .avail-note { margin: 26px 0 0; font-size: 0.9rem; color: var(--dim); max-width: 44ch; }
  .avail-note b { color: var(--muted); font-weight: 500; }
  .avail-note a { color: var(--blue); }
  .avail-note a:hover { text-decoration: underline; }
  .book-list li span.sub { color: var(--muted); font-size: 0.86rem; display: block; margin-top: 2px; }
  .cal-embed { background: var(--surface); border: 1px solid var(--border); border-radius: 16px; display: flex; flex-direction: column; }
  .cal-embed.cal-live { padding: 0; overflow: hidden; }
  .cal-iframe { display: block; width: 100%; height: 660px; border: 0; background: #fff; }
  @media (max-width: 520px) { .cal-iframe { height: 740px; } }

  /* Contact */
  #contact .wrap { max-width: 760px; }
  .contact-head { text-align: center; }
  .contact-head h2 { font-size: clamp(1.9rem, 4vw, 2.7rem); letter-spacing: -0.02em; margin: 16px 0 0; font-weight: 640; text-wrap: balance; }
  .contact-head p { color: var(--muted); margin: 16px auto 0; max-width: 46ch; }
  form.contact { margin-top: 40px; display: grid; gap: 18px; }
  .field { display: flex; flex-direction: column; gap: 8px; }
  .field.row2 { display: grid; grid-template-columns: 1fr 1fr; gap: 18px; }
  @media (max-width: 620px) { .field.row2 { grid-template-columns: 1fr; } }
  .field label { font-family: var(--mono); font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--dim); }
  .field input, .field select, .field textarea { background: var(--surface); border: 1px solid var(--border); color: var(--text);
    border-radius: 9px; padding: 12px 14px; font-size: 15px; font-family: inherit; outline: none; transition: border-color .15s; width: 100%; }
  .field textarea { resize: vertical; min-height: 130px; line-height: 1.55; }
  .field input:focus, .field select:focus, .field textarea:focus { border-color: var(--blue); }
  .field select { appearance: none; -webkit-appearance: none;
    background-image: linear-gradient(45deg, transparent 50%, var(--muted) 50%), linear-gradient(135deg, var(--muted) 50%, transparent 50%);
    background-position: calc(100% - 20px) 55%, calc(100% - 15px) 55%; background-size: 5px 5px, 5px 5px; background-repeat: no-repeat; }
  form.contact .submit-row { display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; }
  .form-note { font-family: var(--mono); font-size: 11px; color: var(--dim); }
  .form-success { display: none; text-align: center; padding: 40px 24px; border: 1px solid color-mix(in srgb, var(--green) 40%, var(--border));
    border-radius: 14px; background: rgba(98,210,122,0.06); margin-top: 40px; }
  .form-success.show { display: block; }
  .form-success .chk { width: 46px; height: 46px; border-radius: 50%; margin: 0 auto 16px; display: grid; place-items: center;
    background: rgba(98,210,122,0.14); border: 1px solid color-mix(in srgb, var(--green) 50%, var(--border)); color: var(--green); }
  .form-success h3 { margin: 0 0 8px; font-size: 1.2rem; }
  .form-success p { color: var(--muted); margin: 0; }
  .form-error { display: none; text-align: center; margin-top: 20px; padding: 13px 18px;
    border: 1px solid color-mix(in srgb, var(--red) 45%, var(--border)); border-radius: 11px; background: rgba(232,92,92,0.08); color: var(--red); font-size: 0.92rem; }

  /* Community */
  .community { text-align: center; }
  .community h2 { font-size: clamp(1.7rem, 3.4vw, 2.4rem); letter-spacing: -0.02em; font-weight: 640; margin: 14px 0 0; text-wrap: balance; }
  .community p { color: var(--muted); margin: 16px auto 0; max-width: 50ch; }
  .community .c-row { margin-top: 28px; display: flex; justify-content: center; gap: 12px; flex-wrap: wrap; }
  .community .c-note { font-family: var(--mono); font-size: 11px; color: var(--dim); margin-top: 16px; letter-spacing: 0.04em; }

  /* Footer */
  footer.site { border-top: 1px solid var(--hairline); padding: 34px var(--pad); }
  .foot-inner { max-width: var(--maxw); margin: 0 auto; display: flex; align-items: center; justify-content: space-between; gap: 16px; flex-wrap: wrap; font-size: 13px; color: var(--dim); }
  .foot-inner .fl { display: flex; gap: 20px; flex-wrap: wrap; }
  .foot-inner a:hover { color: var(--text); }
  .foot-inner .fl .di:hover { color: #5865F2; }
  .foot-mono { font-family: var(--mono); font-size: 12px; }
  .foot-legal { max-width: 78ch; margin: 20px auto 0; padding-top: 18px; border-top: 1px solid var(--hairline); font-size: 11.5px; line-height: 1.5; color: var(--dim); }

  @media (prefers-reduced-motion: reduce) { * { animation: none !important; scroll-behavior: auto !important; } .cursor { opacity: 1; } }
</style>
</head>
<body>
<header class="bar">
  <div class="bar-inner">
    <a href="#top" class="wordmark"><img class="logo-mark" src="assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</a>
    <nav>
      <a href="#software">Software</a>
      <a href="about.html">About</a>
      <a href="#book">Book</a>
      <a href="#contact">Contact</a>
      <a href="__DISCORD_URL__" class="nav-icon" aria-label="Join the Discord" target="_blank" rel="noopener">__DISCORD_SVG__</a>
      <a href="/pricing/" class="store-btn">Store</a>
    </nav>
  </div>
</header>

<a id="top"></a>
<section class="hero">
  <canvas id="scope" aria-hidden="true"></canvas>
  <div class="hero-inner">
    <div class="kicker"><span class="tick">//</span>&nbsp; Front of House &middot; Toolmaker</div>
    <h1>World-class live sound &mdash; and the <em>tools</em> that run the show behind it.</h1>
    <p class="lede">I&rsquo;m Dylan Mitrovich &mdash; a front-of-house engineer and audio educator with global touring experience. Between shows I build precise Mac and Windows software for live-sound consoles.<span class="cursor" aria-hidden="true"></span></p>
    <div class="cta-row">
      <a href="#software" class="btn btn-primary">Explore the software <span class="arw">&rarr;</span></a>
      <a href="#book" class="btn btn-ghost">Book a session</a>
    </div>
    <div class="hero-strip">
      <span><b>FOH</b> engineer</span><span class="sep">/</span>
      <span><b>Audio</b> educator</span><span class="sep">/</span>
      <span><b>7</b> apps</span><span class="sep">/</span>
      <span><b>Mac</b> &amp; <b>Windows</b></span>
    </div>
  </div>
</section>

<section id="software">
  <div class="wrap">
    <div class="sec-head">
      <div class="kicker"><span class="tick">//</span>&nbsp; Software</div>
      <h2>Tools I build for the console in front of you.</h2>
      <p>From a complete automation platform and a show recorder to focused menu-bar utilities, designed on tour and tested at showtime. The utilities work with consoles from Allen &amp; Heath, Behringer, DiGiCo and Waves (each app&rsquo;s page lists its desks). Console Control and Console Recorder work with all four makers&rsquo; desks too, through the free Console Bridge.</p>
    </div>

    <article class="flagship">
      <img class="fl-icon" src="assets/console-control.png" alt="Console Control app icon" width="88" height="88" />
      <div class="fl-main">
        <span class="fl-badge">Flagship</span>
        <h3>Console Control</h3>
        <p><strong>Complete console automation programmed on a timeline, locked to timecode or fired from a cue list.</strong> Every fader, mute, Scene, Action and send, programmed against your show&rsquo;s own audio and fired exactly when the show gets there &mdash; drop in anywhere and the desk is right. Works with the Allen &amp; Heath dLive, Avantis, SQ and Qu, the Behringer WING, the DiGiCo SD and Quantum, and the Waves LV1, through the free Console Bridge.</p>
        <div class="specs"><span class="spec">timeline</span><span class="spec">timecode</span><span class="spec">show automation</span><span class="spec">multi-console</span></div>
      </div>
      <div class="fl-cta"><span class="out">Out now</span><span class="price">__CARD_CC__</span><a href="products/console-control/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
    </article>

    <article class="flagship fl-red">
      <img class="fl-icon" src="assets/show-recorder.png" alt="Console Recorder app icon" width="88" height="88" />
      <div class="fl-main">
        <span class="fl-badge">Flagship</span>
        <h3>Console Recorder</h3>
        <p><strong>The DAW built for live sound. A robust record and playback solution with direct console integration, and in-built mix post-processing.</strong> Every channel from any console to its own file, the desk&rsquo;s 2-track through a full mastering chain as it records, and the night played back out for a virtual soundcheck. No paid upgrades.</p>
        <div class="specs"><span class="spec">multitrack</span><span class="spec">mastering</span><span class="spec">virtual soundcheck</span><span class="spec">any console</span></div>
      </div>
      <div class="fl-cta"><span class="out">Out now</span><span class="price">__CARD_CR__</span><a href="products/console-recorder/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
    </article>

    <article class="flagship fl-bridge">
      <img class="fl-icon" src="assets/midi-bridge.png" alt="Console Bridge app icon" width="72" height="72" />
      <div class="fl-main">
        <span class="fl-badge">Essential tool</span><span class="tag nv">New v1.5</span>
        <h3>Console Bridge</h3>
        <p><strong>Console Bridge (formerly MIDI Bridge): one control link between your show computer and your console.</strong> 8 console families from 4 manufacturers &mdash; Allen &amp; Heath dLive, Avantis, SQ and Qu, Behringer WING, DiGiCo SD and Quantum, Waves LV1 &mdash; with real connection status and errors in words. One connection the other apps share &mdash; and Stream Deck control through Companion, with the console&rsquo;s state on the keys.</p>
        <div class="specs"><span class="spec">8 console families</span><span class="spec">live monitor</span><span class="spec">menu-bar status</span></div>
      </div>
      <div class="fl-cta"><span class="price free">Free</span><a href="products/console-bridge/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
    </article>

    <div class="sub-head"><span class="kicker"><span class="tick">//</span>&nbsp; Stream Deck control</span><span class="sub-note">Free, through Bitfocus Companion.</span></div>
    <a class="companion" href="products/companion/">
      <img src="assets/companion.png" alt="Companion module icon" width="56" height="56" />
      <div class="c-main">
        <h4>The dylanmaudio Companion module <span class="new">New &middot; free</span></h4>
        <p>The dylanmaudio module for Bitfocus Companion: your console and every app on Stream Deck keys, with the state back on the keys &mdash; names, levels, mutes, the current scene, talkback and failover.</p>
      </div>
      <span class="card-link">Learn more <span class="arw">&rarr;</span></span>
    </a>

    <div class="sub-head"><span class="kicker"><span class="tick">//</span>&nbsp; The Utility Apps</span><span class="sub-note">Small menu-bar tools that each do one job well.</span></div>

    <div class="apps three">
      <article class="card">
        <div class="card-top">
          <img class="app-icon" src="assets/talk-light-trigger.png" alt="Talk Light Trigger app icon" width="56" height="56" />
          <div><h3>Talk Light Trigger<span class="abbr">TLT</span></h3><span class="tag">Multi-console</span><span class="tag nv">New v1.4</span></div>
        </div>
        <p>Someone talks on the shout bus and your console&rsquo;s own lights flash, so you know to put the headphones on: the dLive or Avantis surface, the SQ&rsquo;s light bar, the WING&rsquo;s LEDs, a DiGiCo&rsquo;s macros. A talkback, shout or call light with nothing to rig, cancelled from the desk.</p>
        <div class="specs"><span class="spec">signal &rarr; trigger</span><span class="spec">tally</span><span class="spec">menu bar</span></div>
        <div class="card-foot"><span class="price">$19</span><a href="products/talk-light-trigger/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
      </article>

      <article class="card">
        <div class="card-top">
          <img class="app-icon" src="assets/pilot-tone-trigger.png" alt="Pilot Tone Trigger app icon" width="56" height="56" />
          <div><h3>Pilot Tone Trigger<span class="abbr">PTT</span></h3><span class="tag">Multi-console</span><span class="tag nv">New v1.4</span></div>
        </div>
        <p>A pilot tone drops — a playback machine, a Waves server, a plugin host — and your console switches to the backup you already built: main/backup playback or the "inserts out" scene, with no switching hardware. On the dLive, Avantis, SQ, WING and DiGiCo SD and Quantum.</p>
        <div class="specs"><span class="spec">tone detect</span><span class="spec">auto-failover</span><span class="spec">Waves failover</span></div>
        <div class="card-foot"><span class="price">$59</span><a href="products/pilot-tone-trigger/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
      </article>

      <article class="card">
        <div class="card-top">
          <img class="app-icon" src="assets/time-code-tool.png" alt="Time Code Tool app icon" width="56" height="56" />
          <div><h3>Time Code Tool<span class="abbr">TCT</span></h3><span class="tag">Universal</span><span class="tag nv">New v1.5</span></div>
        </div>
        <p>Read incoming LTC or MTC and see how healthy it is; send it on clean as LTC, MTC or both, at any frame rate; or be the timecode master and render LTC to a WAV. A far steadier endpoint than piping LTC straight into a DAW. Works with any console.</p>
        <div class="specs"><span class="spec">LTC in</span><span class="spec">MTC out</span><span class="spec">LTC&rarr;WAV</span></div>
        <div class="card-foot"><span class="price">$69</span><a href="products/time-code-tool/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
      </article>
    </div>

    <div class="sub-head"><span class="kicker"><span class="tick">//</span>&nbsp; Bundles</span><span class="sub-note">Buy together and save.</span></div>
    <div class="bundles">
__LAUNCH_BUNDLE__      <div class="bundle">
        <div class="b-main"><h4>Console Menubar Utilities <span class="save">Save $9</span></h4><p>Talk Light Trigger + Pilot Tone Trigger, with the free Console Bridge connecting them to your console &mdash; on Mac and Windows. One key unlocks both paid apps.</p></div>
        <div class="b-buy"><div class="b-price"><span class="was">$78</span> $69</div><a href="__BUY_DLIVE_MENUBAR__" class="card-link">Get bundle <span class="arw">&rarr;</span></a></div>
      </div>
      <div class="bundle best">
        <div class="b-main"><h4>All Menubar Utilities <span class="save">Save $38</span></h4><p>Every menu-bar app &mdash; TLT, PTT and Time Code Tool &mdash; in one licence, on Mac and Windows. One key unlocks all three paid apps; Console Bridge is free for everyone.</p></div>
        <div class="b-buy"><div class="b-price"><span class="was">$147</span> $109</div><a href="__BUY_ALL_MENUBAR__" class="card-link" style="color: var(--green);">Get bundle <span class="arw">&rarr;</span></a></div>
      </div>
    </div>

    <div class="sub-head"><span class="kicker"><span class="tick">//</span>&nbsp; Plugins</span><span class="sub-note">For your DAW or live host.</span></div>
    <div class="apps">
      <article class="card" style="grid-column: 1 / -1;">
        <div class="card-top">
          <img class="app-icon" src="assets/mitrokicks.png" alt="[M]itrokicks icon" width="56" height="56" />
          <div><h3>[M]itrokicks</h3><span class="tag">Plugin</span></div>
        </div>
        <p>My first plugin: a live drum trigger. A drum comes in, it hears the hit and plays your sample, starting on the exact input sample that crosses the threshold, so it adds zero latency. Sidechain filters, velocity 1:1 in dB, and one screen with one control for each job. AU, VST3 and a Standalone app, for Mac and Windows.</p>
        <div class="specs"><span class="spec">drum trigger</span><span class="spec">zero latency</span><span class="spec">AU &middot; VST3</span></div>
        <div class="card-foot"><span class="price">$10</span><a href="products/mitrokicks/" class="card-link">Learn more <span class="arw">&rarr;</span></a></div>
      </article>
    </div>

    <div class="note"><span class="d" aria-hidden="true"></span> Mac: macOS 11 or later &middot; Apple Silicon and Intel &middot; the menubar apps also run on Windows 10 and 11 (64-bit) &middot; Console Control and Console Recorder: Mac &middot; [M]itrokicks: macOS 12 or later and Windows 10 and 11 &middot; prices in USD, tax added at checkout where it applies &middot; the paid menu-bar apps include a full-featured 20-minute trial, and Console Control and Console Recorder work without a key, within limits.</div>
  </div>
</section>

<section id="about">
  <div class="wrap about-teaser">
    <a class="at-photo" href="about.html" aria-label="Read Dylan's full bio">
      <img src="assets/dylan-foh.jpg" alt="Dylan Mitrovich mixing front of house" />
      <span class="at-photo-cap"><span class="mono">// FOH</span></span>
    </a>
    <div class="at-copy">
      <div class="kicker"><span class="tick">//</span>&nbsp; About</div>
      <h2>Engineer first &mdash; which is why the tools work.</h2>
      <p>I&rsquo;m not a software company that discovered live sound; I&rsquo;m a front-of-house engineer with 20+ years on the road who started writing the tools I wished existed at the console &mdash; on Allen&nbsp;&amp;&nbsp;Heath dLive since 2017, and delivering the platform&rsquo;s masterclasses.</p>
      <div class="at-creds">
        <span class="cred"><b>20+ yrs</b> touring</span>
        <span class="cred">dLive <b>since 2017</b></span>
        <span class="cred">Certified <b>Dante</b> &amp; <b>Pro&nbsp;Tools</b> trainer</span>
      </div>
      <a href="about.html" class="btn btn-ghost" style="margin-top:26px;">Read the full story <span class="arw">&rarr;</span></a>
    </div>
  </div>
</section>

<section id="book">
  <div class="wrap">
    <div class="sec-head"><div class="kicker"><span class="tick">//</span>&nbsp; Book</div><h2>Book time, direct on my calendar.</h2></div>
    <div class="book-grid">
      <div class="book-copy">
        <h3>Sessions &amp; consults</h3>
        <p>Pick a slot that suits you &mdash; it syncs straight to my Google Calendar and you get an instant confirmation.</p>
        <ul class="book-list">
          <li><span class="bullet">01</span><span>Console &amp; show-prep coaching<span class="sub">dLive workflows, scene programming, automation</span></span></li>
          <li><span class="bullet">02</span><span>App onboarding &amp; support<span class="sub">Get set up with TLT, PTT, or Time Code Tool</span></span></li>
          <li><span class="bullet">03</span><span>Front-of-house mentoring<span class="sub">One-to-one, for engineers levelling up</span></span></li>
        </ul>
        <p class="avail-note">1-on-1 sessions are <b>subject to availability</b>. No times showing? <a href="#contact">Send a message</a> and we&rsquo;ll find a slot.</p>
      </div>
      <div class="cal-embed cal-live" aria-label="Booking calendar">
        <iframe class="cal-iframe" src="__CAL_EMBED__" title="Book an appointment with Dylan Mitrovich" loading="lazy"></iframe>
      </div>
    </div>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="contact-head">
      <div class="kicker" style="display:inline-block;"><span class="tick">//</span>&nbsp; Contact</div>
      <h2>Questions about the apps, a licence, or a show?</h2>
      <p>Drop a note below and it lands straight in my inbox. No address to harvest &mdash; just tell me what you need.</p>
    </div>
    <form class="contact" id="contactForm" action="https://api.web3forms.com/submit" method="POST" novalidate>
      <input type="hidden" name="access_key" value="__WEB3KEY__" />
      <input type="hidden" name="subject" value="New enquiry from dylanmaudio.com" />
      <input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" style="display:none" aria-hidden="true" />
      <div class="field row2">
        <div class="field"><label for="cf-name">Name</label><input id="cf-name" name="name" type="text" autocomplete="name" required /></div>
        <div class="field"><label for="cf-email">Email</label><input id="cf-email" name="email" type="email" autocomplete="email" required /></div>
      </div>
      <div class="field"><label for="cf-topic">Topic</label>
        <select id="cf-topic" name="topic">
          <option>App support</option>
          <option>Licensing &amp; purchases</option>
          <option>Booking &amp; coaching</option>
          <option>Touring / FOH work</option>
          <option>Something else</option>
        </select>
      </div>
      <div class="field"><label for="cf-msg">Message</label><textarea id="cf-msg" name="message" required></textarea></div>
      <div class="submit-row">
        <span class="form-note">// Replies usually within a day or two.</span>
        <button type="submit" class="btn btn-primary">Send message <span class="arw">&rarr;</span></button>
      </div>
    </form>
    <div class="form-success" id="formSuccess">
      <div class="chk" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></div>
      <h3>Message sent</h3>
      <p>Thanks &mdash; I&rsquo;ll be in touch shortly.</p>
    </div>
    <div class="form-error" id="formError" role="alert">Something went wrong sending that. Please try again in a moment.</div>
  </div>
</section>

<section id="community" class="community">
  <div class="wrap">
    <div class="kicker" style="display:inline-block;"><span class="tick">//</span>&nbsp; Community</div>
    <h2>Join the community.</h2>
    <p>Help, support and feature requests &mdash; plus a place to talk shop with other live-sound engineers. It&rsquo;s where I answer questions and share what&rsquo;s coming next.</p>
    <div class="c-row">
      <a href="__DISCORD_URL__" class="btn btn-discord" target="_blank" rel="noopener">__DISCORD_SVG__ Join the Discord</a>
    </div>
    <div class="c-note">// Free &middot; open to everyone</div>
  </div>
</section>

<footer class="site">
  <div class="foot-inner">
    <div class="wordmark"><img class="logo-mark" src="assets/logo.png" alt="" width="26" height="26" /> Dylan <span class="br">[M]</span> Audio</div>
    <div class="fl"><a href="#software">Software</a><a href="about.html">About</a><a href="#book">Book</a><a href="#contact">Contact</a><a class="di" href="__DISCORD_URL__" target="_blank" rel="noopener">Discord</a><a href="/pricing/">Pricing</a>__TIPS_LINK__<a href="/find-my-key/">Find my key</a><a href="/privacy/">Privacy</a><a href="/terms/">Terms</a><a href="/refunds/">Refunds</a></div>
    <div class="foot-mono">&copy; 2026 Dylan Mitrovich</div>
  </div>
</footer>

<script>
  // Ambient oscilloscope trace behind the hero.
  (function () {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    var canvas = document.getElementById("scope");
    if (!canvas) return;
    var ctx = canvas.getContext("2d");
    var w = 0, h = 0, dpr = Math.min(window.devicePixelRatio || 1, 2);
    function resize() { var r = canvas.getBoundingClientRect(); w = r.width; h = r.height;
      canvas.width = w * dpr; canvas.height = h * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); }
    resize(); window.addEventListener("resize", resize);
    function wave(t, phase, amp, freq, yBase, color, width) {
      ctx.beginPath();
      for (var x = 0; x <= w; x += 4) {
        var k = x / w, env = Math.sin(k * Math.PI);
        var y = yBase + Math.sin(x * freq + t + phase) * amp * env + Math.sin(x * freq * 2.3 + t * 1.4) * amp * 0.28 * env;
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = color; ctx.lineWidth = width; ctx.stroke();
    }
    function frame(ms) {
      var t = ms / 1000; ctx.clearRect(0, 0, w, h); var cy = h * 0.5;
      wave(t * 0.9, 0, 26, 0.014, cy, "rgba(79,163,247,0.22)", 1.5);
      wave(t * 0.6, 2.1, 16, 0.02, cy + 40, "rgba(98,210,122,0.12)", 1.2);
      wave(t * 1.3, 4.0, 12, 0.028, cy - 46, "rgba(232,158,60,0.10)", 1.1);
      if (!reduce) requestAnimationFrame(frame);
    }
    if (reduce) frame(0); else requestAnimationFrame(frame);
  })();

  // Contact form.
  (function () {
    var form = document.getElementById("contactForm"), ok = document.getElementById("formSuccess"), err = document.getElementById("formError");
    if (!form) return;
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var btn = form.querySelector("button[type=submit]");
      if (btn) { btn.disabled = true; btn.dataset.html = btn.innerHTML; btn.textContent = "Sending…"; }
      if (err) err.style.display = "none";
      fetch(form.action, { method: "POST", body: new FormData(form), headers: { "Accept": "application/json" } })
        .then(function (r) { return r.json(); })
        .then(function (data) {
          if (!data.success) throw new Error(data.message || "failed");
          form.style.display = "none"; ok.classList.add("show");
          ok.scrollIntoView({ behavior: "smooth", block: "center" });
        })
        .catch(function () {
          if (btn) { btn.disabled = false; btn.innerHTML = btn.dataset.html; }
          if (err) err.style.display = "block";
        });
    });
  })();
  __SALE_GUARD__
</script>
</body>
</html>"""

def launch_bundle_card():
    """The Launch Bundle's card, first in Bundles, from C.LAUNCH_BUNDLE (the pricing page's words).
    Gone with LAUNCH_BUNDLE on 1 February 2027 (MARKETING MANAGER)."""
    lb = getattr(C, "LAUNCH_BUNDLE", None)
    if not lb:
        return ""
    desc = lb["line"].split("</b> ", 1)[1]
    return (f'      <div class="bundle launch">\n'
            f'        <div class="b-main"><h4>{lb["name"]} <span class="save">Until {lb["until"]}</span></h4><p>{desc}</p></div>\n'
            f'        <div class="b-buy"><div class="b-price"><span class="was">{lb["was"]}</span> {lb["price"]}</div>'
            f'<a href="{C.CHECKOUT[lb["key"]]}" class="card-link">Get bundle <span class="arw">&rarr;</span></a></div>\n'
            f'      </div>\n')


TITLE = "Dylan [M] Audio — Mac & Windows Software for Live Sound Consoles"
DESC = ("Mac and Windows software for live sound consoles — Allen & Heath, Behringer WING, DiGiCo and "
        "Waves LV1 — plus FOH engineering and 1-on-1 "
        "training, from a working front-of-house engineer.")
HOME_LD = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebSite", "@id": C.SITE_ROOT + "/#website", "url": C.SITE_ROOT + "/",
     "name": "Dylan [M] Audio",
     "description": "Mac and Windows software for live sound consoles, plus FOH engineering and training."},
    {"@type": "Person", "@id": C.SITE_ROOT + "/#dylan", "name": "Dylan Mitrovich",
     "alternateName": "Dylan [M] Audio", "url": C.SITE_ROOT + "/",
     "jobTitle": "Front-of-House Engineer & Audio Educator",
     "sameAs": [C.DISCORD_URL]},
]}

out = (HTML.replace("__TITLE__", TITLE)
           .replace("__DESC__", DESC)
           .replace("__SEO__", C.seo_head("/", TITLE, DESC, ld=HOME_LD))
           .replace("__DISCORD_URL__", C.DISCORD_URL).replace("__TIPS_LINK__", C.tips_foot_link())
           .replace("__DISCORD_SVG__", C.DISCORD_SVG)
           .replace("__CAL_EMBED__", C.CAL_EMBED)
           .replace("__WEB3KEY__", C.WEB3FORMS_KEY)
           .replace("__SALE_GUARD__", C.SALE_GUARD_JS + "\n  " + C.UTM_PASS_JS)
           .replace("__LAUNCH_BUNDLE__", launch_bundle_card())
           .replace("__BUY_DLIVE_MENUBAR__", C.CHECKOUT["dlive-menubar"])
           .replace("__BUY_ALL_MENUBAR__", C.CHECKOUT["all-menubar"])
           .replace("__NOTIFY_CC__", C.CHECKOUT["console-control-notify"])
           .replace("__CARD_CC__", C.PRODUCTS["console-control"]["launch"]["card"])
           .replace("__CARD_CR__", C.PRODUCTS["show-recorder"]["launch"]["card"]))

if __name__ == "__main__":
    C.write("index.html", C.inject_analytics(out))

# Changelog — Pilot Tone Trigger (dLive)

Customer-facing version history. Mirrors the Changelog section on the
Lemon Squeezy product page — keep the two in sync (entries below are
written to be copy/pasted there verbatim, minus this header).

One entry per PUBLIC release. The top entry is the release being
prepared: until it ships, keep adding to it and keep its version in step
with setup.py — the build prints it on the Quick Reference cover (first
six bullets, so the most important go first) and in every build's
changelog PDF. Notes on builds that never ship go in BUILD-HISTORY.md.

Note: the public launch was v1.0.5. Everything before it was internal —
those entries are kept below as the history of what launched.

v1.4.0
- Changed: MIDI Bridge is now called Console Bridge (formerly MIDI
  Bridge), and Pilot Tone says so wherever it names it.
- Changed: Send feedback is refused while Pilot Tone Trigger is armed or
  the tone generator is on, as Check for updates is. Its box says it's
  sent through Web3Forms.
- Changed: "Don't fail over for a Mac audio reset" ("for a Windows audio
  reset" on Windows), under Failback, is now on, and the update to this
  version turns it on once for existing setups too. When macOS or
  Windows reports its audio system restarting (an audio driver install,
  for example), the second or two of silence that follows no longer
  fails over; it still fails over if the tone isn't back within 5
  seconds. Silence alone still fails over at once. To turn it off,
  untick it under Failback.
- New: Pilot Tone Trigger works with the Allen & Heath SQ, through
  Console Bridge 1.5.0 or later. The SQ has no Actions, so a failover
  there can do any of three things, each on as many inputs as you
  choose:
  - a mute swap, for playback redundancy: the A inputs are muted and the
    B inputs unmuted, sent to the SQ together, and back on Signal OK;
  - inserts out, for processing redundancy: the inserts of the inputs,
    groups, auxes, matrices and Main LR you choose switch out on a
    failover and back in on Signal OK;
  - a Scene recall, as on the dLive (the SQ's Scenes 1–300).
- New: on an SQ, a Scene recall puts mutes and inserts back as the Scene
  stored them, so Pilot Tone sends its side again after every recall,
  whether from the console, SQ MixPad or Pilot Tone's own Scene.
- New: Pilot Tone Trigger works with the Behringer Wing, through Console
  Bridge 1.5.0 or later. A failover there can do any of three things:
  - a Scene recall, which goes first, before anything else is switched;
  - inserts out, on the inputs and buses you choose, and back in on
    Signal OK;
  - Main/Alt, for source redundancy: the inputs you choose switch to
    their alt source, and back to main on Signal OK. Each needs an alt
    source set on the desk: Start refuses one with none, and if a recall
    clears one while armed, Pilot Tone says so in red.
- New: on a Wing, a scene recall puts inserts and main/alt back as the
  scene stored them, so Pilot Tone sends its side again after every
  recall Console Bridge hears. A GO at the Wing's surface of the scene
  already loaded isn't seen: the Quick Reference says what to do.
- New: on a Wing, Console Bridge reads back each insert and Main/Alt
  switch it sends for Pilot Tone, and sends again any the desk didn't
  take. If the desk still hasn't taken it (with the Wing's OSC remote
  lock on, for example), the status tile reads "Not applied on the desk"
  in red and says which input.
- New: Pilot Tone Trigger works with the DiGiCo SD and Quantum, through
  Console Bridge 1.5.0 or later. Build a macro on the desk for each
  state to switch your inputs, and choose it by name; a failover fires
  the Signal Lost macro first, then recalls the Signal Lost snapshot,
  chosen from the desk's list by its number. Start checks the desk's
  lists first and won't arm if a chosen macro has moved or been renamed,
  or no snapshot has the chosen number. As on the dLive, a recall at the
  desk isn't answered, so keep the inputs your macros switch out of your
  show snapshots' scope. The snapshot is recalled just after its macro,
  so anything the macro changes must be safed in that snapshot, or
  outside its scope. Tested on an SD11 and a Quantum 112.
- New: Pilot Tone Trigger works with the Allen & Heath Avantis, through
  Console Bridge 1.5.0 or later. The Avantis has no Actions, so a
  failover is a mute swap, for playback redundancy (the A inputs muted
  and the B inputs unmuted, sent together, and back on Signal OK), and a
  Scene recall if you choose one, which goes first. A Scene recall can
  put mutes back as the Scene stored them, so Pilot Tone sends its side
  again after every recall Console Bridge hears. Tested on an Avantis
  with firmware V2.02.
- New: each console keeps its own outputs, so switching Console Bridge
  between consoles keeps each one set up. Start is refused, saying why,
  until the outputs are set up for the console Console Bridge is set to,
  so nothing is sent to the wrong desk.
- New: Check level, under the audio input: the chosen input on the level
  meter for 10 seconds, so you can see the pilot tone is arriving before
  you press Start. Armed with no tone, Pilot Tone fails over at once.
- New: the Legal folder now holds Third-Party Notices.txt, the
  licences of the open-source software inside Pilot Tone Trigger. On
  the Mac it's in the installer's Legal folder; on Windows, in the
  Legal folder where Pilot Tone Trigger is installed.
- New: in Bitfocus Companion, Pilot Tone's key can close its window as
  well as open it: a Window toggle, with a Window open state to light
  the key. It needs the dylanmaudio Companion module 1.2.1 or later,
  in Companion's store from 16 Dec.
- Changed: Direct TCP and Existing MIDI Port are still here for setups
  that already use them, with Move to Console Bridge beside them.
  Version 1.3.0 said they would be removed in this version; they will
  be removed in a later one instead.
- Changed: with Signal Integrity set to Also fail over and Failback set
  to Latch until Reset, a Signal Integrity failover now latches, as a
  dropout does: the console stays on backup when the tone's purity
  recovers, until you press Reset. Reset, and a switch to Automatic,
  keep the backup while the tone still fails Signal Integrity. Nothing
  changes with Signal Integrity off or set to Warn only (the default),
  or in Automatic.
- Fixed: a setting saved at the moment the computer lost power or
  Pilot Tone closed, or saved from Companion and the window at
  once, could damage the settings file, and the next launch then
  started from the default settings. Settings are now saved whole
  or not at all.
- Fixed: when Pilot Tone stopped watching the tone (the audio input
  couldn't be reopened, or macOS audio got stuck), or the tone
  generator couldn't play, only the open window said so. The
  menu-bar icon now pulses amber, Companion's Not reaching key is set,
  and Companion's tone key goes off while the tone isn't playing.
- Fixed: Stop now sends nothing to the console, as it should. A
  failover or Signal OK that was still waiting for Console Bridge or the
  console when you pressed Stop, or when the trial ended, could be sent
  if the connection came back within 10 seconds. It is now dropped.
- Fixed: with Signal Integrity set to fail over, a tone that went bad
  and then dropped out sent the failover a second time. On a console
  whose Action toggles, the second one could switch it back to primary
  with the tone gone. The failover is now sent once, and Signal OK
  follows when the tone comes back.
- Fixed: after you used Flip to go back to primary during a dropout,
  Pilot Tone sent Signal OK again when the tone returned. On a console
  whose Action toggles, that could switch it back to backup. On the
  dLive and the DiGiCo SD, Pilot Tone now never sends a side the
  console already has.
- Fixed: choosing Latch until Reset during a dropout didn't hold the
  backup: when the tone came back, Pilot Tone still sent Signal OK and
  the console failed back by itself. Choosing Latch while on backup now
  holds it there until you press Reset.
- Fixed: if the connection to Console Bridge dropped partway through
  sending a side and the tone then changed, Pilot Tone kept a red "not
  delivered" tile for the earlier side after the new one reached the
  console, and Send now would have put the console back on it. The tile
  now clears once the newest side has landed.
- Fixed: an audio device switched on after Pilot Tone opened (Dante
  Virtual Soundcard, say, started after Pilot Tone opened at login)
  couldn't be used until Pilot Tone was quit and reopened: Start said
  it was not found, though Rescan listed it. Start now looks for the
  device afresh and tries again. While the tone generator is playing,
  Start says to stop the tone first, since looking again would cut it.
- Fixed: if the licence server had a fault while you activated,
  Pilot Tone could say the key was invalid. It now says there's no
  connection, so you know to try again later.
- Fixed: a Companion button with Run set to On, pressed while Pilot
  Tone was already running, stopped it and started it again. A latched
  failover lost its latch while the console could still be on backup.
  On now does nothing when Pilot Tone is already running. Toggle and
  Off are unchanged.
- Fixed on Windows, and on macOS 11 and 12: after Pilot Tone was moved
  or installed again in another folder, Start at login still showed On,
  but nothing started when you signed in. Pilot Tone now points Start at
  login at itself when it opens. If Start at login is off, it stays off.
- Fixed: if the computer was busy as Pilot Tone opened (at login, with
  several apps starting, for example), a licensed Pilot Tone could open
  on the 20-minute trial, and activating the key again then used
  another seat. It now stays licensed, and if it can't identify the
  computer, Activate asks you to reopen Pilot Tone instead.
- Fixed on the Mac: with another app in full screen, or the menu bar set to
  hide, Pilot Tone Trigger's window could open a little too tall, with
  its top off the top of the screen. It now always leaves room for
  the menu bar.
- Fixed: on a screen too short to show all of Pilot Tone Trigger's window,
  the window reopened where it was last scrolled to, so a control
  could sit half hidden under the coloured title bar at the top. It
  now opens at the top every time.
- Fixed: Start/Stop changed only once Pilot Tone had finished stopping,
  so a Stop that had worked could still look running, and a second
  click a moment later started Pilot Tone again. The button now shows
  Stopping… or Starting… the moment you click it, and takes no other
  click for a second after.
- Fixed: two weeks after activation, the licence badge turned to an
  amber "Licensed · offline" and stayed that way, though nothing was
  wrong. It now stays "Licensed". Pilot Tone still checks the licence
  only when you activate it.
- Fixed: a threshold set from Companion while Pilot Tone's window was
  open didn't show there until the window was opened again, so moving
  the slider next started from the old value. It now shows straight
  away.
- The licence panel now shows the date a key ends, if it has one.
  A key that ends while Pilot Tone is open keeps working until you
  quit, so a show is never stopped by a date passing.
- The footer's store link now reads "More audio utilities", since the
  dylanmaudio apps work with more consoles than the dLive.
- Fixed: Deactivate without an internet connection removed the
  licence from this computer but didn't free its seat, so the key
  could read as full on the next computer. Deactivating a licence
  that's still valid now needs the internet, and says so; until
  then the licence stays on Pilot Tone. A licence that has ended still
  deactivates offline, back to the 20-minute trial.
- Activate and Deactivate now wait until Pilot Tone is stopped, as
  Check for updates does: they need the internet, and Pilot Tone never
  goes online while it's running. After you deactivate, Pilot Tone runs
  on the 20-minute trial for the rest of that session.
- The title bar and the app's icon are teal, and so are its buttons,
  tabs and sliders, and the header of the installer's window, while the
  level meter stays blue. Each dylanmaudio app now has its own colour,
  so you can tell at a glance which one you're in. The colours that
  show status are as before.
- Changed: Activate and Deactivate now go to licence.dylanmaudio.com,
  dylanmaudio's own licence service, instead of straight to Lemon
  Squeezy. Your key works as before, and a computer that's already
  activated isn't affected. If your network lets only listed sites
  through, allow licence.dylanmaudio.com for activating.
- Fixed: Buy opened the store with the free trial selected. It now
  opens it with the licence selected.
- Changed: Activate and Deactivate now name the app and its version when
  they contact the licence service.
- Fixed: if something on your network blocked the licence server,
  Activate said the key was invalid, and Deactivate took the licence off
  this computer while its seat stayed in use. Both now say there's no
  connection, and the licence stays until Deactivate reaches the server.

v1.3.0
- New: Pilot Tone Trigger for Windows 10 and 11 (64-bit), in the system
  tray, with MIDI Bridge for Windows (1.4.5 or later). Your licence's two
  activations can be on a Mac or a PC.
- New: Pilot Tone Trigger now reaches your console through MIDI Bridge
  (1.4.5 or later), which is free and holds the one connection to the
  console for all your dylanmaudio apps. The Connection section is a
  single line saying whether the console is reached, with Open MIDI
  Bridge (or Get MIDI Bridge, if it isn't installed). The console's IP
  address and base MIDI channel are set once, in MIDI Bridge.
- New: a failover that can't reach the console straight away, because
  MIDI Bridge or the console is briefly away, is sent as soon as the
  connection is back, if that is within 10 seconds.
- New: after 10 seconds it is held, not sent. The tile reads "Failover
  not delivered" and the Primary / Backup bar becomes Send failover
  now, so you decide whether the console should still switch. Nothing
  is sent later on its own. Signal OK works the same way.
- New: after an outage, a side the console already has is not sent
  again, so an Action set to toggle can't be switched back by mistake.
  If the tone drops and returns while MIDI Bridge restarts, nothing is
  sent.
- New: while running and not reaching the console, the status tile is
  red with the reason, and the menu bar icon pulses amber, the colour
  MIDI Bridge shows while it connects (a steady amber still means
  latched). On MIDI Bridge, Start doesn't wait for the console: it arms
  and watches the tone, and sends as soon as MIDI Bridge connects.
- Changed: Direct TCP and Existing MIDI Port still work in this
  version for setups that already use them, with a Move to MIDI Bridge
  button beside them. They will be removed in the next version. A setup
  already pointed at MIDI Bridge's MIDI port moves over by itself, and
  a new install starts on MIDI Bridge.
- The MIDI Output section now says what a dLive Action needs: it fires
  only on its exact value, so map two, one on value 0 (tone lost) and
  one on value 127 (tone back).

v1.2.6
- Fixed: after the Mac's audio system reset (an audio driver install,
  or sleep and wake), Pilot Tone Trigger could fail to find a Dante
  Virtual Soundcard, or another device whose driver comes back a few
  seconds after the Mac's own, and kept retrying without ever finding
  it: the tone stayed off and the input dead until you pressed Rescan
  or relaunched. It now looks for the device again until it is back.
- Fixed: once the tone generator came back after an audio-system reset,
  the panel could go on saying "the pilot tone is NOT playing" until you
  pressed Start, Stop or Reset. The warning now clears as soon as the
  tone is playing again.
- Fixed: the built-in tone generator could drop out for a moment about
  once a second on some Macs — most often older Intel Macs — and again
  each time the panel opened or Rescan was pressed. Two background jobs
  (a once-a-second check for an audio-system reset, and listing your
  audio and MIDI devices) briefly paused the app's audio; both now run
  without that pause. On those Macs the same pause could also interrupt
  the audio input while armed. The tone also plays with a larger audio
  buffer, and the session log records any gaps the Mac reports.

v1.2.0
- Now runs on macOS 11 Big Sur or later, as the store page has always
  said. Earlier versions needed macOS 13.3 or later — on macOS 11 to
  13.2 the app failed to open, with no message.
- Fixed: on macOS 15 Sequoia, Pilot Tone Trigger could fail to reach the
  console over Direct TCP ("No route to host") without ever asking for
  Local Network permission, because macOS was mistaking it for another
  dylanmaudio app. Each app now has its own identity, so macOS asks
  once: click Allow (if the first Run gives up while the question is on
  screen, press Run again). If the connection is still blocked, the
  message now says where to switch it on: System Settings → Privacy &
  Security → Local Network.
- Fixed: when sending through MIDI Bridge, a failover that came more
  than two minutes after pressing Start could fail to reach the console,
  with "Send failed" in the status panel. MIDI Bridge closes a
  connection that has been quiet for two minutes, and Pilot Tone Trigger
  did not reconnect. It now reconnects by itself and the failover goes
  out as normal. Direct TCP and plain MIDI ports were not affected.
- Fixed: when the Mac's audio system resets — installing an audio driver
  does this (Time Code Tool's installer is one), and so can waking from
  sleep — the input could stop for good, so a real dropout after that
  would have gone unseen; Start could fail every time with "Internal
  PortAudio error [PaErrorCode -9986]" until you quit and reopened the
  app; and a playing tone could stop, refuse to restart, or carry on
  from a different device. The app now notices a reset within about 2
  seconds and reopens the input and the tone on the devices you chose,
  keeping the Latch as it was and sending nothing to the console. A
  silent input right after a reset is retried every second, and a tone
  that stops for any other reason is reopened within 3 seconds. If
  macOS's own audio system stays stuck — seen only when forcing many
  resets in a row — the panel turns red with "macOS audio stuck — quit
  and reopen" instead of the app freezing on "Starting…".
- Failures now show. If an Action or Scene fails to send while running,
  the status panel turns red — "Not reaching the console", with the
  reason — and stays red until a send gets through; if the audio input
  stops and can't be reopened, it turns red with "Not monitoring the
  tone". Before, a "Send failed" message was overwritten by the next
  level update a fraction of a second later, so a failover that never
  reached the console could look fine. Errors that need you stay until
  you deal with them; messages about something the app has already
  handled show for a few seconds and clear. The green "Connected" from
  Test Connection is cleared when you press Start, and a status message
  too long for the panel shows in full when you hover over it.
- New: the panel shows which side the console is on — "On Primary (A)"
  in blue or "On Backup (B)" in red, in the bar under Start — going by
  the last Action or Scene that actually reached the console, so a
  manual Flip, a Signal Integrity failover or a failed send all show as
  they really are. Right after Start it reads "not switched since
  Start", since Start sends nothing. When the app is latched and the
  tone is back, the bar turns amber and becomes "Reset to Primary", and
  Reset works on the first click.
- New: Flip A/B — a button at the top of the panel that switches to the
  other side right now, whatever either check currently thinks, any time
  the app is running. It goes by the side the console was last switched
  to, and after a Flip to B the panel says "Held on Backup".
- New: Signal Integrity — beyond checking the tone is present at the
  right level, the app can now check it's actually clean (not corrupted
  by clicks, dropouts, noise or a garbled signal). Off by default; the
  Purity Threshold, Hold and Retrigger sliders start at conservative
  values meant to be tuned to your own signal chain, not treated as
  correct out of the box. Choose "Warn only" to just be told about it,
  or "Also fail over" to switch to backup the same as a real dropout.
  Signal Degraded has its own colour, purple, in the status panel and on
  the menu bar icon.
- New, off by default: "Don't fail over for a Mac audio reset", under
  Failback. A Mac audio reset — an audio driver install, or sleep/wake —
  silences the input for a moment, which reads as a dropout. With this
  on, a dropout is held only when macOS itself reports that its audio
  system has just restarted; any other dropout fails over exactly as
  before, with no delay. The hold ends the moment the tone returns
  (nothing is sent), fails over as soon as the audio is back without the
  tone, and never lasts more than 5 seconds. Every dropout near a reset
  is logged with the timing, whether or not the option is on.
- Tone generator: a new Output Channel field sends the tone to one
  channel of a multi-channel output device, instead of always the first.
  Start / Stop Tone also sits beside Flip A/B at the top of the panel,
  and both buttons always show what the tone is doing. Changing the
  tone's output device or channel while it plays moves it straight away,
  and a tone output device that isn't found gets the same "is it
  connected? Use Rescan" wording as the input.
- Fixed: the Audio Input and Tone Generator channels could not be set
  above 64, so channels on a larger interface (Dante, MADI) were out of
  reach. Both Channel boxes now go up to the last channel of the device
  each one is set to — a channel you saved earlier for a bigger
  interface is left alone, not quietly reduced, so it is still there
  when you plug that interface back in — and if you pick one the device
  hasn't got, the message says so plainly.
- New: Options — Start at login, Show in Dock and Check for updates live
  together behind one disclosure at the bottom of the panel. Show in
  Dock puts Pilot Tone Trigger in the Dock and in Cmd-Tab for easier
  switching; it is off by default. Check for updates tells you whether a
  newer version is on the store, with a link to get it. It only checks
  when you press it, never on its own and never while Pilot Tone Trigger
  is running, and it sends nothing about you or your Mac.
- The Quick Reference guide is now installed with the app, so the
  footer's Quick Reference link opens it even with no internet — and it
  always matches the version you are running. The app's title and
  version stay in view while you scroll, and the panel sizes itself to
  the screen it is on instead of clipping its footer on shorter
  displays.
- On macOS 11 and 12, the panel now shows all its colours — the Signal
  Lost, Latched and Degraded status colours, the trial banner and the
  blue accents were missing there, because those Macs' web engine didn't
  understand how they were written — and the first click after opening
  the panel works: before, it only brought the app forward, and a
  right-click showed a bare "Reload" menu. Nothing changes on macOS 13
  or later.
- Export log now saves a diagnostics zip to your Desktop and shows it in
  Finder — this session's log, the previous session's, and your settings
  (licence details removed) — so one attachment covers a bug report. The
  session log itself now records your settings and where the app is
  running from at launch (a copy still running from the DMG is called
  out, since settings don't stick there), the audio and MIDI devices
  present and any change to that list, each setting you change, every
  Start with the settings in force and every Stop with why and a tally
  of sends, every failover and signal-OK actually sent to the console
  (and any that failed), the latch engaging and each Reset and Flip, a
  Start or console connection that fails and why, your licence or trial
  state, and a final line when you quit.
- Fixed: a damaged settings file was silently replaced with the defaults
  on the next save. It is now set aside under a dated name, the log says
  so, and the app runs on defaults until you set things again.
- Smaller fixes: moving the Threshold slider no longer sends its value
  to the Failback control as well; pressing Start while already running
  restarts cleanly instead of leaving the first run's audio stream and
  console connection alive underneath the new one; if the device or MIDI
  port list can't be read, the dropdown says "Couldn't list devices —
  Rescan" and keeps your saved choice; and the Signal Lost caption says
  "console on backup" rather than "failover CC sent" — while latched, a
  further dropout sends nothing.

v1.0.5
- Tidier popover: the Bitfocus Companion settings and the on-screen hints now
  sit behind disclosures, closed by default (a green dot on the Companion
  header shows when Companion is connected); the trademark notice at the
  bottom has gone — it's in the Quick Reference and the licence. Companion
  can now also bring the app's window forward.
- New: this app can now be controlled from Bitfocus Companion — Run,
  Failback mode, Reset, and the tone generator all show up as Companion
  buttons, with the app's own state reflected back on them. On by
  default; two new switches in the app let you turn Companion control
  off or lock the show-critical ones.

v1.0.4
- Improved: the app now opens just the one input channel you chose, with
  a large audio buffer, and never changes the interface's sample rate —
  so it costs the show's audio interface as little as a second app can.
  The channel, rate and buffer are written to the session log when the
  input opens.
- Clearer message when the chosen channel doesn't exist on the device,
  instead of a cryptic driver error.
- New: every session now writes a log, and a new Export log button in
  the footer saves a copy to your Desktop — so if something goes wrong at a
  show, there is evidence to send, without instructions.
- New installs default to CC 85 for both messages — Pilot Tone Trigger's
  own number in the dylanmaudio suite, so it never shares a control
  number with show automation. Existing settings are not changed.
  Program the console's Actions for CC 85 value 127 (tone present) and
  value 0 (tone lost).

v1.0.3
- Pilot Tone Trigger now installs into a "dylanmaudio" folder inside Applications,
  alongside the other dylanmaudio apps, instead of sitting loose in
  Applications. Updating moves your existing copy for you.
- The download is now an installer you double-click, rather than a disk
  image you drag from.

v1.0.2
- New: a footer link to the app's Quick Reference guide, so the guide is
  always a click away instead of only being on the disk image.
- New: send feedback from inside the app — a short message straight to
  me, no email client or web form needed.
- New: a link to the other dLive utilities.
- Fixed: a stray highlight box that appeared around the first section
  heading when the window opened.

v1.0.1
- When used with MIDI Bridge, this app now identifies itself by name
  in the bridge's MIDI Monitor instead of appearing as a generic DAW
  connection.

v1.0.0 - Initial Release

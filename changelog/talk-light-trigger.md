# Changelog — Talk Light Trigger (dLive)

Customer-facing version history. Mirrors the Changelog section on the
Lemon Squeezy product page — keep the two in sync (entries below are
written to be copy/pasted there verbatim, minus this header).

One entry per PUBLIC release. The top entry is the release being
prepared: until it ships, keep adding to it and keep its version in step
with setup.py — the build prints it on the Quick Reference cover (first
six bullets, so the most important go first) and in every build's
changelog PDF. Notes on builds that never ship go in BUILD-HISTORY.md.

Note: the public launch was v1.0.7 (16 September 2026), updated to
v1.0.8 the same week. Everything from v1.0.0 to v1.0.6 was internal —
those entries are kept below as the history of what launched.

v1.4.0
- Changed: MIDI Bridge is now called Console Bridge (formerly MIDI
  Bridge), and Talk Light says so wherever it names it.
- Changed: Send feedback is refused while Talk Light Trigger is armed, as
  Check for updates is. Its box says it's sent through Web3Forms.
- New: Talk Light Trigger works with the Allen & Heath SQ, through
  Console Bridge 1.5.0 or later. On an SQ it flashes the console's light
  bar while you talk, between your own light bar level and the far end:
  dark if your light bar is bright, full if it's dim. When talk ends,
  the light bar goes back to where you had it, set by the light bar
  brightness on the console. There are no Scenes to set up: the SQ's
  scenes don't store its lighting. Tested on an SQ-5 with firmware
  1.6.3; keep the Flash Rate at 5 Hz or below there.
- New: Talk Light Trigger works with the Behringer Wing, through Console
  Bridge 1.5.0 or later. While you talk, the Wing's colour LEDs and
  strip displays flash, and its screens and keys brighten in time with
  them, so the page you're mixing on stays readable and no lit key goes
  dark. When talk ends, every light goes back to how you had it. An
  external lamp on the Wing can flash too, if you choose.
- New: Talk Light Trigger works with the DiGiCo SD and Quantum, through
  Console Bridge 1.5.0 or later. Build three macros on the desk that set
  the surface's brightness: bright for the flash, dim, and your show
  level. Choose them by name in Talk Light: while you talk it fires
  bright and dim in turn, and it ends on your show level. Start checks
  the desk's macro list first, and won't arm if a chosen macro has moved
  or been renamed.
- New: Talk Light Trigger works with the Allen & Heath Avantis, through
  Console Bridge 1.5.0 or later. As on the dLive, save two Scenes with
  different surface lighting, each with its Recall Filter restricted to
  Surface Illumination only, and choose them in Talk Light: while you
  talk it recalls them in turn, and it ends on the quiet one. A
  SoftKey's Custom MIDI can cancel the flash, as on the dLive. Tested on
  an Avantis with firmware V2.02.
- New: Test Flash, beside the lights settings: one flash and back, so
  you can see on the console what Talk Light will do before you arm it. It
  works while Talk Light is stopped; while it runs, Test Flash is
  greyed out, with a line saying to stop Talk Light first.
- New: if Console Bridge is set to a console Talk Light can't light yet,
  Start says so and doesn't arm, so nothing is sent to the wrong desk.
- New: a key on an SQ or a Wing, or a macro on a DiGiCo SD or Quantum,
  can cancel the flash, as a SoftKey's Custom MIDI does on the dLive. On
  an SQ, set a SoftKey to send a MIDI note and enter its number in the
  Cancel section. On a Wing, set one of its user keys to MIDI CC (Push)
  or MIDI Note (Push) and choose it from the list: no MIDI cabling,
  Console Bridge hears it over the network. On an SD or a Quantum, build
  a macro for Cancel and choose it by name from the desk's list; Start
  checks it's still there under that name. Talk Light remembers the
  choice for each console.
- New: a Wing scene stores what its user keys do, so recalling one can
  leave the Cancel key sending nothing. Talk Light checks: Start won't
  arm with the key off, and while armed it says so in red. To keep the
  key through every recall, leave CC (the Custom Controls, or just their
  USER layers) out of your scenes' scope, or make CC a global safe.
- New: Check level, under the audio input: the chosen input on the level
  meter for 10 seconds, so you can see the talkback is reaching Talk
  Light before you press Start.
- New: the Legal folder now holds Third-Party Notices.txt, the
  licences of the open-source software inside Talk Light Trigger. On
  the Mac it's in the installer's Legal folder; on Windows, in the
  Legal folder where Talk Light Trigger is installed.
- New: in Bitfocus Companion, Talk Light's key can close its window as
  well as open it: a Window toggle, with a Window open state to light
  the key. It needs the dylanmaudio Companion module 1.2.1 or later,
  in Companion's store from 16 Dec.
- Changed: Direct TCP and Existing MIDI Port are still here for setups
  that already use them, with Move to Console Bridge beside them.
  Version 1.3.0 said they would be removed in this version; they will
  be removed in a later one instead.
- Fixed: after a Cancel, the flash now stays off for the whole cooldown,
  even if the talk pauses and starts again; before, new talk after a
  short pause could bring the flash back early.
- Fixed: a Cancel pressed just as Console Bridge's connection to Talk
  Light dropped for a moment could be missed. It now arrives once the
  connection is back.
- Fixed: quitting Talk Light Trigger while the talk light was lit could
  leave it lit on the console. The last "light off" is now always sent
  before the app closes.
- Fixed: logging out, restarting or shutting down the computer while
  the talk light was lit, or quitting Talk Light from the Dock or by an
  installer, could leave it lit on the console. The last "light off" is
  now sent however Talk Light closes, as it is on Quit.
- Fixed: a setting saved at the moment the computer lost power or
  Talk Light closed, or saved from Companion and the window at
  once, could damage the settings file, and the next launch then
  started from the default settings. Settings are now saved whole
  or not at all.
- Fixed: if Talk Light's audio input stopped and couldn't be
  reopened, only the open window said so. The menu-bar icon now
  pulses amber, and Companion's Not reaching key is set, so a Stream
  Deck shows Talk Light isn't following talkback.
- Fixed: after Stop, Talk Light no longer sends its Quiet Scene again
  each time the console or Console Bridge reconnects. On another show
  file or another console, that Scene number could be something else.
  While Talk Light is running, the Scene for the current state is still
  sent again when the connection comes back, so the lights are right.
  The Quiet Scene that Stop itself sends is sent if the connection comes
  back within 10 seconds, and dropped if not.
- Fixed: if the computer's audio system restarted at the wrong moment
  (an audio driver install, for example), Talk Light could stay showing
  as running while the lights no longer followed talkback, or Start,
  Stop or Quit could hang. Opening and closing the audio input now have
  a time limit. While the audio system is away, the lights go to Quiet
  at once and Talk Light waits for it to come back before it reopens
  the input. The input is reopened without holding up the panel, and if
  the audio system doesn't answer, the panel says to quit and reopen
  Talk Light.
- Fixed: after the computer's audio system restarted, an audio input
  that took a moment to come back (the built-in microphone can) could
  be reported as not found for good, even once it was back, until Talk
  Light was quit and reopened. Talk Light now looks for it afresh each
  time it tries again, every 2 seconds for the first minute after a
  restart, then every 10.
- Fixed: an audio device switched on after Talk Light opened (Dante
  Virtual Soundcard, say, started after Talk Light opened at login)
  couldn't be used until Talk Light was quit and reopened: Start said
  it was not found, though Rescan listed it, and choosing it again
  didn't help. Start and Check level now look for the device afresh
  first.
- Fixed: if the licence server had a fault while you activated,
  Talk Light could say the key was invalid. It now says there's no
  connection, so you know to try again later.
- Fixed: a Companion button with Run set to On, pressed while Talk
  Light was already running, stopped it and started it again. On now
  does nothing when Talk Light is already running. Toggle and Off are
  unchanged.
- Fixed on Windows, and on macOS 11 and 12: after Talk Light was moved
  or installed again in another folder, Start at login still showed On,
  but nothing started when you signed in. Talk Light now points Start at
  login at itself when it opens. If Start at login is off, it stays off.
- Fixed: if the computer was busy as Talk Light opened (at login, with
  several apps starting, for example), a licensed Talk Light could open
  on the 20-minute trial, and activating the key again then used
  another seat. It now stays licensed, and if it can't identify the
  computer, Activate asks you to reopen Talk Light instead.
- Fixed on the Mac: with another app in full screen, or the menu bar set to
  hide, Talk Light Trigger's window could open a little too tall, with
  its top off the top of the screen. It now always leaves room for
  the menu bar.
- Fixed: on a screen too short to show all of Talk Light Trigger's window,
  the window reopened where it was last scrolled to, so a control
  could sit half hidden under the coloured title bar at the top. It
  now opens at the top every time.
- Fixed: Start/Stop changed only once Talk Light had finished stopping,
  so a Stop that had worked could still look running, and a second
  click a moment later started Talk Light again. The button now shows
  Stopping… or Starting… the moment you click it, and takes no other
  click for a second after.
- Fixed: two weeks after activation, the licence badge turned to an
  amber "Licensed · offline" and stayed that way, though nothing was
  wrong. It now stays "Licensed". Talk Light still checks the licence
  only when you activate it.
- Fixed: Deactivate without an internet connection removed the
  licence from this computer but didn't free its seat, so the key
  could read as full on the next computer. Deactivating a licence
  that's still valid now needs the internet, and says so; until
  then the licence stays on Talk Light. A licence that has ended still
  deactivates offline, back to the 20-minute trial.
- Activate and Deactivate now wait until Talk Light is stopped, as
  Check for updates does: they need the internet, and Talk Light never
  goes online while it's running. After you deactivate, Talk Light runs
  on the 20-minute trial for the rest of that session.
- The licence panel now shows the date a key ends, if it has one.
  A key that ends while Talk Light is open keeps working until you
  quit, so a show is never stopped by a date passing.
- The footer's store link now reads "More audio utilities", since the
  dylanmaudio apps work with more consoles than the dLive.
- Talk Light's colour is a soft yellow: the app's icon and its buttons,
  tabs and sliders are yellow, while the level meter stays blue. Its
  title bar, and the header of the installer's window, run from the
  yellow to dark grey. Each dylanmaudio app now has its own colour, so
  you can tell at a glance which one you're in. The colours that show
  status are as before.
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
- New: Talk Light Trigger for Windows 10 and 11 (64-bit), in the system
  tray, with MIDI Bridge for Windows (1.4.5 or later). Your licence's two
  activations can be on a Mac or a PC.
- New: Talk Light Trigger now reaches your console through MIDI Bridge
  (1.4.5 or later), which is free and holds the one connection to the
  console for all your dylanmaudio apps. The Connection section is a
  single line saying whether the console is reached, with Open MIDI
  Bridge (or Get MIDI Bridge, if it isn't installed). The console's IP
  address and base MIDI channel are set once, in MIDI Bridge.
- New: the Cancel SoftKey works through MIDI Bridge. Until now it
  needed Direct TCP or another MIDI port. The Custom MIDI string the
  panel shows follows the base MIDI channel set in MIDI Bridge.
- New: if MIDI Bridge or the console goes away while Talk Light is
  running, the status tile turns red and says which, and the menu bar
  icon pulses amber, the colour MIDI Bridge shows while it connects.
  When the connection is back, the Scene for the current state is sent
  again, so the lights are right.
- New: on MIDI Bridge, Start doesn't wait for the console. It arms and
  listens, says in red that the console can't be reached yet, and the
  lights follow as soon as MIDI Bridge connects.
- Changed: Direct TCP and Existing MIDI Port still work in this
  version for setups that already use them, with a Move to MIDI Bridge
  button beside them. They will be removed in the next version. A setup
  already pointed at MIDI Bridge's MIDI port moves over by itself, and
  a new install starts on MIDI Bridge.

v1.2.1
- Fixed: on some Macs, most often older Intel Macs, opening the panel or
  pressing Rescan could interrupt the audio input for a moment, because
  listing your audio and MIDI devices briefly paused the app. It now
  lists them without that pause.
- Fixed: with the MIDI Port set to dLive Bridge (MIDI Bridge) and the
  Cancel SoftKey ticked, Start showed "Cancel SoftKey is on but this
  connection can't receive MIDI" for the whole run, which read as an
  error. The SoftKey can't be heard through MIDI Bridge, so the option
  is now greyed out there, with the reason beside it: it needs Direct
  TCP or another MIDI port. The Cancel flash button works on every
  connection.

v1.2.0
- Now runs on macOS 11 Big Sur or later, as the store page has always
  said. Earlier versions needed macOS 13.3 or later — on macOS 11 to
  13.2 the app failed to open, with no message.
- New: the lights now flash. While talkback is active the app alternates
  the Quiet and Talkback Scenes at a Flash Rate you set, instead of
  holding on the Talkback Scene. Flash Hold keeps them flashing for a
  set time after talkback stops (3 seconds by default; 0 is Off, to
  follow the microphone exactly), so a short pause doesn't cut them off,
  and talking again inside the hold just keeps the flash going.
- New: cancel the flash. The Cancel flash button under Start/Stop — or a
  console SoftKey assigned to Custom MIDI — turns the lights dark at
  once; flashing resumes on its own after a cooldown you set if talkback
  is still going. The Cancel SoftKey section shows the exact text to
  type into the console's Custom MIDI page, in large type, and updates
  it as you change the CC number or the base MIDI channel. The SoftKey
  needs Direct TCP or an Existing MIDI Port that can receive — it can't
  be received through a MIDI Bridge lane; the button works everywhere.
- Fixed: when sending through MIDI Bridge, the lights could stop
  responding after a couple of minutes without talkback, with "Send
  failed" in the status panel, until you pressed Stop and Start. MIDI
  Bridge closes a connection that has been quiet for two minutes, and
  Talk Light Trigger did not reconnect. It now reconnects by itself and
  the Scene goes out as normal.
- Fixed: when the Mac's audio system resets — installing an audio driver
  does this (Time Code Tool's installer is one), and so can waking from
  sleep — Start could fail every time with "Internal PortAudio error
  [PaErrorCode -9986]" until you quit and reopened the app, and an input
  that was already running could stop for good: the level froze where it
  was and, if talkback was on, the lights kept flashing until you
  pressed Stop. The app now refreshes its device list and opens your
  input as normal, and notices a stopped input within 3 seconds: it sets
  the lights to the Quiet Scene, reopens the input and carries on
  listening, and the status panel says what happened.
- Fixed: the Audio Input channel could not be set above 64, so channels
  on a larger interface (Dante, MADI) were out of reach. The Channel box
  now goes up to the last channel of the device you have selected — a
  channel you saved earlier for a bigger interface is left alone, not
  quietly reduced, so it is still there when you plug that interface
  back in — and if you pick one the device hasn't got, the message says
  so plainly.
- If Scenes stop reaching the console while the app is running, the
  status panel now turns red and says why, and stays that way until a
  Scene gets through — before, the message vanished almost at once and
  the panel carried on looking normal. Warnings and errors now stay
  until you press Start or Stop, and the green "Connected" from Test
  Connection is cleared when you press Start, so it can't be mistaken
  for a live status.
- New: Options — Start at login, Show in Dock and Check for updates live
  together behind one disclosure at the bottom of the panel. Show in
  Dock puts Talk Light Trigger in the Dock and in Cmd-Tab for easier
  switching; it is off by default. Check for updates tells you whether a
  newer version is on the store, with a link to get it. It only checks
  when you press it, never on its own and never while Talk Light Trigger
  is running, and it sends nothing about you or your Mac.
- The Quick Reference guide is now installed with the app, so the
  footer's Quick Reference link opens it even with no internet — and it
  always matches the version you are running. The app's title and
  version stay in view while you scroll, and the panel sizes itself to
  the screen it is on instead of clipping its footer on shorter
  displays.
- On macOS 11 and 12, the panel now shows all its colours — the red "Not
  reaching the console" status, the trial banner and the blue accents
  were missing there, because those Macs' web engine didn't understand
  how they were written — and the first click after opening the panel
  works: before, it only brought the app forward, and a right-click
  showed a bare "Reload" menu. Nothing changes on macOS 13 or later.
- Export log now saves a diagnostics zip to your Desktop and shows it in
  Finder — this session's log, the previous session's, and your settings
  (licence details removed) — so one attachment covers a bug report. The
  session log itself now records your settings and where the app is
  running from at launch (a copy still running from the DMG is called
  out, since settings don't stick there), the audio and MIDI devices
  present and any change to that list, each setting you change, every
  Start with the settings and connection in force and every Stop with
  why and how many Scenes were sent and failed, any Scene that fails to
  send and when sending recovers, each Cancel SoftKey press, a Start or
  console connection that fails and why, a MIDI port that has gone
  missing, your licence or trial state, and a final line when you quit.
- Fixed: a damaged settings file was silently replaced with the defaults
  on the next save. It is now set aside under a dated name, the log says
  so, and the app runs on defaults until you set things again.
- Smaller fixes: pressing Start while already running now restarts
  cleanly instead of leaving the first run's audio stream and console
  connection alive underneath the new one; a Start or Stop that fails
  outright no longer leaves the button stuck on "Starting…"; and if the
  device or MIDI port list can't be read, the dropdown says "Couldn't
  list devices — Rescan" and keeps your saved choice instead of going
  empty.

v1.0.8
- Fixed: on macOS 15 Sequoia, Talk Light Trigger could fail to reach the
  console over Direct TCP ("No route to host") without ever asking for
  Local Network permission, because macOS was mistaking it for another
  dylanmaudio app. Each app now has its own identity, so macOS asks once:
  click Allow (if the first Run gives up while the question is on screen,
  press Run again). If the connection is still blocked, the message now
  says where to switch it on: System Settings → Privacy & Security →
  Local Network.

v1.0.7
- Tidier popover: the Bitfocus Companion settings and the on-screen hints now
  sit behind disclosures, closed by default (a green dot on the Companion
  header shows when Companion is connected); the trademark notice at the
  bottom has gone — it's in the Quick Reference and the licence. Companion
  can now also bring the app's window forward.
- New: Talk Light Trigger can now be controlled from Bitfocus Companion —
  Run and Threshold, plus a status feed for buttons/variables. Off by
  default is "on": Companion control is allowed out of the box (this Mac
  only); a new "Lock show-critical controls" switch refuses Stop and
  other critical presses from Companion when you want it. Both switches
  live in the popover, next to Start at login.

v1.0.5
- Improved: the app now opens just the one input channel you chose, with
  a large audio buffer, and never changes the interface's sample rate —
  so it costs the show's audio interface as little as a second app can.
  The channel, rate and buffer are written to the session log when the
  input opens.
- Clearer message when the chosen channel doesn't exist on the device,
  instead of a cryptic driver error.
- Fixed: if the audio input fails to open, the console connection is
  closed again instead of being left open behind the error.
- New: every session now writes a log, and a new Export log button in
  the footer saves a copy to your Desktop — so if something goes wrong at a
  show, there is evidence to send, without instructions.
- Quick Reference and README now document an optional console-side
  setup — a SoftKey sending a positive talk-state message over the
  network — for reference. Talk Light Trigger still detects talk state
  from the audio input by default; nothing changes unless you wire this
  up yourself.

v1.0.4
- Talk Light Trigger now installs into a "dylanmaudio" folder inside Applications,
  alongside the other dylanmaudio apps, instead of sitting loose in
  Applications. Updating moves your existing copy for you.
- The download is now an installer you double-click, rather than a disk
  image you drag from.

v1.0.3
- New: a footer link to the app's Quick Reference guide, so the guide is
  always a click away instead of only being on the disk image.
- New: send feedback from inside the app — a short message straight to
  me, no email client or web form needed.
- New: a link to the other dLive utilities.
- Fixed: a stray highlight box that appeared around the first section
  heading when the window opened.

v1.0.2
- When used with MIDI Bridge, this app now identifies itself by name
  in the bridge's MIDI Monitor instead of appearing as a generic DAW
  connection.

v1.0.1 - First build (internal — the public launch was v1.0.7)

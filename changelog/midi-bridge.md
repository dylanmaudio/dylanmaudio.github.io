# Changelog — MIDI Bridge (dLive)

Customer-facing version history. Mirrors the Changelog section on the
Lemon Squeezy product page — keep the two in sync (entries below are
written to be copy/pasted there verbatim, minus this header).

One entry per PUBLIC release. The top entry is the release being
prepared: until it ships, keep adding to it and keep its version in step
with setup.py — the build prints it on the Quick Reference cover (first
six bullets, so the most important go first) and in every build's
changelog PDF. Notes on builds that never ship go in BUILD-HISTORY.md.

After a build, and until the next bump, new changes go in a "Not yet
in a build" list above the top entry, so the entry stays what that
build carries: every reader of this file starts at the first version
heading. The bump moves them into the entry, and the light-blue line
replaces the cyan one.

v1.5.0
- New on a dLive, on the Mac: Console Bridge reads the console's scene
  names and MIDI Actions from the MixRack each time it connects, so no
  show file needs importing. The names appear in the panel's current
  scene and the Live Monitor, and Console Control gets both. After
  loading a different show on the desk, click Restart Bridge (or Stop,
  then Start) to read them again. Director can stay connected.
- New: the Allen & Heath SQ and SQ+, in the Console drop-down. Console
  Bridge controls its faders, mutes, scene recall, and sends from
  inputs to auxes and FX and from groups to matrices, and reads its
  channel names and colours, for the dylanmaudio apps; on an SQ-5, its
  stereo layout too. Tested on an SQ-5 (firmware 1.6.3) and an SQ5+
  (2.0.2).
- New: the Allen & Heath Avantis, in the Console drop-down. Console
  Bridge controls its faders (in dB), mutes, scene recall and sends,
  and reads and sets its names and colours. Talk Light flashes it
  through a lights-only Scene. Tested on firmware 2.02.
- New: the Allen & Heath Qu, the current range (not the Qu-16, Qu-24 or
  Qu-32), in the Console drop-down: faders, mutes, scene recall, sends
  to Mixes and FX, and the names of inputs and Mixes 1–10. Measured on
  two Qu desks; tested on a simulated Qu. Your DAW's MIDI goes to the
  Qu as it is, so a DAW session built for a dLive would drive the
  wrong things there.
- New: the Behringer WING, in the Console drop-down. Console Bridge
  controls its faders (in dB), mutes and scene recall over the
  network, and reads and sets its channel names and colours for the
  dylanmaudio apps. Talk Light flashes the WING's own surface lights,
  and a WING user key set to MIDI CC push or MIDI Note push can be
  Talk Light's Cancel, over the network. For Pilot Tone it switches
  the inserts on channels, buses, mains and matrices, and a channel
  between its main and alt source. Renaming a channel that takes its
  name from its input source is refused, with how to change that on
  the desk. If the WING restarts or loses power, the bridge reconnects
  by itself. Tested on a WING Compact with firmware 3.1. It takes OSC,
  not MIDI, so your DAW's MIDI isn't sent to it.
- New: the DiGiCo SD and Quantum, in the Console drop-down. Console
  Bridge controls its faders (in dB), mutes and sends from inputs to
  auxes, recalls a snapshot by the number the desk shows, fires its
  macros by name, and reads its channel names. The Connection section
  lists what to set under Setup > External Control on the desk. Talk
  Light flashes the desk's surface through three macros you build, and
  a macro pressed on the desk can be its Cancel; Pilot Tone fires a
  macro and recalls a snapshot. Tested on an SD11 and a Quantum 112,
  both with software 22.0.2242, and it controls every SD and Quantum.
  Like the WING, it takes OSC, not MIDI, so your DAW's MIDI isn't sent
  to it.
- New: the Waves eMotion LV1, in the Console drop-down: its faders (in
  dB), mutes, scene recall and names. Console Bridge finds its port on
  the network. Tested on an LV1 Classic, version 17. It takes its own
  remote protocol, not MIDI, so your DAW's MIDI isn't sent to it.
- Changed: MIDI Bridge is now Console Bridge: it talks to more
  consoles, and not only over MIDI. Your settings and Start at login
  carry over, and your MIDI ports keep their names, so your DAW
  sessions still find them. On a new install the ports are named
  Console Bridge and Console Bridge Return. On the Mac, its logs are
  now in ~/Library/Logs/dylanmaudio/Console Bridge/. Older ones stay
  in …/MIDI Bridge/, and Export log still takes your last session from
  before the update.
- Changed: on Windows too, MIDI Bridge is now Console Bridge, in the
  Setup, the Start menu, the system tray and the app. Installing
  it over MIDI Bridge 1.4.5 replaces it: the old Start menu entries and
  install folder go, and your settings, MIDI ports and Start at login
  carry over. Its logs are now in
  %LOCALAPPDATA%\dylanmaudio\Logs\Console Bridge. Older ones stay in
  the MIDI Bridge folder beside it, and Export log still takes your last
  session from before the update. On a new install, name the two
  loopMIDI ports Console Bridge and Console Bridge Return. If Windows
  Firewall asks about Console Bridge, allow it as you allowed MIDI
  Bridge; for a DiGiCo, the panel's button also clears the old entry.
  The first time it starts, Console Bridge opens its panel, as Windows
  may hide its new tray icon with the hidden icons.
- On Windows, using Talk Light Trigger or Pilot Tone Trigger? Update
  them to 1.4.0 too. Version 1.3.0 looks for the bridge under its old
  name, so while Console Bridge isn't running it says the bridge isn't
  installed and offers the download instead of its Open button.
- Changed: the MIDI Monitor is now the Live Monitor. The panel's
  button, the right-click menu, the window's title and the Quick
  Reference all use the new name.
- New: Allow Companion on other computers, in the Bitfocus Companion
  section. Companion on another computer, such as a Raspberry Pi
  running CompanionPi or a second Mac or PC, can now use Console Bridge
  on this one: in the dylanmaudio module, set the bridge address to this
  computer's address shown there and paste the token (Show, Copy). It's
  off unless you turn it on, it changes only while the bridge is
  stopped, and the token never goes into a log. On Windows, if the
  section says Windows Firewall may block other computers, click Allow
  on private networks. Use it on a network you trust: the connection
  isn't encrypted, as the console's own isn't. The module's help still
  says to leave the token empty until its next release.
- New: the Connection section shows the settings your console needs,
  and each console keeps its own, so switching back restores them. A
  console that can be found on the network has a Find button beside
  its address.
- New: Export log also saves the MIDI log, Console Bridge's record of
  every message it sent and received, as a second zip beside the
  diagnostics zip, with "wire log" in its name and the same date and
  time. Send both if something goes wrong at a show. The MIDI log is
  still off unless you turn on midi_log in the config file, and the
  diagnostics zip says how.
- New: the console's current scene, under the status tile: "Scene 12:
  Verse", with the scene's name wherever Console Bridge has it. A
  console that says its scene when the bridge connects shows it
  straight away; a dLive shows it from the first scene recalled after
  the bridge connects. It's hidden while the bridge isn't connected.
  Scene recalls in the Live Monitor and under MIDI ACTIVITY name the
  scene too: "Scene 12 recall: Verse".
- If you've been driving a Qu with Console Bridge set to the SQ,
  choose the Qu now. With the SQ chosen, the bridge now says when the
  desk is a Qu. Scene markers made while the bridge was set to the SQ
  still recall on the Qu.
- Companion: the dylanmaudio module in Companion's store drives these
  consoles from its version 1.2.1 (16 Dec), as well as the dLive: an
  Allen & Heath Avantis, SQ or Qu, a Behringer WING, a DiGiCo SD or
  Quantum, or a Waves LV1. Update the module in Companion. If you
  loaded a module by hand for one of these consoles (1.1.94 or later),
  you can now take the store's update. The store's earlier module
  (1.1.2) drives a dLive only, and says so.
- On Windows: the first time Console Bridge connects to a DiGiCo SD
  or Quantum, or to a Waves LV1, Windows asks whether to let it use the
  network:
  choose Allow. Windows blocks it until it's allowed, so cancelling,
  closing or missing the question leaves it blocked. For a DiGiCo, Console
  Bridge then offers a button that allows it; for an LV1, the Quick
  Reference says where to allow it.
- On an Avantis: the desk can't be asked for a fader or a mute, so
  Console Bridge knows one once it changes, and after a scene recall
  shows them as not known until they move. Names and colours are read
  when the bridge connects, so a rename at the desk shows the next
  time it does. The Avantis takes four MIDI connections at a time, and
  the bridge says so if it's a fifth.
- On a Qu: names are read again every 30 seconds, so a rename at the
  desk shows at the next read. A Mix set to Grp on the Qu takes a send
  level that hasn't been tried there, and Console Bridge can't yet
  tell which Mixes are set to Grp.
- On an LV1: Console Bridge also controls sends from inputs to the Mon
  and FX buses and from Talk Back to FX, level and on/off. The bridge
  hasn't yet sent these to a real LV1: the LV1 took the same messages
  from another app, and the bridge's own were tested against a
  simulated LV1. The LV1 can't be asked for a send, so the bridge
  knows one once it changes or an app sets it, and after a scene
  recall or a show load shows them as not known again. Each send's
  pre/post is left as it is.
- On an SQ+ (firmware 2.x): Console Bridge tells the dylanmaudio apps
  the desk has three matrices, as stereo, whatever it has, so Matrices
  4–6 can't be chosen in them yet.
- Changed: a setting outside its range (a base MIDI channel of 17, say)
  is now refused with the reason, instead of being changed quietly.
- For developers: the Client API's hello and info replies now describe
  the connected console: its type, what it supports and its scene
  range.
- New: when another app holds an Allen & Heath SQ's only MIDI
  connection, Console Bridge says which one, if it's on the same
  computer. It also waits for the desk to free the connection before
  reconnecting.
- Safer with more than one console: when Console Bridge is set to a
  console other than the dLive, an app that only knows the dLive (Talk
  Light and Pilot Tone 1.3, for example) can't change it. Its scene
  recalls and other changes are refused with the reason, so a dLive
  scene number never recalls a different desk's mix. And an app that
  knows both consoles never has a change it made for one sent to the
  other after you switch the bridge's console.
- Safer on the dLive setting: an Allen & Heath Avantis answers on the
  dLive's port and looks connected, but some of what Console Bridge
  sends for a dLive lands on the wrong controls there. The bridge now
  checks that the console is a dLive, and says so if it looks like an
  Avantis, within about half a minute of connecting.
- New, ready for Talk Light and Pilot Tone on an Allen & Heath SQ:
  Console Bridge can set the SQ's light bar, switch the inserts on
  inputs, groups, auxes, matrices and LR in or out, send many mute
  changes to the desk at once, and pass on a SoftKey set to a MIDI
  note (Talk Light's Cancel). For developers: the Client API's
  surface_lights, light_bar, insert and batch commands, and on an SQ a
  scene event for every recall, the same scene again included.
- For developers, on the WING and the DiGiCo SD: the Client API's pan,
  send_on, hpf, lpf, eq and peq commands, and alt on the WING; a scene
  event that names the scene; what a desk key is set to send, in the
  state; keepalive, which keeps a lane alive without a read of the desk;
  and a 503 refusal (scene_unavailable, for example) for a change refused
  only until the desk has been read, which the dylanmaudio apps retry.
- Fixed: Console Bridge no longer reconnects in a tight loop while a
  dLive is starting up, or when something that isn't the console
  answers on its port. It waits a moment between tries, and its log
  says how many tries it took rather than adding a line for each.
- Fixed: after the network drops, Console Bridge keeps trying the
  console every 5 seconds until it's back, so it reconnects within
  about 5 seconds of the network returning. It used to slow to one try
  every 30 seconds after the first half-minute, and could take a
  minute. It also notices sooner that the console has gone: within
  about 13 seconds, down from 25.
- Fixed, for anyone scripting the Client API: a fader level of minus
  infinity sent by a script (Python's float("-inf"), which reaches
  Console Bridge as -Infinity) could set the fader to +10 dB. Minus
  infinity now always means off. Companion and the dylanmaudio apps
  never sent it.
- Fixed: if a console dropped Console Bridge's first connection just
  as the bridge started (a desk that is still starting up can), the
  bridge could stop checking that the console was still there until it
  was quit. It could stay on connecting, or miss the console going
  away, and on an SQ or an Avantis the dylanmaudio apps' changes were
  refused. It now waits for the next connection and checks the console
  as usual.
- Fixed: while Console Bridge was connecting to a console, or
  reconnecting after it went away, a change from an app could hold the
  bridge up for seconds, so the apps said it wasn't responding. On an
  LV1 it could stop answering altogether. Quitting or restarting the
  bridge while it was connecting took several seconds.
- Changed: MIDI your DAW sends while the console is away is no longer
  delivered all at once when the console comes back. Console Bridge
  drops it, and its log and the Live Monitor say how many messages, so
  a scene recall from earlier never reaches a live desk.
- Changed on the Mac: Console Bridge makes its MIDI ports as it
  starts, not when the console first answers. A console switched on
  after Console Bridge no longer changes the Mac's MIDI setup at that
  moment, which can make audio software on the same Mac drop out.
  MIDI your DAW sends before the console answers is dropped, as while
  it's away, and Stop Bridge keeps the ports then too.
- Fixed on the dLive: a timed fade (Companion's fade actions use one)
  asks the desk where the fader is first, so it starts from there and
  not from where Console Bridge last saw it. If the desk doesn't
  answer within about 30 ms, it starts as before.
- Fixed: a timed fade that lost the console part-way is now reported as
  failed and stops, rather than reported done.
- New: when Console Bridge refuses a command from Companion or an app
  (a scene the console hasn't got, a button set up for another
  console), its log now says so: which app, what it asked for and why.
  Until now only the app's own log showed it. A refusal repeated many
  times is written once, then counted once a minute.
- Fixed on the Wing: in the Live Monitor and its log, Console Bridge's
  own changes to the console's surface lights (a Talk Light flash)
  were blank lines. They now say which light, and the level sent.
- Changed: the Quick Reference's note on "Connecting…" said another
  controller might be holding the console's port, which read as the
  dLive taking only one connection. A dLive MixRack serves four, and the
  note now says to close one of them.
- Fixed on Windows: the Quick Reference installed with Console Bridge had
  its line endings changed on the way into the build, which broke the
  PDF's index, so a PDF viewer had to repair the file to open it. It now
  arrives as it was made.
- Fixed: on a dLive, after Companion or a dylanmaudio app recalled a
  scene, Console Bridge went on showing the scene from before.
  Recalling that earlier scene again at the console could then go
  unnoticed: Companion's current scene stayed on the app's, and Show
  Recorder placed no marker for it. The bridge now takes an app's
  recall as the current scene as soon as it's sent.
- The footer's store link now reads "More audio utilities", since the
  dylanmaudio apps work with more consoles than the dLive.
- Changed: Send feedback is refused while the bridge is running, as Check
  for updates is. Its box says it's sent through Web3Forms.
- New: in Bitfocus Companion, Console Bridge's key can close its window
  as well as open it: a Window toggle, with a Window open state to light
  the key. It needs the dylanmaudio Companion module's next update.
- Fixed: a setting saved at the moment the computer lost power or
  Console Bridge closed, or saved from Companion and the window at
  once, could damage the settings file, and the next launch then
  started from the default settings, the console's address included.
  Settings are now saved whole or not at all.
- Fixed on the dLive: a timed fade from Companion could jump before it
  moved. After a fade down, a fade back up went straight to the top,
  and a fade after setting a fader jumped back to its old level first.
  The dLive doesn't tell Console Bridge about the changes it makes
  itself, so the bridge went on showing the old level. It now keeps
  track of every mute and fader it sets, from Companion or a
  dylanmaudio app. Companion's buttons show them straight away, and a
  fade starts where the fader is.
- Fixed on the dLive and the SQ: a fader or mute your DAW moved
  through Console Bridge didn't show in Companion, and a fade from
  Companion started from where the fader was before the DAW moved it,
  until the bridge next read the console. The console tells the bridge
  nothing of the changes the bridge sends it, your DAW's included, so
  the bridge now keeps track of your DAW's moves too, without holding
  up your DAW's messages to the console.
- Fixed on the dLive: when the connection to the console drops and
  comes back, Console Bridge asks the desk again for every mute and
  fader it was showing, so a change made at the desk while the link
  was down shows up, not the value from before. It only reads, about
  50 values a second, and the desk's answers aren't passed on to your
  DAW.
- Fixed on the Avantis: after the connection to the console dropped
  and came back, Console Bridge went on showing the mutes, faders and
  sends from before, though a change made at the desk meanwhile was
  missed and the Avantis can't be asked for them. They now show as not
  known until the console or an app sets them, as after a scene
  recall. Names and colours are read again as before.
- Changed: a fade gives way. Moving a fader that's fading, from Companion
  or an app, stops the fade, and so does starting another fade on that
  fader; the first fade reports that it was stopped. Until now it carried
  on over the change.
- Fixed: a timed fade keeps time by the clock, so if Console Bridge is
  busy for a moment it catches up and still ends on time. It used to
  end late by however long it had waited.
- Fixed: opening a Console Bridge that doesn't offer the console you
  chose (one from a test build) uses the dLive for that run only, and
  keeps your choice for the next Console Bridge that offers it. It used to
  save the dLive over your choice. When it goes back to your choice,
  the status line says so until it connects, or until you pick a
  console.
- Fixed on a DiGiCo SD: recalling a snapshot by its place in the list,
  past the end of the list, was answered as done, though the console had
  nothing there to recall. It's now refused with the reason, as a recall
  by the number on screen already was.
- Fixed: on a screen too short to show all of Console Bridge's panel,
  the panel reopened where it was last scrolled to, so a control could
  sit half hidden under the coloured title bar at the top. It now opens
  at the top every time.
- Fixed on the Mac: with another app in full screen, or the menu bar set to
  hide, Console Bridge's panel could open a little too tall, with its
  top off the top of the screen. It now always leaves room for the
  menu bar.
- Fixed: the Live Monitor's heading read "dLive MIDI Monitor" whichever
  console Console Bridge was connected to. It now reads Live Monitor.
- Fixed: if you opened the panel after MIDI had passed, MIDI ACTIVITY
  showed only the newest line. It now shows the last five.
- Fixed since beta.1: on a WING with no show open, a scene recall from
  a dylanmaudio app was accepted and did nothing. It's now
  refused, with the reason: open a show on the WING first.
- Fixed since beta.1: on a WING, a restart that took less than about
  15 seconds could pass with Console Bridge still showing Connected.
  The bridge now checks the WING every second for a short while after
  the WING closes its connection, so a restart shows within about ten
  seconds.
- Fixed since beta.1: on an SQ whose MIDI channel wasn't the one set
  in Console Bridge (a show load can move it), a change from a
  dylanmaudio app in the first seconds after connecting went out on
  the set channel. It was reported done, and the SQ never acted on it.
  The bridge now holds such a change until the SQ has answered on its
  own channel, and the dylanmaudio apps send it again.
- Fixed since beta.1: on an SQ, Console Bridge never kept a send's
  level, so the dylanmaudio apps couldn't read one back. It was lost
  whether it was read from the desk, moved at the desk, or set by an
  app. The bridge now keeps each send's level as the SQ reports it or
  as it's set.
- Fixed since beta.1: on a DiGiCo, after the snapshot in use was
  deleted, Console Bridge still named it as the current snapshot to an
  app that asked. When the console reports no current snapshot (seen
  after deleting the one in use), the bridge now reports none until
  the next recall.
- Fixed since beta.1: the Connection section for a dLive or an SQ no
  longer leaves a gap under the IP address.
- Fixed since beta.1: on a DiGiCo SD, another program on the Mac
  holding the port Console Bridge listens on, for this computer only,
  went unnoticed. The status line now names it, as it does any other
  program holding that port.
- Fixed since beta.2: on a WING, something Console Bridge didn't
  expect in the desk's own session (from other firmware, say) ended
  that session until the bridge was quit, and the WING's names, DCA
  moves, scene reports and user keys stopped reaching the apps. The
  bridge now logs it and opens the session again. The names session on
  an SQ or a Qu does the same.
- Fixed since beta.3: if your DAW picked another fader, or a scene in
  another bank, while the console was away, its next move or recall once
  the console was back went to the fader or bank from before. It now goes
  where the DAW meant. A recall from the DAW also keeps its bank when
  Companion or an app recalls a scene at the same moment.
- Fixed since beta.3: a console address with a slip in it, such as two
  dots together, left Console Bridge showing Connecting for ever. The
  bridge now stops and says it can't connect, and the Connection
  section won't save an address like that. One saved before now shows
  in the Connection section as it was typed, not as the default
  address, and Start says what's wrong with it.
- Fixed since beta.7, on the Mac: Stop Bridge while Console Bridge was
  still connecting to the console could leave it connected while it
  showed stopped, sending your DAW's MIDI to the console. A connection
  that opens after Stop is now closed, and Start connects again.
  Rarely, Start after Stop didn't connect at all, and Console Bridge
  stayed stopped until Restart Bridge. It now always connects again.
- Fixed: Stop Bridge changed only once Console Bridge had finished
  stopping, so a Stop that had worked could still look running, and a
  second click a moment later started Console Bridge again, dropping
  and remaking its link to the console. Stop Bridge, Start Bridge and
  Restart Bridge now show Stopping…, Starting… or Restarting… the
  moment you click them, and take no other click for a second after.
- Fixed on the Mac: Stop and Start no longer remove and re-create
  Console Bridge's MIDI ports. Any change to the Mac's MIDI setup can
  make audio software on the same Mac drop out for a moment, and every
  Stop and Start was one. Stop now closes the link to the console and
  keeps the ports, and Start opens the link again. Restart Bridge and
  quitting still re-create them, and so does Start after a change to a
  setting that applies only on a restart, such as the console's
  address. A change to any other setting while stopped, such as Start
  at login, doesn't. While Console
  Bridge is stopped, an app that sends it something for the console is
  told that Console Bridge is stopped, not that the console was lost.
- Changed on the Mac: with Auto-reconnect off, Stop Bridge keeps the
  MIDI ports too, and Start Bridge tries the console once. If it isn't
  there, Console Bridge stays red until you try again. Before, each
  reconnect with Auto-reconnect off meant Restart Bridge, which
  re-created the ports.
- Fixed: closing Console Bridge's MIDI input, as it quits or restarts,
  could in rare cases get stuck until it was ended a few seconds
  later. It now closes the input in an order that can't get stuck.
- The title bar and the app's icon are light blue, and so are its
  buttons and tabs, and the header of the installer's window. Each
  dylanmaudio app now has its own colour, so you can tell at a glance
  which one you're in. The colours that show status are as before.

v1.4.5
- New: MIDI Bridge for Windows 10 and 11 (64-bit), in the system tray.
  A DAW connects through two ports made in the free loopMIDI; the Quick
  Reference shows how.
- Fixed: if the console's base MIDI channel didn't match MIDI Bridge's
  and the console was otherwise idle, MIDI Bridge reconnected every few
  seconds without saying why. It now asks the console which channel it's
  on, tells you which base channel to set, and stops reconnecting.
- The app is now called MIDI Bridge, ready for Windows. Installing it
  replaces "MIDI Bridge - dLive" in place: your settings, MIDI port
  names, Launch at Login and Companion connection carry on unchanged.
  If Launch at Login is on, MIDI Bridge opens when the update finishes,
  so it starts at your next login under its new name.
- New: a Console drop-down in the Connection section. dLive is the only
  console for now; more are coming.
- New installs name the MIDI ports "MIDI Bridge" and "MIDI Bridge
  Return". If you already use MIDI Bridge, your ports keep their
  "dLive Bridge" names, so your QLab, Reaper and Companion setups work
  as before. Talk Light Trigger, Pilot Tone Trigger and Console Control
  find the bridge under either name.

v1.3.1
- Fixed: a fader or parameter move from QLab, Reaper or another app on
  the "dLive Bridge" MIDI port could land on the wrong channel strip if
  Bitfocus Companion or another app sent a move through MIDI Bridge at
  the same moment, most likely with two fades running at once. The
  console applies each value to the strip selected last, by anyone, and
  one sender's move could arrive between the other's selection and its
  value. MIDI Bridge now keeps each move together.
- Fixed: now and then, Restart Bridge, in the panel or from Companion,
  stopped the bridge but didn't start it again, and Stop or Restart
  logged a "'NoneType' object has no attribute 'poll'" warning. Both now
  finish every time.
- Fixed: stopping or restarting the bridge at an unlucky moment could
  freeze the console connection state MIDI Bridge shows, in the menu
  bar, the panel and Companion, at what it was before, for the rest of
  that session, and add a CRITICAL error to its log. It now carries on
  checking through a restart.
- Security: a web page open in a browser on the same Mac could send
  commands to MIDI Bridge's Client API, the connection Bitfocus
  Companion and the other dylanmaudio apps use, and through it to the
  console. MIDI Bridge now refuses requests from web pages, as its
  Companion control connection already did. Companion and the apps are
  unaffected, and the MIDI Monitor page works as before.
- The Console IP field is now labelled "Console IP (MixRack)": MIDI
  Bridge needs the MixRack's address, not the Surface's.

v1.3.0
- Fixed: "Connected" now means the console is answering. Before, the
  bridge showed Connected as soon as anything accepted a network
  connection on the console's port, and could stay Connected, with
  "last activity" counting up, after the console had stopped responding.
  It now checks with the console straight away and every few seconds,
  shows "Waiting for a reply from …" until the console answers, and
  notices within about 20 seconds when it stops, then reconnects.
- Fixed on macOS 11 and 12: the first click after opening the panel did
  nothing — it only brought the app forward — and a right-click showed a
  bare "Reload" menu; the app now comes forward as the panel opens, so
  the first click works. The window also shows all its colours there: the
  blue accents were missing, because those Macs' web engine didn't
  understand how they were written. Nothing changes on macOS 13 or later.
- One log, one folder. The bridge's own lines — connecting, connected,
  reconnects, each app that joins and leaves, errors — now go into the
  session log alongside the panel's, so "Open Log" shows everything in
  one dated file and Export log includes it (before, the bridge wrote a
  separate file that the export left out). Everything lives in
  ~/Library/Logs/dylanmaudio/MIDI Bridge - dLive/, one right-click away
  as "Open Log Folder" on the menu bar icon. The MIDI monitor log stays
  its own file, saved from the Monitor page as before.
- Export log now saves a diagnostics zip to your Desktop and shows it in
  Finder — this session's log, the previous session's, and your settings
  — so one attachment covers a bug report. The session log itself now
  records your settings and where the app is running from at launch (a
  copy still running from the DMG is called out, since settings don't
  stick there), each setting you change, the bridge starting and
  stopping with its exit code, whether Start at login took, any error
  the panel shows, and a final line when you quit.
- Fixed: the MIDI Monitor no longer shows EQ, HPF and channel-assign
  changes as "fader moved". Parametric EQ, HPF, main, DCA and mute-group
  assignments, aux / FX / matrix sends, preamp gain, pad and 48V, and
  name and colour changes now each read as what they are — "Input 3 HPF
  → ~85 Hz", "Input 1 → Mono Aux 1 send → LV=107 (~0.0 dB)" — instead of
  appearing as a fader move or as an unlabelled SysEx line hidden under
  Advanced. They have a Params filter of their own.
- MIDI Monitor: you can now select and copy a message's raw MIDI without
  the row closing on you. Open a row and press Copy, or Cmd-click (or
  Ctrl-click) any row to copy its raw MIDI straight away; a fader, EQ or
  other NRPN change copies all three of its messages. The velocity-0
  "note-off terminator" that follows every mute is now shown only under
  Advanced, so each mute is one row.
- MIDI Monitor: the filter chips and Advanced are now remembered, so the
  window opens the way you left it. Pause, the search box and the lane
  filter still start fresh each time, so the Monitor never opens looking
  as though nothing is coming in.
- The session log now records each app that connects to the bridge by
  name, when it disconnects, when the bridge closes one that has been
  quiet for two minutes, and any message refused because its connection
  had already been closed — so an app that "stops working after a
  couple of minutes" shows up plainly in an exported log.
- Fixed: the bridge always connects to the console address shown in the
  panel. If the running bridge is using a different address from the
  one in the Connection fields, the panel now says so.
- Fixed: a damaged settings file was silently replaced with the defaults
  on the next launch, console address included. It is now set aside
  under a dated name, the log says so, and the app runs on defaults until
  you set things again.
- Fixed: the "Base channel mismatch" caption — the console is on one MIDI
  channel and the bridge is set to another — could never appear in the
  panel, although the bridge had detected it. It shows now.
- Fixed: if the bridge could not be started at all (the core missing, a
  launch error), the panel just said "Bridge process not running". It now
  says why, and clicking the tile opens the log.
- Fixed: if the app was force-quit or crashed, its bridge process kept
  running in the background — as a plain "python" in Activity Monitor —
  holding the monitor port and the console connection, so the next launch
  reported "Another copy of MIDI Bridge is already running". The bridge
  process now exits by itself within a second of the app going away.
- The "No peer" and "Bridge exited" captions now say what to do next:
  check the console's IP and that MIDI TCP/IP is on, or Start Bridge to
  relaunch after reading the log.
- Start at login: if macOS refuses the change, the Options row now says
  so instead of silently flipping the switch back. (All apps.)
- New: Options — Start at login, Show in Dock and Check for updates now
  live together behind one disclosure at the bottom of the panel. Show in
  Dock puts MIDI Bridge in the Dock and in Cmd-Tab for easier switching
  (the MIDI Monitor already did this while it was open; now the Dock icon
  can stay); it is off by default, so nothing changes unless you turn it
  on. Start at login has moved there from the Connection section, and
  the duplicate version line and Quit link at the bottom of the panel
  are gone — the version is in the header, and Quit is a right-click on
  the menu bar icon or Cmd-Q, as in the other dylanmaudio apps.
- New: Check for updates — press the button and MIDI Bridge tells you whether
  a newer version is on the store, with a link to get it. It only checks
  when you press it, never on its own and never while MIDI Bridge is running,
  and it sends nothing about you or your Mac.
- New: the Quick Reference guide is installed with the app, so the
  footer's Quick Reference link opens it even with no internet — and it
  always matches the version you are running.
- The app's title and version now stay in view while you scroll the
  panel.
- MIDI Bridge now carries its own identity for macOS's Local Network permission, instead of one shared with other apps built the same way. If macOS asks about MIDI Bridge once after updating, click Allow.

v1.1.9 - The bridge becomes a hub
- Tidier popover: the Bitfocus Companion settings and the on-screen hints now
  sit behind disclosures, closed by default (a green dot on the Companion
  header shows when Companion is connected); the trademark notice at the
  bottom has gone — it's in the Quick Reference and the licence. Companion
  can now also bring the app's window forward.

- New: other software can now share MIDI Bridge's connection to the console instead of opening its own — built for Bitfocus Companion and the other dylanmaudio apps. Connected software gets a live picture of the console, kept up to date from what the console itself broadcasts, and can recall scenes, fire Actions, and set faders, mutes, names, colours and aux, FX and matrix send levels, including timed fader moves. Companion can also start, stop and restart the bridge itself and show its status, and two new switches in the app turn that off or lock the show-critical controls.
- Fixed: fader moves made on the console now reach MIDI Bridge in full. The console sends most of each fader message in a compact form the bridge had been throwing away, so the MIDI Monitor, connected software and the "dLive Bridge Return" port could see that a fader had moved, but never where it moved to. Your DAW now receives the whole move through the Return port.
- New installer: MIDI Bridge now installs into a "dylanmaudio" folder inside Applications, alongside the other dylanmaudio apps. The download is an installer you double-click, and it moves your existing copy for you.
- The MIDI Monitor now shows which program each message came from, with a colour for each and a filter to show one at a time. It keeps its log when you reopen it, shows recent activity when you open it mid-show, follows you to the desktop Space you are on, and appears in the Dock and Cmd-Tab while it is open. You can also save or clear the MIDI log from inside it.
- New: every session writes a log, and an Export log button saves a copy to your Desktop — so if something goes wrong at a show, there is something to send. The footer also links to the Quick Reference guide and lets you send feedback from inside the app.
- Clearer when something is wrong: if another copy of MIDI Bridge is already running, the app says so, names the program holding the port and tells you how to fix it, instead of reporting only "Bridge exited with code 1". And if the bridge's base channel doesn't match the console's, it now says so shortly after the console sends anything, naming the channel to switch to — instead of looking exactly like a console that isn't there.
- The "dLive Bridge Return" port no longer passes the bridge's own background checks through to your DAW, while genuine console activity still reaches it. Configurable if you prefer the old behaviour or none at all.
- Clearer MIDI Monitor labels: console Actions are marked, with a filter of their own; queries from other software — Companion reading fader levels, for example — now show as queries rather than as unknown messages or garbled colour changes; a cue fired twice now shows twice instead of merging into one row; and a fader change another program sends without naming its channel — which the console applies to whatever is currently selected — is shown that way, rather than pinned on the wrong channel. If you use the console's MIDI Strips or SoftKeys, a setting in the config file shows their activity as strip activity.
- The control panel now uses the full height of your screen, so the version line and Quit are no longer cut off, and a stray highlight box that could appear around the first heading is gone.

v1.0.2 - MIDI Monitor fixes: correct fader dB values, correct mute on/off decoding, clearer channel labels when the base channel doesn't match

v1.0.1 - Fixed bug regarding the creation of virtual midi port (would report as a connection error)

v1.0.0 - Initial Release

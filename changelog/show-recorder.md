# Changelog — Console Recorder

Customer-facing version history: the public releases, from 1.0.0. The
entries are verbatim from the apps repo (release/cr-1.0 bb5cc3908,
apps/show-recorder/CHANGELOG.md).

v1.0.2
- Fixed: the gap in every pass of a loop. There was a very short silence
  about a third of a second after the loop's start, longer with a bigger
  buffer.
- Fixed: a clip that starts inside a loop lost its first moment (under one
  audio buffer) when the loop came round. With Follow timecode in playback
  on, so did a clip reached after the timecode jumped back.
- Fixed: a clip you move while a loop plays now plays from its new place.
  Before, every pass of the loop started with up to a third of a second of
  the clip's audio from where it used to be, until the loop was set again.
- Recordings and exports were never affected: a take records its inputs,
  and an export is rendered on its own engine, which never loops or follows
  timecode.

v1.0.1
- Fixed: the Ambient Bus's EQ button opens its EQ again. In 1.0.0 a click
  on it did nothing, and left the app reading the bus's EQ in the
  background; the bus's Comp and every channel's EQ were fine.
- Changed: the Quick Reference no longer has a section for the beta. Its
  Licence row now says that a take that started is never stopped, and
  that a beta key doesn't unlock 1.0.
- Changed: Settings → Markers' two Console Control choices say what they
  do: regions and markers are placed where Console Control's playhead
  passes them during the take, with no timecode needed.
- Changed: the top bar's sample-rate conversion tip names the right
  place for the same switch, Settings → Recording.
- Changed: the Reference Manual says the dylanmaudio Companion module
  (1.2.1 or later) drives Console Recorder; Recall scenes in playback
  works on every console Console Bridge (formerly MIDI Bridge) connects
  to, the Allen & Heath dLive, SQ, Avantis and Qu, the Behringer Wing,
  the DiGiCo SD and the Waves LV1; and it no longer names test or beta
  versions of Console Bridge or Console Control.
- Changed: the Reference Manual's Licence section says that without a
  licence a take that starts by itself (a scheduled take, Record when
  timecode runs, or an MMC record) with more than 8 tracks armed doesn't
  start at all, and that its note in the window says why.
- Changed: the licence agreement (EULA) is now version 1.3. It now says
  what Console Recorder already does: without a licence, a ninth track
  can't be armed during a take, and a take that started is never stopped.

v1.0.0
- Console Recorder 1.0: records every channel of your console and plays
  the show back to it, on Apple Silicon and Intel Macs (macOS 11 or
  later). Free, it records up to 8 tracks a take; a licence unlocks any
  number, for life, with no upgrade fees.
- Changed: Show Recorder is now Console Recorder. Only the name has
  changed: your sessions, settings, licence and recordings stay where
  they are. The installer replaces Show Recorder; quit it first. New
  sessions end in .conrec; a .showrec session keeps its name and opens
  as before, but a session saved by this version doesn't open in Show
  Recorder.
- Changed: the MIDI ports are Console Recorder MTC Out and Console
  Recorder MIDI In. In a DAW or another app that chose one, choose it
  again; Console Control and Time Code Tool move their own choice.
- Fixed: a take recorded while the session plays back to the desk no
  longer lands late. It's placed earlier by the trip out to the desk and
  back, as the interface reports it, plus a Record offset in Settings →
  Audio. After Stop a notice says how far it moved, with Undo. Takes
  placed by timecode or recorded with nothing playing don't move, and
  nor do clips already in the session; Move by… (a clip's right-click
  menu) puts an older late take back.
- Changed: the window's top right shows what you have, FREE or
  LICENSED, and Licence… in the Console Recorder menu opens the same
  Licence screen as Console Control's. Activating or deactivating waits
  while a take records, while Record when timecode runs is armed, and
  while timecode is arriving: Console Recorder never goes online then.
- Changed: a new session is saved beside the last one, on the same
  drive, not in the Music folder. If that drive isn't connected, New
  Session says where the session will go instead, before saving.
- New: the top bar shows the drive your takes go to, in amber when it's
  this Mac's own disk.
- Changed: Export opens on what you used last: the format, the mix as
  WAV, MP3 or both, and the folder. An empty Folder name exports
  straight into the folder you chose.
- Changed: an export is postponed when a take starts during it; it
  starts again by itself when you stop recording.
- New: in Companion and over OSC, Previous region and Next region, and
  Export the last take's mix (/sr/export_take) into Take Mixes in the
  export folder. The state says how an export is going and where its
  file is. The Reference Manual has a new appendix on the control API.
- New: Console Control's regions and markers print on a take even with
  no timecode in the session, placed from Console Control's playhead. A
  jump in the show's code inside a song carries the song's region on and
  leaves a marker ("LTC jump +20.0 s").
- New: MTC out can send the incoming LTC instead of the timeline
  (Settings → MIDI), so another app can chase the show's code.
- New: click the Load pill to reset its max. The dropout counter and its
  markers stay.
- New: clip fades (drag a clip's top corner squares), Select Clip Range
  and Move by… on a clip's right-click menu, ← and → to a selection's or
  the selected clips' ends, ⌥⇧[ and ⌥⇧] to the previous and next
  region, and Record a second copy on or off in Settings → Recording.
- New: the window opens where you left it, and Settings → App → On
  launch can open the last session.
- Fixed: many smaller fixes since the last beta: shortcuts while an EQ
  or compressor window is open, Mixer EQ and compressor changes saved
  again, stereo clip fades and moves on both sides, AirPods as the
  Sub-Mixer and Sync interface, a clip drag that could stick, and an
  interface that wouldn't reopen after macOS's audio restarted. The
  versions below list each one.

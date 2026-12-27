# Changelog — Console Control

Customer-facing version history: the public releases, from 1.0.0. The
entries are verbatim from the apps repo (release/cc-1.0 783f90b1f,
apps/console-control/CHANGELOG.md).

v1.0.2
- Fixed: in a 29.97 drop-frame show, a timecode in a box was read as
  later than it said, by about 3.6 seconds for every hour of timecode (36
  seconds at 10:00:00;00). Move Range… put everything it moved late by
  that much, cues included. Pressing OK in Edit marker…, Edit region… or
  Move to timecode… moved the marker, region or clip by the same amount,
  even with its time left alone. If you have a 29.97 drop-frame show,
  check its cues, markers, regions, tempo spans and clips: Console
  Control can't tell which ones moved. Shows at other frame rates
  weren't affected.
- Fixed: for the same reason, a time typed in Locate…, Select Time
  Range…, the Markers list or Import Audio landed late in a 29.97
  drop-frame show.
- Changed: in a 29.97 drop-frame show, typing a time that drop-frame
  skips, such as 00:01:00;00, now goes to the next frame that exists,
  00:01:00;02, and a message says so. That includes the session start
  and the timeline's start and end.
- Fixed: playing a loop, the reference audio had a very short gap, a
  third of a second after the loop's start, on every pass.
- Fixed: a clip moved or turned on while a loop was playing played its old
  audio for up to a third of a second when the loop came round again. It
  now plays from its new place.
- Fixed: a clip that starts inside a loop, or one reached just after the
  timecode locks or jumps, lost its first moment (under one audio buffer).

v1.0.1
- Changed: without a licence, a show with more than five cues of a type
  now opens with output off. A show like that sent to the console on
  1.0.0 without a key; on 1.0.1 it opens, edits and saves as before, but
  sends nothing to the console or to Aux MIDI until a licence is active
  on that computer, and a dialog says so when it opens. A show with five
  or fewer cues of each type still sends in full, and a licensed
  computer is unchanged. Import Reaper Project follows the same rule.
- Changed: a licence that has lapsed now ends in that same free tier,
  so a show within it keeps sending; before, output went off for every
  show.
- Changed: Activate applies at once. A show that opened with output off
  is sending as soon as the key is in, without opening it again. A key
  works on two computers: activate a spare before the tour, while it has
  the internet.
- Changed: the licence agreement (EULA) is now version 1.3. It describes
  the free tier above, and that a key you activate applies at once.
- Fixed: ⌘⇧G opens Jump to… in a cue-list show, as the manual and the
  Quick Reference say. It did nothing.
- Fixed: the Reference Manual said to double-click a marker to set its
  auto-follow. It's set from the marker's right-click menu, Edit
  marker…, or in the list.
- Fixed: chasing LTC after an Undo that went back past a change to the
  session start, Console Control moved the playhead every five seconds
  and recalled the current scene each time, with its embedded scenes,
  until playback stopped. Undo and Redo now take the session start to
  the chase too. If the playhead ever keeps landing away from the
  timecode, Console Control stops moving it after three tries and says
  so, rather than recalling scenes over and over.

v1.0.0
- Console Control 1.0: show automation on a timecode ruler. Faders,
  mutes, sends, scenes and actions are cues, fired at your console
  through Console Bridge and programmed against your own show
  recordings, on Apple Silicon and Intel Macs (macOS 11 or later).
  Free, a show can hold 5 cues of each type, sent in full; a licence
  unlocks a full show.
- New: EQ band frequency lanes on the dLive. Right-click an input track,
  Add HPF / EQ lanes…, and each of the four EQ bands has a frequency
  lane as well as its gain, from 20 Hz to 20 kHz. A ramp sweeps evenly
  by octave.
- New: Import Audio's timecode conform can keep the timecode as a muted
  track, LTC (imported), placed like the audio, so you can check the
  import by eye. It can't be unmuted, so it never plays out of the mix.
- New: set the transition on several cues at once. Select them and
  double-click one: one time and curve for every selected cue that
  fades, as one undo step.
- New: in a tempo-mapped part of the show, the countdown to the next cue
  also counts its last ten beats, in Show Mode's list and the toolbar's
  Next line.
- New: Select clip range on an audio clip's right-click menu, and
  double-clicking a clip, set the time selection to the clip, ready to
  loop, export or make a region. Move to timecode… is on that menu now.
- New: the window opens at the size and place you left it.
- New: three Companion keys open Console Control's own dialogs, Insert
  Cue: Choose Scene…, Choose Action… and Enter Value…, for the selected
  track; you answer them at the Mac.
- New: Console Recorder prints your show's regions and markers on its
  takes from Console Control's playhead, with no timecode in the
  recording.
- Changed: Show Recorder is now Console Recorder. An MTC input or Aux
  MIDI device set to one of Show Recorder's ports moves to Console
  Recorder's port of that name.
- Fixed: a cue placed between two frames, such as one snapped to a beat,
  could be sent two or three times; an Action or an Aux MIDI GO could
  act twice. Every cue now goes out once.
- Fixed: a drag on the timeline could stay on after you let go outside
  the window or switched apps, and your next click finished it. Now
  letting go anywhere or switching away ends it, Escape cancels it, and
  a cancelled drag changes nothing. A drag also scrolls the timeline as
  soon as it reaches the lanes' edge, when the window is full screen.
- Fixed: a level typed as a blank or a word could be saved as a fader or
  send cue with no number, and nothing was sent for it. Now − and – read
  as a minus and the infinity sign as -inf, anything else is refused,
  and Preflight names any such cue an earlier build saved.
- Fixed: a plugin host routed to one of Console Control's virtual Aux
  MIDI ports could lose it when Console Control was reopened. The port
  keeps the same identity every launch; pick it in the host once more
  after updating.

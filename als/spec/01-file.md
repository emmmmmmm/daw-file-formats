# 1 File

The container around the XML, the root element, what sits at the top of `LiveSet`, and the project folder
around the file. How values, ids and references are written is chapter 2; how to read a set from start to end is
chapter 3.

**Words used in the comments.** *ignore* = carries no music: skip it when reading, copy it from a template when
writing. *not tested* = no test set changed it. *inferred* = a guess that fits the data. Everything still open is
collected in [Appendix C](C-open.md).

## 1.1 Container

An `.als` file is a **gzip** stream (RFC 1952) around one UTF-8 XML document. Nothing else: no header of its own,
no checksum beyond gzip's CRC-32, no second stream. The first ten bytes of `base.als`:

```
1f 8b 08 00 00 00 00 00 00 0b
|     |  |  |           |  `- OS 11 (NTFS)
|     |  |  |           `---- XFL 0
|     |  |  `---------------- MTIME 0 (no time stamp)
|     |  `------------------- FLG 0 (no file name, no comment)
|     `---------------------- CM 8 (deflate)
`---------------------------- magic
```

The same ten bytes in every test set. The XML inside starts with `<?xml version="1.0" encoding="UTF-8"?>`, has
**CRLF** line ends and **tab** indentation. Saving a set again without an edit gives the same XML byte for byte,
with one exception: a library sample's inner `FileRef` Id counts up on every save (6.2). Edits renumber more:
list and event Ids (2.2), the plugin preset (10.5).

Live loads sets written by other programs if they have this shape: the `cc_*` sets were written by a script,
with hand-picked event Ids (90000+), and Live opened and kept them (9.4).

## 1.2 Root element and version

From `base.als` (identical in every test set):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<Ableton MajorVersion="5" MinorVersion="11.0_11300" SchemaChangeCount="7"
         Creator="Ableton Live 11.3.43" Revision="b466d4f56c257b99a64e3ce7e0d969fd407f6251">
  <!--
    MinorVersion       "<major>.0_<major><minor><patch>": 11300 = Live 11.3.
                       CHECK THIS ONE: this document describes 11.0_* only. Treat anything else as
                       unverified.
    MajorVersion       format generation. 5 for Live 10 to 12 according to other tools; not verified
    SchemaChangeCount  schema revision within the minor version
    Creator            product and full version, as text
    Revision           the build's source revision: identifies the build, not the computer
  -->
  <LiveSet>
    <NextPointeeId Value="22155" />             <!-- id allocator (2.3) -->
    <OverwriteProtectionNumber Value="2819" />  <!-- 2819 = 0x0B03 = Live 11.3. Inferred: lets an older Live
                                                     refuse to overwrite a newer set. Devices carry the same
                                                     number (10.2) -->
    ...
  </LiveSet>
</Ableton>
```

## 1.3 Top level of `LiveSet`

From `base.als`: all children of `LiveSet`, in document order. The number on the right is the section that
explains the element.

```xml
<LiveSet>
  <NextPointeeId Value="22155" />                 <!-- 2.3 -->
  <OverwriteProtectionNumber Value="2819" />      <!-- 1.2 -->
  <LomId Value="0" />                             <!-- ignore (API bookkeeping, 0 in saved sets) -->
  <LomIdView Value="0" />                         <!-- ignore -->
  <Tracks>...</Tracks>                            <!-- all tracks but the master, in display order: 5.1 -->
  <MasterTrack>...</MasterTrack>                  <!-- 5.3; its mixer holds tempo and signature: 4.1, 7.4 -->
  <PreHearTrack>...</PreHearTrack>                <!-- the cue channel: 7.4 -->
  <SendsPre />                                    <!-- pre / post fader per return: 7.3 (none here: no returns) -->
  <Scenes>...</Scenes>                            <!-- Session rows: 8.3 -->
  <Transport>...</Transport>                      <!-- arrangement loop: 4.2 -->
  <SongMasterValues>...</SongMasterValues>        <!-- ignore: Session scroll position -->
  <SignalModulations />                           <!-- empty in every test set; not tested -->
  <GlobalQuantisation Value="4" />                <!-- 4.4 -->
  <AutoQuantisation Value="0" />                  <!-- 4.4 -->
  <Grid>...</Grid>                                <!-- ignore: arrangement grid -->
  <ScaleInformation>...</ScaleInformation>        <!-- key: 4.4 -->
  <InKey Value="false" />                         <!-- 4.4 -->
  <SmpteFormat Value="0" />                       <!-- 4.4 -->
  <TimeSelection>...</TimeSelection>              <!-- ignore: from TimeSelection to ViewStateSessionMixerHeight -->
  <SequencerNavigator>...</SequencerNavigator>    <!-- everything is editor view state -->
  <IsContentSplitterOpen Value="true" />
  <IsExpressionSplitterOpen Value="true" />
  <ExpressionLanes>...</ExpressionLanes>
  <ContentLanes>...</ContentLanes>
  <ViewStateFxSlotCount Value="4" />
  <ViewStateSessionMixerHeight Value="120" />
  <Locators>...</Locators>                        <!-- chapter 11 -->
  <DetailClipKeyMidis />                          <!-- ignore -->
  <TracksListWrapper LomId="0" />                 <!-- ignore: the five *ListWrapper elements -->
  ...
  <ChooserBar Value="1" />                        <!-- ignore: view -->
  <Annotation Value="" />                         <!-- the set's info text: 4.4 -->
  <SoloOrPflSavedValue Value="true" />            <!-- solo / cue modes: 4.4 -->
  <SoloInPlace Value="true" />
  <CrossfadeCurve Value="2" />                    <!-- 7.4 -->
  <LatencyCompensation Value="2" />               <!-- Options > Delay Compensation: 2 = on (default),
                                                       1 = on + Reduced Latency When Monitoring,
                                                       0 = off. Delay compensation is timing, not
                                                       content: a reader can ignore it -->
  <HighlightedTrackIndex Value="0" />             <!-- ignore: selected track -->
  <GroovePool>...</GroovePool>                    <!-- 4.3 -->
  <AutomationMode Value="false" />                <!-- 4.4 -->
  <SnapAutomationToGrid Value="true" />           <!-- ignore: editor snapping -->
  <ArrangementOverdub Value="false" />            <!-- 4.4 -->
  <!-- ignore: the next three pick the colour of the next new track -->
  <ColorSequenceIndex Value="578089314" />
  <AutoColorPickerForPlayerAndGroupTracks>...</AutoColorPickerForPlayerAndGroupTracks>
  <AutoColorPickerForReturnAndMasterTracks>...</AutoColorPickerForReturnAndMasterTracks>
  <ViewData Value="{}" />                         <!-- ignore -->
  <ResetNonautomatedMidiControllersOnClipStarts Value="true" />
                                                  <!-- Options > MIDI Envelope Auto-Reset (default on).
                                                       By its name: MIDI controllers without an envelope are
                                                       reset when a clip starts; what is sent was not
                                                       measured -->
  <MidiFoldIn Value="false" />                    <!-- ignore: from MidiFoldIn to MultiClipLoopBarHeight, -->
  <MidiFoldMode Value="0" />                      <!-- MIDI editor view -->
  <MultiClipFocusMode Value="false" />
  <MultiClipLoopBarHeight Value="0" />
  <MidiPrelisten Value="false" />                 <!-- not tested (editor: play notes while editing) -->
  <LinkedTrackGroups />                           <!-- empty in every test set; not tested -->
  <AccidentalSpellingPreference Value="3" />      <!-- ignore: how note names are displayed -->
  <PreferFlatRootNote Value="false" />            <!-- ignore: display -->
  <UseWarperLegacyHiQMode Value="false" />        <!-- false in every test set; not tested. By its name: the
                                                       pre-Live-11 interpolation for HiQ clips (6.2) -->
  <VideoWindowRect Top="-2147483648" Left="-2147483648" Bottom="-2147483648" Right="-2147483648" />
                                                  <!-- ignore: from VideoWindowRect to the end, view state -->
  <ShowVideoWindow Value="true" />
  <TrackHeaderWidth Value="93" />
  <ViewStateArrangerHasDetail Value="true" />
  <ViewStateSessionHasDetail Value="true" />
  <ViewStateDetailIsSample Value="false" />
  <ViewStates>...</ViewStates>
</LiveSet>
```

**Not stored at all** (the file stays byte-identical after the change): swing amount, metronome, Options > Lock
Envelopes, Options > Chase MIDI Notes. These are application settings. Stored per set: Delay Compensation,
Reduced Latency When Monitoring and MIDI Envelope Auto-Reset (above), Solo in Place (4.4).

## 1.4 The project folder

Live saves a set inside a **project folder** (`<name> Project/`). What the set can point to there, from the
corpus project `base Project/`:

```
base Project/
  base.als, at_curve.als, ...          the sets
  Samples/
    Recorded/                          recordings: "<track name> <nnnn> [<yyyy-mm-dd hhmmss>].wav"
      1-Audio 0001 [2026-11-26 092135].wav
    Processed/
      Freeze/                          freeze renders: "Freeze <track> [<yyyy-mm-dd hhmmss>]-<n>.wav"
        Freeze 2-Operator [2026-11-26 150039]-2.wav
      Reverse/                         reversed clips: "<file name> R.wav"
        Freeze 2-Operator [2026-11-26 150039]-2 R.wav
  Backup/                              older versions, written when Live saves over a set:
    at_curve [2026-11-20 152741].als   "<set name> [<yyyy-mm-dd hhmmss>].als". Not part of the set
  Ableton Project Info/                project metadata: only an icon (AProject.ico) here; not analysed
```

How a clip finds its file is 6.2 (`SampleRef`). Samples outside the project (other folders, the Core Library)
are referenced where they are unless the user runs *Collect All and Save*.

## 1.5 Evidence

| topic | test sets |
|---|---|
| gzip header, XML encoding, line ends | all |
| root element, version fields | all (one Live version) |
| byte-stable re-saves | the first 60 cases of Appendix A (tr_, mx_, rt_, so_, sc_, early md_ / dv_: no unrelated changes in any diff); sa_clip, sa_two (the `FileRef` Id) |
| sets written by a script load | cc_bank, cc_mpe, cc_mpe2, cc_smoke, cc_sweep |
| settings not stored | so_swing, so_metro, lk_lock, so_chase, so_chase_back (no file change) |
| Options stored per set | so_delay_comp, so_reduced_latency, so_reset_cc, so_solo_in_place (each with a `_back` set) |
| project folder | tk_rec_audio (Recorded), fz_freeze (Freeze), au_reverse (Reverse) |

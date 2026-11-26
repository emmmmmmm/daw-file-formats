# 6 Clips

A clip is either a `MidiClip` (notes) or an `AudioClip` (a section of an audio file). The same element is
used everywhere a clip can sit:

| where | path inside the track |
|---|---|
| Session slot | `DeviceChain/MainSequencer/ClipSlotList/ClipSlot/ClipSlot/Value/` |
| Arrangement, MIDI track | `DeviceChain/MainSequencer/ClipTimeable/ArrangerAutomation/Events/` |
| Arrangement, audio track | `DeviceChain/MainSequencer/Sample/ArrangerAutomation/Events/` |
| take lane | `TakeLanes/TakeLanes/TakeLane/ClipAutomation/Events/` |
| frozen track (rendered audio) | `DeviceChain/FreezeSequencer/...` (same shape as `MainSequencer`) |

**Words used in the comments.** *beat* = quarter note, whatever the time signature. *song beats* = beats from
the start of the Arrangement. *ignore* = carries no music: skip it when reading, copy it from a template when
writing. Status notes: *inferred* = a guess that fits the data; *not tested* = no test set changed it;
*sampled* = seen in only one test set. Everything still open is collected in
[Appendix C](C-open.md).

## 6.1 A MIDI clip

From `md_clip_loop.als`: a Session clip with two notes and a loop.

```xml
<MidiClip Id="0" Time="0">
  <!--
    CLIP TIME. Inside a clip, all times (loop, notes, envelopes) are "clip time", counted from the
    start of the clip's content:
      - in beats when the clip is warped (IsWarped true, further down). Every MIDI clip is warped.
      - in seconds of the audio file when an audio clip is not warped.
    A warped clip follows the song tempo: one song beat = one clip beat.

    Id    position in the parent list, NOT an identity: moving, reversing or splitting a clip
          re-creates it with another Id. Keep clips in document order; ignore the Id.
    Time  song beats. Always equal to CurrentStart; read CurrentStart instead.
  -->
  <LomId Value="0" />                   <!-- ignore (API bookkeeping) -->
  <LomIdView Value="0" />               <!-- ignore -->

  <!--
    POSITION in the Arrangement, in song beats. The clip covers CurrentStart <= x < CurrentEnd.
    This is a Session clip: Session clips have no position. CurrentStart is 0 and CurrentEnd
    equals LoopEnd; ignore both. (Arrangement example: the audio clip in 6.2, 4 .. 12.)
    Clips on one track never overlap; an edit that would overlap them cuts the clip underneath.
  -->
  <CurrentStart Value="0" />
  <CurrentEnd Value="3" />

  <Loop>
    <!--
      WHICH PART PLAYS. All values in clip time (here: beats).
      There is no start-marker field: start marker = LoopStart + StartRelative.

      LoopOn true (this clip):
        plays from the start marker to LoopEnd, then LoopStart -> LoopEnd over and over.
        Here: start marker = 0.5 + (-0.5) = 0, so it plays 0 -> 3, then 0.5 -> 3, 0.5 -> 3, ...

          clip beats  0    0.5                 3
                      |....|===================|      ==== loop brace
                      ^ start marker

      LoopOn false:
        LoopStart = start marker, LoopEnd = end marker, StartRelative 0. Plays once (example: 6.3).

      Clip time t at song beat x, for an arrangement clip:
        u = x - CurrentStart                       beats since the clip started
        loop off:  t = LoopStart + u
        loop on:   S = LoopStart + StartRelative   the start marker
                   L = LoopEnd - LoopStart         loop length
                   t = S + u                                if S + u < LoopEnd
                   t = LoopStart + (S + u - LoopStart) mod L   otherwise
        A Session clip plays the same way, with u counted from the moment it was launched.
        Exact as heard: start marker at, inside and before the loop (audio probes pv_loop_*).
    -->
    <LoopStart Value="0.5" />           <!-- clip beats: loop start -->
    <LoopEnd Value="3" />               <!-- clip beats: loop end -->
    <StartRelative Value="-0.5" />      <!-- beats: start marker minus LoopStart -->
    <LoopOn Value="true" />
    <OutMarker Value="4" />             <!-- clip beats: end marker. No effect while the loop is on;
                                             a stale value when it is off (20 seen). Ignore. -->
    <HiddenLoopStart Value="0" />       <!-- not needed for playback; meaning open -->
    <HiddenLoopEnd Value="4" />
  </Loop>

  <Name Value="Clip A" />               <!-- text shown on the clip -->
  <Annotation Value="" />               <!-- the clip's info text -->
  <Color Value="16" />                  <!-- index into Live's 70-colour palette (0..69); RGB in 2.7 -->

  <!-- LAUNCHING: only matters when the clip is launched in the Session. -->
  <LaunchMode Value="0" />              <!-- 0 Trigger, 1 Gate, 2 Toggle, 3 Repeat (the API's values,
                                             stored unchanged: md_launch_all) -->
  <LaunchQuantisation Value="0" />      <!-- the API's values, stored unchanged (0..13 tested):
                                             0 Global (the song's, 4.4), 1 None, 2 8 Bars, 3 4 Bars,
                                             4 2 Bars, 5 1 Bar, 6 1/2, 7 1/2T, 8 1/4, 9 1/4T, 10 1/8,
                                             11 1/8T, 12 1/16, 13 1/16T, 14 1/32 (names: the API's
                                             order, inferred) -->

  <TimeSignature>                       <!-- the clip's own signature (for its editor grid) -->
    <TimeSignatures>
      <RemoteableTimeSignature Id="0">
        <Numerator Value="4" />         <!-- plain numbers: 4/4. (The song's signature is encoded
                                             differently, see chapter 4.) -->
        <Denominator Value="4" />
        <Time Value="0" />              <!-- clip beats where it applies; only 0 seen -->
      </RemoteableTimeSignature>
    </TimeSignatures>
  </TimeSignature>

  <Envelopes>
    <Envelopes />                       <!-- clip envelopes; none here. Example with one: 6.3 -->
  </Envelopes>

  <ScrollerTimePreserver>...</ScrollerTimePreserver>   <!-- ignore: editor scroll position -->
  <TimeSelection>...</TimeSelection>                   <!-- ignore: editor selection -->

  <Legato Value="false" />              <!-- launch: true = take over the play position of the clip
                                             that was playing before -->
  <Ram Value="false" />                 <!-- audio clips only (load file into RAM); ignore on MIDI -->
  <GrooveSettings>
    <GrooveId Value="-1" />             <!-- groove applied to the clip: an Id in the song's groove
                                             pool (LiveSet/GroovePool/Grooves); -1 = none -->
  </GrooveSettings>
  <Disabled Value="false" />            <!-- true = clip MUTED (deactivated). Note the sense: the
                                             mixer's mute flag "Speaker" is true = NOT muted. -->
  <VelocityAmount Value="0" />          <!-- launch: 0..1, how much the launching note's velocity
                                             changes the clip's volume. 0 = not at all -->

  <FollowAction>                        <!-- what to do after the clip played FollowTime beats.
                                             md_follow: A Next, B Stop, chance 70 / 30, time 2 bars -->
    <FollowTime Value="4" />            <!-- beats (md_follow: 2 bars = 8) -->
    <IsLinked Value="true" />           <!-- follow time = clip length; false once a time is typed -->
    <LoopIterations Value="1" />        <!-- not tested -->
    <FollowActionA Value="4" />         <!-- 4 = Next (the default), 1 = Stop (md_follow); other
                                             values not tested -->
    <FollowActionB Value="0" />         <!-- 0 = none -->
    <FollowChanceA Value="100" />       <!-- percent -->
    <FollowChanceB Value="0" />
    <JumpIndexA Value="1" />            <!-- not tested (target of a Jump action) -->
    <JumpIndexB Value="1" />
    <FollowActionEnabled Value="false" />   <!-- the Follow Action switch -->
  </FollowAction>

  <Grid>...</Grid>                      <!-- ignore: editor grid -->
  <FreezeStart Value="0" />             <!-- ignore: freeze bookkeeping, 0 outside frozen tracks -->
  <FreezeEnd Value="0" />
  <IsWarped Value="true" />             <!-- sets the clip-time unit (top of this block). Always true
                                             for MIDI clips -->
  <TakeId Value="0" />                  <!-- the recording pass the clip came from; links arrangement
                                             clips to take-lane clips with the same value (chapter 8).
                                             <= 0 means "no take", unless a take-lane clip has the same
                                             value. Never-recorded clips have 0 or 1, no clear rule.
                                             Write -1 for new clips. -->

  <Notes>
    <!--
      NOTES are grouped by pitch: one KeyTrack per key. The key (MidiKey) comes AFTER the notes it
      applies to. KeyTrack Ids are list positions, renumbered by note edits (ignore). To list all
      notes: for every KeyTrack, take its MidiKey and pair it with each MidiNoteEvent inside.
    -->
    <KeyTracks>
      <KeyTrack Id="0">
        <Notes>
          <MidiNoteEvent Time="0" Duration="1" Velocity="100" VelocityDeviation="0"
                         OffVelocity="64" Probability="1" IsEnabled="true" NoteId="1" />
          <!--
            Time               clip beats: note start. Same frame as Loop, so notes stay where they
                               are when the loop moves.
            Duration           beats
            Velocity           1..127
            VelocityDeviation  random velocity spread, +- this amount (Live 11). 0 = none
            OffVelocity        release velocity 0..127; 64 = default
            Probability        0..1: chance that the note plays each time. 1 = always
            IsEnabled          false = note muted
            NoteId             the note's identity within this clip (note expressions refer to it).
                               New notes take NoteIdGenerator/NextId (below).
          -->
        </Notes>
        <MidiKey Value="60" />          <!-- MIDI note number of the notes above: 60 = C3 -->
      </KeyTrack>
      <KeyTrack Id="1">
        <Notes>
          <MidiNoteEvent Time="1" Duration="0.5" Velocity="64" VelocityDeviation="10"
                         OffVelocity="30" Probability="0.5" IsEnabled="true" NoteId="2" />
          <!-- E3 at beat 1 for half a beat, velocity 64 +- 10, released at 30, plays half the time -->
        </Notes>
        <MidiKey Value="64" />          <!-- E3 -->
      </KeyTrack>
    </KeyTracks>
    <PerNoteEventStore>
      <EventLists />                    <!-- note expressions (MPE); none here. Example: 6.3 -->
    </PerNoteEventStore>
    <NoteIdGenerator>
      <NextId Value="3" />              <!-- next free NoteId; only matters when writing -->
    </NoteIdGenerator>
  </Notes>

  <!--
    BANK / PROGRAM, sent when the clip launches: CC 0 (coarse), CC 32 (fine), then program change.
    -1 = not sent; otherwise the raw 0-based value (program 1 in Live's UI = 0 here).
  -->
  <BankSelectCoarse Value="-1" />
  <BankSelectFine Value="-1" />
  <ProgramChange Value="-1" />

  <NoteEditorFoldInZoom Value="-1" />   <!-- ignore: the six NoteEditorFold* are editor view state -->
  ...
  <ScaleInformation>                    <!-- not tested; same encoding as the song's scale: -->
    <RootNote Value="0" />              <!-- 0 = C .. 11 = B -->
    <Name Value="Major" />              <!-- scale name as text -->
  </ScaleInformation>
  <IsInKey Value="false" />             <!-- not tested (editor: fold to scale) -->
  <NoteSpellingPreference Value="3" />  <!-- ignore: how note names are displayed -->
  <PreferFlatRootNote Value="false" />  <!-- ignore: display -->
  <ExpressionGrid>...</ExpressionGrid>  <!-- ignore: editor grid -->
</MidiClip>
```

## 6.2 An audio clip

From `sa_arr.als`: the Core Library loop `80s Beat 90 bpm.wav` in the Arrangement at beat 4, song tempo 90.
The first part is the same as in a MIDI clip (6.1), so only what differs is annotated.

```xml
<AudioClip Id="0" Time="4">
  <CurrentStart Value="4" />            <!-- song beats: starts at beat 4 (bar 2 in 4/4) -->
  <CurrentEnd Value="12" />             <!-- song beats: ends at beat 12, so 8 beats long -->
  <Loop>
    <LoopStart Value="0" />             <!-- clip beats. Loop on, 0 .. 8, start marker 0 + 0 = 0: -->
    <LoopEnd Value="8" />               <!-- plays clip beats 0 -> 8 once in its 8 beats -->
    <StartRelative Value="0" />
    <LoopOn Value="true" />
    <OutMarker Value="8" />
    <HiddenLoopStart Value="0" />
    <HiddenLoopEnd Value="8" />
  </Loop>
  <Name Value="80s Beat 90 bpm" />
  ...                                   <!-- Annotation .. FreezeEnd: as in 6.1 -->
  <IsWarped Value="true" />             <!-- warped: clip time in beats. false: clip time is seconds of
                                             the file (example "Unwarped" in 6.3) -->
  <TakeId Value="0" />

  <SampleRef>
    <!--
      THE FILE. Every clip has its own full SampleRef, even when two clips use the same file.
      To find the file:
        1. by RelativePathType:
             3  RelativePath is relative to the project folder (the folder holding the .als),
                e.g. "Samples/Recorded/1-Audio 0001 [2026-11-23 092135].wav"
             1  relative to the project folder too, but pointing outside it,
                e.g. "../../../../../Documents/OpenPT_ext/ext.wav" (sampled)
             5  relative to the root of the Live Pack in LivePackName. The Core Library is at
                <Live install>/Resources/Core Library   (this clip)
           Other values have not been seen.
        2. if that fails (moved project, other computer), try Path.
        3. check: OriginalFileSize = file size; DefaultDuration and DefaultSampleRate = the file header.
    -->
    <FileRef>
      <RelativePathType Value="5" />
      <RelativePath Value="Samples/Loops/Drums/Full/80s Beat 90 bpm.wav" />   <!-- "/" separators -->
      <Path Value="C:/ProgramData/Ableton/Live 11 Suite/Resources/Core Library/Samples/Loops/Drums/Full/80s Beat 90 bpm.wav" />
                                        <!-- absolute path on the computer that saved the set. Often
                                             contains the user name: scrub it before sharing (App. B) -->
      <Type Value="1" />                <!-- 1 in every set; meaning unknown -->
      <LivePackName Value="Core Library" />
      <LivePackId Value="www.ableton.com/0" />
      <OriginalFileSize Value="1435766" />    <!-- bytes -->
      <OriginalCrc Value="15814" />           <!-- a 16-bit checksum; algorithm unknown -->
    </FileRef>
    <LastModDate Value="1705681930" />        <!-- file modification time, Unix seconds -->
    <SourceContext>...</SourceContext>        <!-- ignore: the browser entry the file came from.
                                                   Its inner FileRef Id changes on every save -->
    <SampleUsageHint Value="0" />             <!-- ignore (not tested) -->
    <DefaultDuration Value="235200" />        <!-- file length in samples (= 5.333 s = 8 beats at 90) -->
    <DefaultSampleRate Value="44100" />       <!-- file sample rate, Hz -->
  </SampleRef>

  <Onsets>...</Onsets>                  <!-- ignore: user-edited transients; affect Beats mode only -->

  <!--
    WARPING. Each mode keeps its own settings when the mode changes; read only the ones for the
    current WarpMode. All are stored as shown in Live's UI.
  -->
  <WarpMode Value="0" />                <!-- 0 Beats, 1 Tones, 2 Texture, 3 Re-Pitch, 4 Complex,
                                             6 Complex Pro (5 is not used) -->
  <GranularityTones Value="30" />       <!-- Tones: grain size -->
  <GranularityTexture Value="65" />     <!-- Texture: grain size -->
  <FluctuationTexture Value="25" />     <!-- Texture: flux -->
  <TransientResolution Value="6" />     <!-- Beats "Preserve": 3 = 1/8, 6 = Transients. Inferred:
                                             0 1 Bar, 1 1/2, 2 1/4, 4 1/16, 5 1/32 -->
  <TransientLoopMode Value="2" />       <!-- Beats loop mode: 0 Off; 1 and 2 are the two loop modes
                                             (not told apart yet) -->
  <TransientEnvelope Value="100" />     <!-- Beats: envelope, 0..100 -->
  <ComplexProFormants Value="100" />    <!-- Complex Pro: formants, 0..100 -->
  <ComplexProEnvelope Value="128" />    <!-- Complex Pro: envelope -->
  <Sync Value="true" />                 <!-- not tested -->
  <HiQ Value="true" />                  <!-- high-quality interpolation -->
  <Fade Value="true" />                 <!-- short click-free fades at the clip edges are on -->

  <Fades>                               <!-- Arrangement clips. Crossfade example: 6.3 -->
    <!--
      Fade lengths are CLIP TIME: beats on a warped clip, seconds on an unwarped one (measured at
      90 BPM, pv_fades / pv_fades_w). 0 = no fade. A fade-in runs from CurrentStart, a fade-out
      ends at CurrentEnd.
      SHAPE, gain g over the fade's fraction x (0..1), linear amplitude:
        skew 0, slope 0:   g = 3x^2 - 2x^3 (smoothstep), exact
        slope range -0.9 .. 0.9 (Live's handle stops there); with skew 0, g(0.5) = 0.5 + slope / 4
        and slope +s / -s are point mirror images. The exact law for slope or skew not 0 is open
        (App. C); measured shapes: pv_fades, pv_fade_curve_2.
    -->
    <FadeInLength Value="0" />          <!-- clip time; see above -->
    <FadeOutLength Value="0" />
    <ClipFadesAreInitialized Value="true" />  <!-- ignore -->
    <CrossfadeInState Value="0" />      <!-- 1 = this clip is the right-hand side of a crossfade (6.3) -->
    <FadeInCurveSkew Value="0" />       <!-- curve: skew = the handle moved left / right, -->
    <FadeInCurveSlope Value="0" />      <!-- slope = up / down. 0 / 0 = smoothstep -->
    <FadeOutCurveSkew Value="0" />
    <FadeOutCurveSlope Value="0" />
    <IsDefaultFadeIn Value="true" />    <!-- the edge has Live's short default fade (a split sets this
                                             on the new edges). Off when Fade is false -->
    <IsDefaultFadeOut Value="true" />
  </Fades>

  <PitchCoarse Value="0" />             <!-- transpose, semitones -->
  <PitchFine Value="0" />               <!-- detune, cents -->
  <SampleVolume Value="1" />            <!-- clip gain, LINEAR amplitude: 1 = 0 dB.
                                             dB = 20 * log10(value); 1.58489585 = +4 dB -->

  <WarpMarkers>
    <!--
      WARP MARKERS map clip beats (BeatTime) to seconds in the file (SecTime). Between two markers
      the mapping is a straight line. Use them in document order (= sorted by BeatTime); the Ids
      are creation order, not position.

      The LAST PAIR is special: Live always keeps a marker a tiny step (1/32 or 1/64 beat) after the
      last real one, only to store the tempo of the final segment. Here: 0.015625 beats in
      0.0104167 s = 1.5 beats per second = 90 BPM, the loop's own tempo.

      File position of clip beat t:
        between markers (s1, b1) and (s2, b2):  sec = s1 + (t - b1) * (s2 - s1) / (b2 - b1)
        after the last marker:   continue with the slope of the last pair
        before the first marker: continue with the slope of the first pair
        sample index = sec * DefaultSampleRate

      Example: clip beat 2 is after the last marker. Slope 0.0104167 / 0.015625 = 0.6667 s per
      beat, so 2 beats = 1.3333 s = sample 58800 of 235200.
    -->
    <WarpMarker Id="2" SecTime="0" BeatTime="0" />
    <WarpMarker Id="3" SecTime="0.0104166666666666661" BeatTime="0.015625" />
  </WarpMarkers>
  <SavedWarpMarkersForStretched />      <!-- markers kept while warp is off, to restore them later.
                                             Not used for playback -->
  <MarkersGenerated Value="false" />    <!-- ignore -->
  <IsSongTempoMaster Value="false" />   <!-- not tested -->
</AudioClip>
```

## 6.3 More examples

Each shows only the part that differs from 6.1 / 6.2.

### Loop off

From `au_split.als`: an audio clip split twice. The track holds three pieces, in document order:

```xml
<AudioClip Id="0" Time="0">   <CurrentStart Value="0" />  <CurrentEnd Value="2" />  ...
<AudioClip Id="2" Time="2">   <CurrentStart Value="2" />  <CurrentEnd Value="4" />  ...
<AudioClip Id="1" Time="4">   <CurrentStart Value="4" />  <CurrentEnd Value="4.5495416042291046" />  ...
<!-- Ids 0, 2, 1: the split gave the middle piece the next free Id. Use document order. -->
```

The middle piece:

```xml
<Loop>
  <LoopStart Value="2" />               <!-- loop off: the start marker, clip beat 2 -->
  <LoopEnd Value="4" />                 <!-- loop off: the end marker, clip beat 4 -->
  <StartRelative Value="0" />           <!-- always 0 with the loop off -->
  <LoopOn Value="false" />
  <OutMarker Value="20" />              <!-- stale; ignore -->
</Loop>
<!-- Plays clip beats 2 -> 4 once, at song beats 2 .. 4: the second half of the original clip. -->
```

### Unwarped clip

From `au_warp_off.als` (song at 120 BPM): warp turned off on a clip at song beats 0 .. 4.

```xml
<Loop>
  <LoopStart Value="0" />
  <LoopEnd Value="2" />                 <!-- was 4 (beats); now 2 = SECONDS of the file:
                                             4 beats at 120 BPM = 2 s -->
  <LoopOn Value="false" />
</Loop>
<IsWarped Value="false" />
<!--
  Clip time is now file seconds, so in the 6.1 formula u must be seconds too:
    u = seconds(x) - seconds(CurrentStart), converted with the song's tempo map (chapter 4).
  The clip no longer follows tempo changes: under a tempo ramp it still plays the file at its
  own rate (measured, pv_tempo_unw).
-->
```

### User warp markers

From `wp_markers.als`: two markers placed by hand in the 90 BPM loop.

```xml
<WarpMarkers>
  <WarpMarker Id="2" SecTime="0"                 BeatTime="0" />
  <WarpMarker Id="4" SecTime="0.659705225330225" BeatTime="0.989557837995338" />  <!-- user marker -->
  <WarpMarker Id="5" SecTime="1.333356053668556" BeatTime="2.25" />               <!-- user marker -->
  <WarpMarker Id="3" SecTime="1.354189387001889" BeatTime="2.28125" />
  <!-- Id 3 is the tempo marker from 6.2: it moved to 1/32 beat after the new last marker.
       Last pair: 0.03125 beats in 0.0208333 s = 90 BPM. Ids 2, 4, 5, 3: not in position order. -->
</WarpMarkers>
```

### Reversed clip

From `au_reverse.als`. There is no reverse flag: Live renders a new file and points the clip at it.

```xml
<RelativePathType Value="3" />
<RelativePath Value="Samples/Processed/Reverse/Freeze 2-Operator [2026-11-20 150039]-2 R.wav" />
                                        <!-- "<original file name> R.wav" -->
<!-- Loop and warp markers are mirrored to match. A reader just plays the referenced file. -->
```

### Crossfade

From `au_xfade.als`: a 1-beat crossfade across a cut at song beat 2.5. There is no crossfade element; the two
clips carry it between them.

```xml
<!-- left clip, song beats 0 .. 2.5 -->
<Fades>
  <FadeInLength Value="0" />
  <FadeOutLength Value="1" />           <!-- 1 beat -->
  <CrossfadeInState Value="0" />
  ...
</Fades>

<!-- right clip, song beats 2.5 .. 4 -->
<Fades>
  <FadeInLength Value="0" />            <!-- 0, although it fades in: -->
  <FadeOutLength Value="0" />
  <CrossfadeInState Value="1" />        <!-- marks it as the right side of the crossfade -->
  ...
</Fades>
<!-- Where it sits: see the next example -->
```

From `au_xfade_b.als` (unwarped clips at 96 BPM, a crossfade made over a 3-beat selection, 2.3 .. 3.2) and what
Live played (`pv_xfade_b`, audio probe):

```xml
<!-- left clip -->
<AudioClip Id="0" Time="0">  <CurrentStart Value="0" />  <CurrentEnd Value="9" />
  <Loop> <LoopStart Value="0" /> <LoopEnd Value="5.625" /> ... </Loop>   <!-- seconds: unwarped -->
  <Fades> <FadeOutLength Value="1.875" /> <CrossfadeInState Value="0" /> ... </Fades>
<!-- right clip -->
<AudioClip Id="1" Time="9">  <CurrentStart Value="9" />  <CurrentEnd Value="16" />
  <Loop> <LoopStart Value="0.625" /> <LoopEnd Value="5" /> ... </Loop>
  <Fades> <FadeInLength Value="0" /> <CrossfadeInState Value="1" /> ... </Fades>
<!--
  Live moved the cut to the end of the selection (beat 9). What plays:
  - The crossfade ENDS AT THE CUT. The right clip starts sounding early, by the material it has
    before its start marker (LoopStart 0.625 s = 1 beat), so from beat 8.
  - The left clip fades out over the same stretch, beat 8 .. 9: its stored 1.875 s are cut down
    to the overlap that exists (inferred from this one case).
  - Both curves are smoothstep, and the two GAINS ADD UP TO 1 (not equal power).
  au_xfade fits the same reading (1 beat before the cut at 2.5; the right clip has 2.5 beats
  before its start marker), not measured.
-->
```

### Note expression (MPE)

From `mp_pitch.als`: a pitch slide on the C3 note of 6.1.

```xml
<PerNoteEventStore>
  <EventLists>
    <PerNoteEventList Id="0" NoteId="1" CC="-2">
      <!--
        NoteId  the MidiNoteEvent this belongs to (NoteId="1" = the C3 note)
        CC      which expression:  -2 pitch     170.67 per semitone (8192 / 48: +-48 semitones)
                                   -1 pressure  0..127
                                   74 slide     0..127
        Live 11 does not send these through a MIDI port (tested with a virtual port).
      -->
      <Events>
        <PerNoteEvent TimeOffset="0.0314253454878454866" Value="0"
                      CurveControl1X="0.5" CurveControl1Y="0.5" CurveControl2X="0.5" CurveControl2Y="0.5" />
        <!-- TimeOffset: beats from the NOTE's start. Value 0 = no bend.
             CurveControl*: shape of the segment that STARTS at this point; all 0.5 = straight line -->
        <PerNoteEvent TimeOffset="1" Value="2063.88794" ... />
        <!-- 1 beat after the note start: 2063.89 / 170.67 = +12.1 semitones -->
      </Events>
    </PerNoteEventList>
  </EventLists>
</PerNoteEventStore>
```

### Clip envelope

From `sa_env.als`: in a Session audio clip, the track volume dips to -24 dB from clip beat 1 to 2.

```xml
<Envelopes>
  <Envelopes>
    <ClipEnvelope Id="0">                       <!-- Id: list position, ignore -->
      <EnvelopeTarget>
        <PointeeId Value="16136" />
        <!--
          The parameter this envelope moves. Find the element with Id="16136" among the set's
          AutomationTarget / ModulationTarget / ControllerTargets.N elements; its parent is the
          parameter. Here it is the track's own volume:
              <Volume> <Manual Value="1" /> ... <AutomationTarget Id="16136">
          On a MIDI track it can also be a MIDI controller (MidiControllers/ControllerTargets.N):
              .0 pitch bend, .1 channel pressure, .(n+2) CC n
        -->
      </EnvelopeTarget>
      <Automation>
        <Events>
          <!--
            Time   clip time (beats here)
            Value  in the parameter's stored unit: volume linear (1 = 0 dB), pan -1..1,
                   filter frequency Hz, pitch bend -8192..8191
            Id     creation counter; ignore and use document order
            Between points the value moves in a straight line, unless the event that starts the
            segment has CurveControl1X/1Y/2X/2Y attributes (a curve, chapter 9).
            Two events at one Time = a jump.
          -->
          <!-- A Session clip envelope is ABSOLUTE: while the clip plays it sets the volume and
               overrides the fader and the track's automation (pv_ce_sess, _at, _fader). Values
               are interpolated like automation (fader position for volume, 9.1) and repeat with
               the clip's loop. -->
          <FloatEvent Id="0" Time="-63072000" Value="1" />
          <!-- the "default event": its Time is a fixed far-past number. It holds the value
               BEFORE the first real point. With only one real point the envelope is constant. -->
          <FloatEvent Id="3" Time="1" Value="1" />                 <!-- at beat 1: still 0 dB ... -->
          <FloatEvent Id="1" Time="1" Value="0.06165956333" />     <!-- ... jump to -24.2 dB -->
          <FloatEvent Id="2" Time="2" Value="0.06165956333" />     <!-- at beat 2: -24.2 dB ... -->
          <FloatEvent Id="4" Time="2" Value="1" />                 <!-- ... jump back to 0 dB -->
        </Events>
        <AutomationTransformViewState>...</AutomationTransformViewState>   <!-- ignore -->
      </Automation>
      <LoopSlot><Value /></LoopSlot>            <!-- not tested -->
      <ScrollerTimePreserver>...</ScrollerTimePreserver>                   <!-- ignore -->
    </ClipEnvelope>
  </Envelopes>
</Envelopes>
```

The same element sits in arrangement clips, with one difference: there the `PointeeId` resolves to the
parameter's `ModulationTarget`, not its `AutomationTarget` (2.3), and the envelope MODULATES the parameter. From
`pv_ce_arr_neg.als` (written by hand, then played and recorded; Live kept the hand-written event Ids):

```xml
<ClipEnvelope Id="0">
  <EnvelopeTarget>
    <PointeeId Value="16137" />         <!-- the track Volume's ModulationTarget -->
  </EnvelopeTarget>
  <Automation>
    <Events>
      <!--
        Values -1 .. 1, applied on top of the current value (fader or automation):
          volume:  fader position (7.1) * (v + 1) / 2     1 = unchanged, 0 = half the fader
                                                           position (-17 dB from 0 dB), -1 = silent
          pan:     p + v                                  (pv_ce_arr_pan, pv_ce_arr_pan_neg)
        Measured with the fader at 0 dB and at -6 dB, and with constant track automation.
      -->
      <FloatEvent Id="900001" Time="-63072000" Value="-1" />
      <FloatEvent Id="900002" Time="2" Value="-1" />    <!-- silent until clip beat 2 ... -->
      <FloatEvent Id="900003" Time="10" Value="0" />    <!-- ... rising to half the fader position at 10 -->
    </Events>
    ...
```

## 6.4 Evidence

The test sets behind each statement (Appendix A has each set's parent and the change made).

| topic | test sets |
|---|---|
| position, Session vs Arrangement | md_arr, sa_arr, au_split, tl_comp, md_clip_loop, md_loop_start1, wp_double |
| loop and markers | md_clip_loop, md_start_marker, md_loop_start1, au_split, tl_comp |
| unwarped clips | au_warp_off, pv_tempo_unw (as heard under a tempo ramp) |
| loop rule as heard | pv_loop_a, pv_loop_b, pv_loop_c, pv_loop_d, md_arr_loop2 |
| warp markers | sa_clip, sa_arr, wp_seg_bpm, wp_double, wp_half, wp_markers, ext_sample, au_reverse |
| file reference | tk_rec_audio, fz_freeze, au_reverse (type 3), ext_sample (type 1), sa_clip (type 5), sa_two |
| warp modes and settings | wp_tones, wp_texture, wp_repitch, wp_complex, wp_complexpro, wp_params, wp_ram, wp_hiq_fade |
| gain, pitch | au_gain, au_pitch |
| fades, crossfade, reverse | au_fade_in, au_fade_out, au_fade_curve, au_fade_curve_2, au_fade_unw, au_split, au_xfade, au_xfade_b, au_reverse |
| fades and crossfades as heard | pv_fades, pv_fades_w, pv_fade_curve_2, pv_fade_unw, pv_xf_ref, pv_xfade_b |
| notes | md_clip, md_note_mute, md_arr |
| note expressions | mp_pitch, mp_press, mp_slide, cc_mpe, cc_mpe2 |
| bank / program | cc_bank |
| clip envelopes | sa_env, sa_env2, sa_env_clear, ce_arr, ce_cc, ce_dev, ce_midi_vol |
| clip envelopes as heard | pv_ce_sess, pv_ce_sess_at, pv_ce_sess_fader, pv_ce_arr, pv_ce_arr_at, pv_ce_arr_fader, pv_ce_arr_neg, pv_ce_arr_pan, pv_ce_arr_pan_neg |
| takes | tk_* |
| name, colour, mute, launch, signature, groove | au_name, md_clip_color, md_clip_mute, md_clip_launch, md_launch_all, md_clip_sig, gv_groove |
| follow actions | md_follow |
| Ids are not identities | au_move, au_reverse, au_split, wp_markers |

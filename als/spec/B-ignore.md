# Appendix B - Not set data

Values that hold editor state, caches or bookkeeping. A reader can skip them; a diff tool should mask them.

**Change on saves without an edit**
- `SampleRef/SourceContext/SourceContext/OriginalFileRef/FileRef@Id` on library samples: +1 on every save
  (sa_clip, sa_two, ...).
- Event `Id`s (`FloatEvent`, `EnumEvent`, `WarpMarker`): renumbered when events are touched (2.2).
- `KeyTrack@Id` in MIDI clips: renumbered by note edits (mp_*).
- `Vst3Preset@Id` and the plugin blobs: rewritten on any plugin change (10.5).
- `Backup/` files in the project folder (1.4).

**Identities that are not identities**
- List `@Id`s of clips, devices, envelopes, take lanes: re-created on moves (2.2). Track `@Id`s are the exception.
- `LomId`, `LomIdView`, `*LomId`, `*ListWrapper@LomId`: API object handles, 0 in saved sets.

**View state** (`LiveSet` level)
- `Grid`, `TimeSelection`, `SequencerNavigator`, `ViewStates`, `ViewData`, `ViewState*`, `ExpressionLanes`,
  `ContentLanes`, `IsContentSplitterOpen`, `IsExpressionSplitterOpen`, `ChooserBar`, `HighlightedTrackIndex`,
  `TrackHeaderWidth`, `VideoWindowRect`, `ShowVideoWindow`, `DetailClipKeyMidis`, `MultiClip*`, `MidiFold*`,
  `AutomationMode`, `Transport/CurrentTime`, `Transport/DrawMode`.
- `AutoColorPickerForPlayerAndGroupTracks/NextColorIndex`, `AutoColorPickerForReturnAndMasterTracks/NextColorIndex`,
  `ColorSequenceIndex`: the colour the *next* new track gets.

**View state** (tracks, clips, devices)
- `<Track>`: `IsContentSelectedInDocument`, `PreferredContentViewMode`, `TrackUnfolded` (except on groups, where it
  is still only view), `DeviceChain/AutomationLanes`, `ClipEnvelopeChooserViewState`, `VelocityDetail`,
  `ViewStateSesstionTrackWidth` (sic), `TakeLane/Height`, `AreTakeLanesFolded`.
- `<Clip>`: `ScrollerTimePreserver`, `TimeSelection`, `Grid`, `NoteEditorFold*`, `ExpressionGrid`, `LoopSlot`
  (in clip envelopes), `IsSongTempoMaster` (*not tested*).
- `<Device>`: `IsExpanded`, `IsFolded`, `ShouldShowPresetName`, `LastSelectedTimeableIndex`,
  `LastSelectedClipEnvelopeIndex`, `PluginDesc/.../WinPosX`, `WinPosY`.
- `Automation/AutomationTransformViewState`.

**Caches and bookkeeping**
- Routing `UpperDisplayString` / `LowerDisplayString` (7.3).
- `SampleRef/SourceContext` (browser entry), `BrowserContentPath`, `Onsets` (transients; Beats mode only),
  `MarkersGenerated`, `ClipFadesAreInitialized`, `HasUserOnsets` (6.11).
- `<Device>/SourceContext`, `LockedScripts`.
- `NeedRefreeze`, `NeedArrangerRefreeze`, `FreezeStart` / `FreezeEnd` outside frozen tracks.
- `SavedWarpMarkersForStretched` (only used to turn warping back on, 6.4).

**Not stored at all** (application settings): swing amount, metronome, Options > Lock Envelopes (1.3).

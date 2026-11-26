# 11 Locators

Named points on the Arrangement. The arrangement loop is separate (4.2).

**Words used in the comments.** *song beats* = beats (quarter notes) from the start of the Arrangement.
*not tested* = no test set changed it. Everything still open is collected in [Appendix C](C-open.md).

## 11.1 Locators

From `so_cue2.als`: two locators set at beats 8 and 16.5.

```xml
<LiveSet>
  ...
  <Locators>
    <Locators>
      <!--
        One Locator per marker, in CREATION order, not time order: a third locator set at beat 4
        comes last, as Locator Id 2 named "3" (so_cue_order). Sort by Time. @Id: list Id (2.2).
        Locators have no length and no colour.
      -->
      <Locator Id="0">
        <LomId Value="0" />               <!-- ignore -->
        <Time Value="8" />                <!-- song beats: beat 8 = bar 3 in 4/4 -->
        <Name Value="1" />                <!-- the name Live shows. Live's default names are "1", "2", ...
                                               in creation order; a typed name is stored as typed
                                               (so_cue_name: "Verse") -->
        <Annotation Value="" />           <!-- info text -->
        <IsSongStart Value="false" />     <!-- true = "Set Song Start Time Here" was chosen on this
                                               locator (so_cue_start): playback starts here -->
      </Locator>
      <Locator Id="1">
        <LomId Value="0" />
        <Time Value="16.5" />             <!-- beat 16.5 = bar 5, half a beat in -->
        <Name Value="2" />
        <Annotation Value="" />
        <IsSongStart Value="false" />
      </Locator>
    </Locators>
  </Locators>
```

A set without locators has an empty list: `<Locators><Locators /></Locators>` (`base.als`).

## 11.2 Evidence

| topic | test sets |
|---|---|
| position, default names | so_cue2 |
| list order = creation order | so_cue_order |
| typed name, song start | so_cue_name, so_cue_start |
| empty list | base |
| one locator | so_cue (at beat 0, not 8 as its step asked: in one script call the playhead had not moved yet; the later case so_cue2 sets the playhead in a separate call) |

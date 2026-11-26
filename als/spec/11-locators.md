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
        One Locator per marker. Here creation order and time order agree, so which one the list
        follows is not tested: sort by Time. @Id: list Id (2.2), ignore.
        Locators have no length and no colour.
      -->
      <Locator Id="0">
        <LomId Value="0" />               <!-- ignore -->
        <Time Value="8" />                <!-- song beats: beat 8 = bar 3 in 4/4 -->
        <Name Value="1" />                <!-- the name Live shows. Live's default names are "1", "2", ...
                                               in creation order. Typed names: not tested (the Live 11
                                               API cannot rename a locator) -->
        <Annotation Value="" />           <!-- info text -->
        <IsSongStart Value="false" />     <!-- the "set song start" mark; not tested -->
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
| position, default names, list order | so_cue2 |
| empty list | base |
| one locator | so_cue (at beat 0, not 8 as its step asked: in one script call the playhead had not moved yet; the later case so_cue2 sets the playhead in a separate call) |

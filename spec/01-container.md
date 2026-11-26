# 1 Container

## 1.1 File header
The first 0x14 bytes are plain:

| offset | type | field |
|---|---|---|
| 0x00 | u8 | `03` |
| 0x01 | 16 bytes | ASCII `0010111100101011` (magic) |
| 0x11 | u8 | byte order of the content: `00` little-endian (all PT 2026 sessions) |
| 0x12 | u8 | XOR type: `05` (PT 10 and later), `01` (PT 5-9) |
| 0x13 | u8 | XOR key byte, random per save |

## 1.2 Deobfuscation
Everything from 0x14 on is XORed with a 256-byte table derived from the key byte:
```
type 05: mul = 11, negate = true,  index(i) = (i >> 12) & 0xff
type 01: mul = 53, negate = false, index(i) = i & 0xff

d     = the k in 0..255 with (k * mul) & 0xff == key      (unique: mul is odd)
delta = negate ? (-d) & 0xff : d
table[j] = (j * delta) & 0xff                            for j in 0..255
plain[i] = file[i] ^ table[index(i)]                     for i >= 0x14
```
There is no checksum: Pro Tools accepts a file re-encrypted with any key byte.

## 1.3 Blocks
The decrypted content is a sequence of blocks:

| offset | type | field |
|---|---|---|
| +0 | u8 | `5A` marker |
| +1 | u16 | block type: high byte always 0, low byte 1 ... 0x39; always the same for a given content type (probably a per-type version). Not needed for reading |
| +3 | u32 | payload size *S*, counted from +7; includes the content type and all children |
| +7 | u16 | **content type**: what the block is (`2519`, `262a`, ...); the IDs in this document |
| +9 | | rest of the payload: own data and child blocks |

**Children** are not announced. To find them, scan the payload byte by byte. At every `5A`, test whether a valid
block starts there: high byte of the block type 0, end (+7 + *S*) within the parent. If one does, parse it
recursively and continue after it. Children usually follow the parent's own fields, but they can also sit
**between** them (`2519` interleaves its `251a` children with its own data, see 8.1).

**Stray `5A` bytes.** A `5A` inside raw data can look like a small valid block and produce a bogus child. Known
cases: `0002` (the index), `2036` (a MIDI volume of 90 = `5A`), `261b` (an object ID ending in `5A`), `0003` (the
UID at its end starts with `5A`, 1.7). For blocks whose layout is fully known, read the raw payload and ignore any
child found inside a fixed field. A stricter parser can keep a list of leaf blocks (blocks that never have
children).

Pro Tools itself rejects a file with a missing or misplaced `5A` marker with the message "magic ID does not
match", which is a useful hint when a written file fails to open.

## 1.4 Own payload
The **own payload** of a block is its payload with every child block (marker, header and payload) removed, the
remaining pieces joined. All offsets in this document refer to it, starting at the content type: `+0x00`/`+0x01`
= content type, `+0x02` = first data byte.

## 1.5 Top level
Every session has the same **143 top-level blocks**, whatever its content (empty lists have a count of 0). The
first one, at 0x14, has a 4-byte payload and no content type: it is the **u32 file offset of the `0002`
block**. The last two are `0003` (product and version, 1.7) and `0002` (the index, 1.6).

## 1.6 The `0002` index
A list of block positions grouped by type path. Readers can **ignore** it; a writer has to rebuild it after
any size change.
```
u16 0002
u32 entry count
entry:
  u32 depth
  depth x { u16 content type, u32 position of that level's parent block (ff ff ff ff at the top),
            u8 flag, u32 ordinal }
  u32 record count
  record: u8 01, u16 4k, u16 k, k x u32 absolute block position, 6 zero bytes
```
The grammar parses all sessions with no leftover bytes. Which type paths get an entry is not known. Adding a
track adds four entries (`2519/251a` twice, `2624/261c/261b/2627`) and extends the entries of `1015`, `1054`,
`2519` and `2624`.

## 1.7 Product and version `0003`
The second-to-last top-level block names the application that saved the file. **Check it first:** this document
describes files whose version is `2026.4.1` on `Windows`.

| offset | type | field | value in the corpus |
|---|---|---|---|
| +0x02 | u8 | | `01` |
| +0x03 | str | product / edition | `Pro Tools Studio` |
| P+0x00 | u32 | number of version components *k* | 3 |
| P+0x04 | *k* x u32 | version components | 26, 4, 1 |
| | str | version as text | `2026.4.1` |
| | u8 | | `01` |
| | str | build type | `Release` |
| | u8 | | `00` |
| | str | file type | `Pro Tools Session File` |
| | u8, u8 | | `06 01` |
| | str | platform | `Windows` |
| | u32 | | 0 |
| | u32 | unknown, varies between saves (5 ... 22), not tied to the content | |
| | u8 | | `00` |
| | ref | UID, the same in every sample (`5a c5 40 cd 00 80 31 f5`) | |

P = end of the product string. The block is 124 bytes in every sample, and all 322 sessions of the corpus hold
the same values apart from the varying u32 (*sampled*: one version, one platform). The edition string depends
on the licence (Studio here) and does not change the format (*inferred*).

## Test vectors
`noise_A`, `noise_B` (identical content, different key bytes and `0002` positions), `base`, `base_resave`;
`s_48k_24`, `cl_colour`, `cl_colour_2` (`0003`: the same version, different values of the unknown u32).
Noise: `noise_C_from_A` (reopened before saving), `noise_Bb` (residue of a deleted track).

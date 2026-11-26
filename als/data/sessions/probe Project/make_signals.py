"""Write the test signals the sets in this folder play, into Samples/Imported/ next to this script.

  python make_signals.py

The files are rebuilt byte for byte as the sets expect them (OriginalFileSize / OriginalCrc), as
32-bit float WAVs at 48 kHz with a 44-byte header:

  pr_ramp.wav   stereo, 2,880,000 frames (60 s): L = 0.5, R = 0.5 * i / 2,880,000 (frame i)
  pr_left.wav   stereo,   960,000 frames (20 s): L = 0.5, R = 0
  pr_right.wav  stereo,   960,000 frames (20 s): L = 0,   R = 0.5
  pr_mono.wav   mono,     960,000 frames (20 s): 0.5

For pr_ramp every sample tells both the gain applied (L / 0.5) and the source frame playing
(R / L * 2,880,000): the audio probes (spec chapter 0, data/probes/) recorded Live playing it.
Python 3 standard library only.
"""
import array
import calendar
import os
import struct
import sys

RATE = 48000
MTIME = calendar.timegm((2026, 11, 26, 12, 0, 0))   # the sets' LastModDate


def wav(path, channels, frames, sample):
    """sample(i) -> tuple of channel values for frame i"""
    data = array.array("f")
    for i in range(frames):
        data.extend(sample(i))
    if sys.byteorder != "little":
        data.byteswap()
    body = data.tobytes()
    head = (b"RIFF" + struct.pack("<I", 36 + len(body)) + b"WAVEfmt "
            + struct.pack("<IHHIIHH", 16, 3, channels, RATE, RATE * channels * 4, channels * 4, 32)
            + b"data" + struct.pack("<I", len(body)))
    with open(path, "wb") as f:
        f.write(head + body)
    os.utime(path, (MTIME, MTIME))
    print("wrote", path)


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Samples", "Imported")
    os.makedirs(out, exist_ok=True)
    n = 2880000
    wav(os.path.join(out, "pr_ramp.wav"), 2, n, lambda i: (0.5, 0.5 * i / n))
    wav(os.path.join(out, "pr_left.wav"), 2, 960000, lambda i: (0.5, 0.0))
    wav(os.path.join(out, "pr_right.wav"), 2, 960000, lambda i: (0.0, 0.5))
    wav(os.path.join(out, "pr_mono.wav"), 1, 960000, lambda i: (0.5,))


if __name__ == "__main__":
    main()

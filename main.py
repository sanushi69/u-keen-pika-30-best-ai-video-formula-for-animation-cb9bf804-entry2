#!/usr/bin/env python3
"""Entry 2 for 'Best AI Video Formula for Animation' (make.fun).

Writes the SOUND-FIRST CUT formula to /output/entry.txt.
The formula records the soundtrack before any picture is generated,
then generates video to fit the locked audio timeline.
"""
import os
from pathlib import Path

ENTRY = (
    "SOUND-FIRST CUT \u2014 Milo & the Rain Lantern. 1) Record sound BEFORE any picture. "
    "Milo's voice: Fish Audio clone 'MiloWarm', one voice, all lines. Score: one Suno piano "
    "track, 72 BPM, C major, 45s; rain loop -18dB under dialogue. 2) Cut the audio timeline: "
    "S1 0-12s, S2 12-26s, S3 26-45s. 3) Generate video TO the audio: Hailuo image-to-video, "
    "subject reference = Milo sheet (small orange tabby, big green eyes, blue knitted scarf), "
    "seed 90210, 9:16, 24fps, Pixar-style 3D, motion 4/10. Scene prompt = [MILO SHEET + seed "
    "90210] + [action] + [audio beat it must land on]. S1: Milo walks through gentle rain, "
    "lantern unlit, paws land on piano beats. S2: lantern ignites warm gold on the bar-2 "
    "downbeat, rain turns to sparkles. S3: friends gather under one big umbrella as the chorus "
    "swells. Passport on every prompt: MILO|90210|MiloWarm|72BPM|Pixar3D. Check: each frame vs "
    "the golden frame; scarf or eyes drifted = regenerate, same seed. Edit: DaVinci Resolve, "
    "lock audio, clips on beats, one LUT."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-1000 chars.
    encoded = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1-1000"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_bytes(encoded)
    print(f"wrote {path} ({len(ENTRY)} chars, {len(encoded)} bytes)")


if __name__ == "__main__":
    main()

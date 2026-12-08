#!/usr/bin/env python3
"""Write the Milo Animation Formula entry (entry.txt, 1-1000 chars)."""
import os

TEXT = """THE MILO FORMULA - Milo the Orange Cat and the Rain Lantern.

LOCKED CHARACTER (paste verbatim every scene): Milo, orange tabby, white ear-tip, green eyes, red scarf; lantern, amber glow, left paw, same size.

TEMPLATE: "[LOCKED CHARACTER] + [SCENE], rainy night, amber light, slow push-in."

SCENES (1280x720, 24fps, seed 4242, CFG 7): 1 Rainy Street - wet lane, lantern swinging, amber puddles. 2 Alley Shelter - shakes rain off; hum rises. 3 Old Bridge - rain eases; light on water. 4 Lantern Glow - lifts lantern, street warms amber; green eyes in flame.

SOUND (same bed, all scenes): rain -18dB, lantern hum 220Hz -30dB, piano in A minor, no dialogue; one whisper, Scene 4.

WORKFLOW: Midjourney (--cref, seed 4242) -> Runway Gen-4/Kling 2.1, motion 5 -> DaVinci grade, teal shadows, amber highlights -> H.264 24fps.

NEGATIVE: no extra legs, fur change, second cat, text, flicker. QC: each cut - same scarf, ear-tip, lantern; hum never drops; re-render drift with the locked block.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip()
    count = len(text)
    print(f"character count: {count}")
    assert 1 <= count <= 1000, f"entry length {count} outside 1-1000"
    scenes = ["Rainy Street", "Alley Shelter", "Old Bridge", "Lantern Glow"]
    missing = [s for s in scenes if s not in text]
    assert not missing, f"missing scenes: {missing}"
    print(f"scene count: {len(scenes)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {path}")


if __name__ == "__main__":
    main()

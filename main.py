#!/usr/bin/env python3
"""He brought a marching band to a glass dome.

A frantic twin-bell alarm clock throws its whole body into waking
an impossibly sleepy orange cat: sprinting, screaming, blasting a
trumpet, banging a drum and crashing cymbals all at once in a warm
dawn bedroom (rumpled coral bed, nightstand lamp, round sunrise
window, rug, slippers, plants). The cat sleeps blissfully inside a
clear glass cake dome on a cushion, eyes shut, serene smile, soft
snore bubble at its nose, completely untouched by the noise.
No text anywhere in the picture. The 1024x1024 picture ships beside
this file as base64 text (picture.b64) and is written
deterministically to /output/entry.png, stdlib only.
Scene breakdown lives in SCENE.md beside this file.
Gate: whole JPEG, 1024x1024, well under the 1 MiB cap.
"""
import base64
import os


def picture_bytes():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "picture.b64"), "r", encoding="ascii") as f:
        return base64.b64decode(f.read().strip())


def main():
    picture = picture_bytes()
    if not picture.startswith(b"\xff\xd8\xff"):
        raise ValueError("picture.b64 does not hold a JPEG picture")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(picture)


if __name__ == "__main__":
    main()

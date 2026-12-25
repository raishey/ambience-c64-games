#!/usr/bin/env python3
# Copyright (c) 2026 Steve Hebert
# SPDX-License-Identifier: MIT
"""Build the C64 Games ambience pack.

Takes the 28 selected 3:4 (864x1152) C64 game scene images, scales each to
1536x2048 and centers it on a 2048x2048 canvas.

- Scenes 1-6 (painted scenes): Lanczos scaling, with the left/right edges
  extended (mirrored, softly blurred, fading to the edge colour), exactly as
  in the Retro Computing pack, so the side strips blend seamlessly during
  parallax/carousel swipes while the full 3:4 artwork shows uncropped on the
  480x640 Callback 8020.
- Scenes 8-9 (Beach-Head classic C64 captures): nearest-neighbour scaling to
  keep the 1983 C64 pixel art crisp, centered on solid side strips in the
  colour of the image's dark surround (its top-left pixel).
- Boulder Dash (v1.2.0): the modern retro version replaces the original
  painted scene, using the same Lanczos + mirrored, softened side strips.
- Boulder Dash (C64) (v1.2.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark espresso surround
  (its top-left pixel), like the classic Beach-Head captures.
- Bruce Lee (v1.3.0): the modern retro version replaces the original painted
  scene, using the same Lanczos + mirrored, softened side strips.
- Bruce Lee (C64) (v1.3.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark surround (its
  top-left pixel), like the classic Boulder Dash capture.
- Fort Apocalypse (v1.4.0): modern retro scene, same Lanczos + mirrored,
  softened side strips as scenes 1-6.
- Fort Apocalypse (C64) (v1.4.0): classic C64 capture, nearest-neighbour
  scaling, centered on solid side strips in the colour of its dark surround
  (its top-left pixel), like the classic Bruce Lee capture.
- Archon (v1.5.0): modern retro scene, same Lanczos + mirrored, softened
  side strips as scenes 1-6.
- Archon (C64) (v1.5.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark surround (its
  top-left pixel), like the classic Fort Apocalypse capture.
- Pitstop (v1.6.0): modern retro scene, same Lanczos + mirrored, softened
  side strips as scenes 1-6.
- Pitstop (C64) (v1.6.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark surround (its
  top-left pixel), like the classic Archon capture.
- Raid over Moscow (v1.7.0): modern retro scene, same Lanczos + mirrored,
  softened side strips as scenes 1-6.
- Raid over Moscow (C64) (v1.7.0): classic C64 capture, nearest-neighbour
  scaling, centered on solid side strips in the colour of its dark surround
  (its top-left pixel), like the classic Pitstop capture.
- Karateka (v1.8.0): modern retro scene, same Lanczos + mirrored, softened
  side strips as scenes 1-6.
- Karateka (C64) (v1.8.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark surround (its
  top-left pixel), like the classic Raid over Moscow capture.
- Commando (v1.9.0): modern retro scene, same Lanczos + mirrored, softened
  side strips as scenes 1-6.
- Commando (C64) (v1.9.0): classic C64 capture, nearest-neighbour scaling,
  centered on solid side strips in the colour of its dark surround (its
  top-left pixel), like the classic Karateka capture.
- Impossible Mission (C64), The Last Ninja (C64), Bubble Bobble (C64) and
  Turrican (C64) (v1.11.0): classic C64 captures, nearest-neighbour scaling,
  centered on solid side strips in the colour of their dark surround (their
  top-left pixel), like the classic Commando capture. Each is listed right
  after its modern retro scene, so all 14 pairs are grouped together.
- Scenes 10-11 (Beach-Head modern retro versions): same Lanczos + mirrored,
  softened side strips as scenes 1-6.

Usage: python3 generate_c64_games_pack.py [SOURCE_DIR]
"""
import json
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
AMB_DIR = os.path.join(ROOT, "ambiences")
SRC_DIR = sys.argv[1] if len(sys.argv) > 1 else "/workspace/c64-game-concepts"
SIZE = 2048
SAFE_W = 1536
SIDE = (SIZE - SAFE_W) // 2          # 256
TS = "2026-12-25T09:00:00"

THEMES = [
    dict(slug="c64-impossible-mission", displayName="Impossible Mission", src="01-impossible-mission.png", hl="#00E5FF"),
    dict(slug="c64-impossible-mission-classic", displayName="Impossible Mission (C64)", src="impossible-mission/01-impossible-mission-classic.png", hl="#7CD3CD", pixel=True, sides="corner", ts="2026-12-25T16:21:00"),
    dict(slug="c64-last-ninja", displayName="The Last Ninja", src="02-last-ninja.png", hl="#FF3B30"),
    dict(slug="c64-last-ninja-classic", displayName="The Last Ninja (C64)", src="last-ninja/01-last-ninja-classic.png", hl="#AFF8A6", pixel=True, sides="corner", ts="2026-12-25T16:21:00"),
    dict(slug="c64-boulder-dash", displayName="Boulder Dash", src="boulder-dash/02-boulder-dash-modern.png", hl="#EEDFCA", ts="2026-12-25T09:41:00"),
    dict(slug="c64-boulder-dash-classic", displayName="Boulder Dash (C64)", src="boulder-dash/01-boulder-dash-classic.png", hl="#FFFF8F", pixel=True, sides="corner", ts="2026-12-25T09:41:00"),
    dict(slug="c64-bruce-lee", displayName="Bruce Lee", src="bruce-lee/02-bruce-lee-modern.png", hl="#F3C343", ts="2026-12-25T14:05:00"),
    dict(slug="c64-bruce-lee-classic", displayName="Bruce Lee (C64)", src="bruce-lee/01-bruce-lee-classic.png", hl="#FFFF8C", pixel=True, sides="corner", ts="2026-12-25T14:05:00"),
    dict(slug="c64-bubble-bobble", displayName="Bubble Bobble", src="05-bubble-bobble.png", hl="#38D9FF"),
    dict(slug="c64-bubble-bobble-classic", displayName="Bubble Bobble (C64)", src="bubble-bobble/01-bubble-bobble-classic.png", hl="#E3E76E", pixel=True, sides="corner", ts="2026-12-25T16:21:00"),
    dict(slug="c64-turrican", displayName="Turrican", src="06-turrican.png", hl="#FF6B00"),
    dict(slug="c64-turrican-classic", displayName="Turrican (C64)", src="turrican/01-turrican-classic.png", hl="#3C39A9", pixel=True, sides="corner", ts="2026-12-25T16:21:00"),
    dict(slug="c64-beach-head-aa-classic", displayName="Beach-Head: Air Attack (C64)", src="beach-head/01-beach-head-anti-aircraft.png", hl="#84C5CC", pixel=True, sides="corner", ts="2026-12-25T09:30:00"),
    dict(slug="c64-beach-head-fortress-classic", displayName="Beach-Head: Fortress (C64)", src="beach-head/04-beach-head-fortress.png", hl="#D5DF7C", pixel=True, sides="corner", ts="2026-12-25T09:30:00"),
    dict(slug="c64-beach-head-aa-modern", displayName="Beach-Head: Air Attack", src="beach-head/01b-beach-head-anti-aircraft-modern.png", hl="#00E5FF", ts="2026-12-25T09:30:00"),
    dict(slug="c64-beach-head-fortress-modern", displayName="Beach-Head: Fortress", src="beach-head/04b-beach-head-fortress-modern.png", hl="#FF9F1C", ts="2026-12-25T09:30:00"),
    dict(slug="c64-fort-apocalypse", displayName="Fort Apocalypse", src="fort-apocalypse/02-fort-apocalypse-modern.png", hl="#B79BE0", ts="2026-12-25T14:40:00"),
    dict(slug="c64-fort-apocalypse-classic", displayName="Fort Apocalypse (C64)", src="fort-apocalypse/01-fort-apocalypse-classic.png", hl="#A397FF", pixel=True, sides="corner", ts="2026-12-25T14:40:00"),
    dict(slug="c64-archon", displayName="Archon", src="archon/02-archon-modern.png", hl="#F2D685", ts="2026-12-25T15:05:00"),
    dict(slug="c64-archon-classic", displayName="Archon (C64)", src="archon/01-archon-classic.png", hl="#E3E76E", pixel=True, sides="corner", ts="2026-12-25T15:05:00"),
    dict(slug="c64-pitstop", displayName="Pitstop", src="pitstop/02-pitstop-modern.png", hl="#D9BE6C", ts="2026-12-25T15:20:00"),
    dict(slug="c64-pitstop-classic", displayName="Pitstop (C64)", src="pitstop/01-pitstop-classic.png", hl="#D0DC71", pixel=True, sides="corner", ts="2026-12-25T15:20:00"),
    dict(slug="c64-raid-over-moscow", displayName="Raid over Moscow", src="raid-over-moscow/02-raid-over-moscow-modern.png", hl="#D0BE68", ts="2026-12-25T15:30:00"),
    dict(slug="c64-raid-over-moscow-classic", displayName="Raid over Moscow (C64)", src="raid-over-moscow/01-raid-over-moscow-classic.png", hl="#3931A5", pixel=True, sides="corner", ts="2026-12-25T15:30:00"),
    dict(slug="c64-karateka", displayName="Karateka", src="karateka/02-karateka-modern.png", hl="#D7CDD6", ts="2026-12-25T15:40:00"),
    dict(slug="c64-karateka-classic", displayName="Karateka (C64)", src="karateka/01-karateka-classic.png", hl="#7F7DF4", pixel=True, sides="corner", ts="2026-12-25T15:40:00"),
    dict(slug="c64-commando", displayName="Commando", src="commando/02-commando-modern.png", hl="#3C39A9", ts="2026-12-25T16:05:00"),
    dict(slug="c64-commando-classic", displayName="Commando (C64)", src="commando/01-commando-classic.png", hl="#838383", pixel=True, sides="corner", ts="2026-12-25T16:05:00"),
]


def rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32)


def hx(c):
    return "#FF" + "".join(f"{int(round(float(v))):02X}" for v in np.clip(c, 0, 255))


def extend_sides(art):
    """art: float32 HxWx3 of size SAFE_W x SIZE. Returns 2048x2048."""
    h, w, _ = art.shape
    out = np.zeros((h, SIZE, 3), dtype=np.float32)
    out[:, SIDE:SIDE + w] = art
    left_m = art[:, :SIDE][:, ::-1]
    right_m = art[:, w - SIDE:][:, ::-1]

    def blur(a, r):
        return np.asarray(Image.fromarray(np.clip(a + 0.5, 0, 255).astype(np.uint8)).filter(
            ImageFilter.GaussianBlur(r)), dtype=np.float32)
    left_b = blur(left_m, 18)
    right_b = blur(right_m, 18)
    dl = (SIDE - 1 - np.arange(SIDE, dtype=np.float32)) / (SIDE - 1)   # 1 at outer edge, 0 at seam
    dr = np.arange(SIDE, dtype=np.float32) / (SIDE - 1)                 # 0 at seam, 1 at outer edge
    left_edge_col = left_m[:, :24].mean(axis=1, keepdims=True)
    right_edge_col = right_m[:, -24:].mean(axis=1, keepdims=True)

    def vsmooth(col, r=40):
        im = Image.fromarray(np.clip(np.repeat(col, 8, axis=1) + 0.5, 0, 255).astype(np.uint8))
        return np.asarray(im.filter(ImageFilter.GaussianBlur(r)), dtype=np.float32)[:, :1]
    left_edge_col = vsmooth(left_edge_col)
    right_edge_col = vsmooth(right_edge_col)
    for name, m, b, d, col in (("L", left_m, left_b, dl, left_edge_col),
                               ("R", right_m, right_b, dr, right_edge_col)):
        wb = np.clip(d / 0.35, 0, 1)[None, :, None]
        strip = m * (1 - wb) + b * wb
        wf = np.clip((d - 0.25) / 0.75, 0, 1)
        wf = (wf * wf * (3 - 2 * wf))[None, :, None] * 0.85
        strip = strip * (1 - wf) + col * wf
        if name == "L":
            out[:, :SIDE] = strip
        else:
            out[:, SIDE + w:] = strip
    return out


def black_sides(art_img, color=(0, 0, 0)):
    """Center a SAFE_W x SIZE image on a solid-colour 2048x2048 canvas."""
    out = Image.new("RGB", (SIZE, SIZE), tuple(color))
    out.paste(art_img, (SIDE, 0))
    return out


def derive(hl, art):
    h = rgb(hl)
    secondary = h * 0.72
    lum = art.mean(axis=2)
    sel = lum.reshape(-1) < np.percentile(lum, 25)
    if not sel.any():
        # mostly-black pixel art: the strict comparison can be empty
        sel = lum.reshape(-1) <= np.percentile(lum, 25)
    dark = art.reshape(-1, 3)[sel].mean(axis=0)
    overlay = dark * 0.55
    dimmer = h * 0.28 + overlay * 0.72
    bg = h * 0.42 + overlay * 0.58
    glow = h * 0.55 + overlay * 0.45
    return dict(secondaryHighlightColor=hx(secondary), highlightBackgroundColor=hx(bg),
                highlightDimmerColor=hx(dimmer), overlayBackgroundColor=hx(overlay),
                backgroundGlowColor=hx(glow))


def preview_sheet(paths):
    """Contact sheet of the full 2048x2048 wallpapers with the 3:4 safe area outlined."""
    cols = 4
    rows = (len(paths) + cols - 1) // cols
    tile = 384
    sheet = Image.new("RGB", (cols * tile, rows * tile), (0, 0, 0))
    d = ImageDraw.Draw(sheet)
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
    for i, (slug, p) in enumerate(paths):
        im = Image.open(p).convert("RGB").resize((tile, tile), Image.LANCZOS)
        row = i // cols
        in_row = min(cols, len(paths) - row * cols)
        x = (i % cols) * tile + (cols - in_row) * tile // 2   # center a short last row
        y = row * tile
        sheet.paste(im, (x, y))
        sx = int(round(SIDE * tile / SIZE))
        ex = int(round((SIDE + SAFE_W) * tile / SIZE))
        d.line([(x + sx, y), (x + sx, y + tile)], fill=(200, 30, 30), width=1)
        d.line([(x + ex, y), (x + ex, y + tile)], fill=(200, 30, 30), width=1)
        d.text((x + 6, y + tile - 20), slug, font=font, fill=(235, 235, 235))
    sheet.save(os.path.join(ROOT, "preview-sheet.png"), optimize=True)


def main():
    os.makedirs(AMB_DIR, exist_ok=True)
    paths = []
    for t in THEMES:
        slug = t["slug"]
        src = Image.open(os.path.join(SRC_DIR, t["src"])).convert("RGB")
        assert src.size == (864, 1152), (slug, src.size)
        if t.get("pixel"):
            art_img = src.resize((SAFE_W, SIZE), Image.NEAREST)
            if t.get("sides") == "corner":
                full_img = black_sides(art_img, src.getpixel((0, 0)))
            else:
                full_img = black_sides(art_img)
        else:
            art_img = src.resize((SAFE_W, SIZE), Image.LANCZOS)
            full = extend_sides(np.asarray(art_img, dtype=np.float32))
            full_img = Image.fromarray(np.clip(full + 0.5, 0, 255).astype(np.uint8), "RGB")
        art = np.asarray(art_img, dtype=np.float32)
        d = os.path.join(AMB_DIR, slug)
        os.makedirs(os.path.join(d, "images"), exist_ok=True)
        out = os.path.join(d, "images", f"{slug}.jpg")
        full_img.save(out, "JPEG", quality=92, subsampling=0, optimize=True)
        paths.append((slug, out))
        colors = derive(t["hl"], art)
        meta = {
            "displayName": t["displayName"],
            "wallpaper": f"{slug}.jpg",
            "primaryColor": "#FFFFFFFF",
            "secondaryColor": "#B0FFFFFF",
            "highlightColor": "#FF" + t["hl"].lstrip("#").upper(),
            "secondaryHighlightColor": colors["secondaryHighlightColor"],
            "highlightBackgroundColor": colors["highlightBackgroundColor"],
            "highlightDimmerColor": colors["highlightDimmerColor"],
            "overlayBackgroundColor": colors["overlayBackgroundColor"],
            "backgroundGlowColor": colors["backgroundGlowColor"],
            "colorScheme": "lightondark",
            "favorite": True,
            "version": 3,
            "timestamp": t.get("ts", TS),
        }
        with open(os.path.join(d, f"{slug}.ambience"), "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=4, ensure_ascii=False)
            f.write("\n")
        print("wrote", slug)
    preview_sheet(paths)
    print("wrote preview-sheet.png")


if __name__ == "__main__":
    main()

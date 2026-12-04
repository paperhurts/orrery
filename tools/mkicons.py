#!/usr/bin/env python3
"""Home-screen icons, drawn from the same mark as the inline SVG favicon in index.html.

That favicon is a 64-unit tile: sky fill, a ring (rx 27, ry 8, stroke 3) tilted 18 degrees, and a
sun of radius 13 over it. Phones will not take an SVG for the home screen, so this redraws the mark
as PNGs at the sizes they ask for.

usage: python tools/mkicons.py
"""
import math
import os

from PIL import Image, ImageDraw

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
OUT = os.path.join(ROOT, "icons")

SKY, RING, SUN = (4, 6, 12), (236, 230, 214), (244, 160, 78)
TILT = math.radians(-18)
SS = 8  # draw this many times too big, then scale down, for smooth edges


def mark(size, scale=1.0):
    """The mark on a full-bleed square of sky. scale shrinks the art about the centre."""
    n = size * SS
    u = n / 64 * scale  # one favicon unit, in oversized pixels
    c = n / 2
    im = Image.new("RGB", (n, n), SKY)
    d = ImageDraw.Draw(im)
    # The ring is a band 3 units wide: fill out to its outer edge, then cut the inner edge back to
    # sky. Each edge is the ellipse pushed 1.5 units along its normal, which is what a stroke is.
    ct, st = math.cos(TILT), math.sin(TILT)
    outer, inner = [], []
    for i in range(720):
        t = 2 * math.pi * i / 720
        x, y = 27 * math.cos(t), 8 * math.sin(t)
        nx, ny = 8 * math.cos(t), 27 * math.sin(t)
        k = 1.5 / math.hypot(nx, ny)
        for edge, s in ((outer, k), (inner, -k)):
            ex, ey = (x + nx * s) * u, (y + ny * s) * u
            edge.append((c + ex * ct - ey * st, c + ex * st + ey * ct))
    d.polygon(outer, fill=RING)
    d.polygon(inner, fill=SKY)
    d.ellipse((c - 13 * u, c - 13 * u, c + 13 * u, c + 13 * u), fill=SUN)
    return im.resize((size, size), Image.LANCZOS)


def rounded(im, radius):
    """The plain ("any") icon: the favicon's rounded tile, transparent outside."""
    size = im.size[0]
    n = size * SS
    mask = Image.new("L", (n, n), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, n - 1, n - 1), radius=radius * SS, fill=255)
    out = im.convert("RGBA")
    out.putalpha(mask.resize((size, size), Image.LANCZOS))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    # iOS rounds the corners itself and shows transparency as black, so this one is full bleed
    mark(180).save(os.path.join(OUT, "apple-touch-icon.png"), optimize=True)
    # Android may crop a maskable icon to a circle 80% of its width, so the art is drawn smaller
    mark(512, 0.86).save(os.path.join(OUT, "maskable-512.png"), optimize=True)
    for size in (512, 192):
        rounded(mark(size), size * 14 / 64).save(os.path.join(OUT, f"icon-{size}.png"), optimize=True)
    print("icons written to icons/")


main()

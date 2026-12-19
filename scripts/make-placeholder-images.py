#!/usr/bin/env python3
"""Generate placeholder artwork for Meerkat Updates (pure stdlib, no deps).

Writes abstract desert scenes as PNGs into assets/images/, which Hugo then
converts to WebP and resizes for the responsive srcset pipeline.
Dev-only tool: run once from the site root, or via `make images` style usage.
"""
import math
import os
import struct
import zlib

W, H = 1280, 720
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "images")


def write_png(path, px):
    stride = W * 3
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw.extend(px[y * stride:(y + 1) * stride])

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        out += struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)
        return out

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)
    print(f"wrote {os.path.relpath(path)} ({os.path.getsize(path) // 1024} KB)")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def make_scene(name, sky_top, sky_bot, sun, sun_x, sun_y, sun_r, dunes, figure=None):
    px = bytearray(W * H * 3)

    # Sky gradient (row slices, fast).
    for y in range(H):
        row = bytes(lerp(sky_top, sky_bot, y / H)) * W
        px[y * W * 3:(y + 1) * W * 3] = row

    # Sun with soft edge.
    for y in range(max(0, sun_y - sun_r - 2), min(H, sun_y + sun_r + 2)):
        for x in range(max(0, sun_x - sun_r - 2), min(W, sun_x + sun_r + 2)):
            d = math.hypot(x - sun_x, y - sun_y)
            if d <= sun_r:
                a = min(1.0, (sun_r - d) / (sun_r * 0.3))
                i = (y * W + x) * 3
                for k in range(3):
                    px[i + k] = int(px[i + k] + (sun[k] - px[i + k]) * a)

    # Dune layers, back to front. Each: (base_y, amp, freq, phase, color[, bump]).
    for layer in dunes:
        base_y, amp, freq, phase, color = layer[:5]
        bump = layer[5] if len(layer) > 5 else None  # (cx, width, height)
        cb = bytes(color)
        tops = []
        for x in range(W):
            yy = base_y + amp * math.sin(x * freq + phase) + amp * 0.5 * math.sin(x * freq * 2.7 + phase * 1.3)
            if bump:
                cx, bw, bh = bump
                yy -= bh * math.exp(-(((x - cx) / bw) ** 2))
            tops.append(max(0, min(H, int(yy))))
        for y in range(H):
            i = y * W * 3
            for x in range(W):
                if tops[x] <= y:
                    px[i:i + 3] = cb
                    i += 3

    # Optional standing figure silhouette (the sentry).
    if figure:
        fx, base_y, neck_y, head_y, head_r, color = figure
        cb = bytes(color)
        for y in range(max(0, head_y - head_r - 1), min(H, head_y + head_r + 2)):
            for x in range(max(0, fx - head_r - 2), min(W, fx + head_r + 3)):
                if math.hypot(x - fx, y - head_y) <= head_r:
                    i = (y * W + x) * 3
                    px[i:i + 3] = cb
        for y in range(neck_y, base_y):
            t = (y - neck_y) / max(1, base_y - neck_y)
            w = int(10 + 9 * math.sin(math.pi * min(1.0, t * 1.15)))
            for x in range(max(0, fx - w), min(W, fx + w + 1)):
                i = (y * W + x) * 3
                px[i:i + 3] = cb
        # Tail: thin curve hanging down behind.
        for s in range(40):
            t = s / 39.0
            x = int(fx + 8 + 22 * t * t)
            y = int(base_y - 12 + 46 * t)
            if 0 <= x < W - 2 and 0 <= y < H:
                i = (y * W + x) * 3
                px[i:i + 3] = cb
                px[i + 3:i + 6] = cb

    os.makedirs(OUT, exist_ok=True)
    write_png(os.path.join(OUT, name), px)


# Bright morning (welcome article)
make_scene(
    "welcome.png",
    sky_top=(255, 238, 205), sky_bot=(255, 206, 140),
    sun=(255, 250, 232), sun_x=980, sun_y=150, sun_r=70,
    dunes=[
        (430, 46, 0.0060, 0.8, (233, 186, 120)),
        (510, 54, 0.0045, 2.4, (214, 158, 92)),
        (600, 60, 0.0035, 4.2, (185, 123, 62)),
    ],
)

# Sunset with a sentry on a mound (sentry article)
make_scene(
    "sentry.png",
    sky_top=(122, 74, 98), sky_bot=(255, 171, 92),
    sun=(255, 232, 170), sun_x=640, sun_y=430, sun_r=95,
    dunes=[
        (470, 40, 0.0060, 1.2, (122, 82, 60)),
        (545, 48, 0.0045, 3.0, (92, 60, 45)),
        (620, 52, 0.0035, 5.1, (62, 42, 32), (640, 150, 90)),
    ],
    figure=(640, 540, 448, 424, 15, (40, 28, 22)),
)

# Cool morning (site article)
make_scene(
    "site.png",
    sky_top=(206, 230, 244), sky_bot=(255, 238, 210),
    sun=(255, 252, 240), sun_x=300, sun_y=140, sun_r=55,
    dunes=[
        (440, 44, 0.0055, 0.5, (203, 186, 148)),
        (520, 50, 0.0040, 2.0, (176, 155, 116)),
        (605, 56, 0.0030, 3.8, (146, 124, 90)),
    ],
)
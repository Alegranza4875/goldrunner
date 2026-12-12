# Draws the GoldRunner icon and splash screens for @capacitor/assets.
import os
from PIL import Image, ImageDraw
os.makedirs("assets", exist_ok=True)
BG, GOLD = (15, 13, 10), (242, 193, 78)

def mark(size, scale, bg):
    im = Image.new("RGBA", (size, size), bg)
    d = ImageDraw.Draw(im)
    s = size * scale / 64.0
    o = size * (1 - scale) / 2
    pts = [(14, 44), (28, 22), (38, 34), (50, 18)]
    pts = [(o + x * s, o + y * s) for x, y in pts]
    w = max(2, int(6 * s))
    d.line(pts, fill=GOLD, width=w, joint="curve")
    for p in (pts[0], pts[-1]):
        d.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2], fill=GOLD)
    return im

mark(1024, 0.9, BG + (255,)).save("assets/icon-only.png")
mark(1024, 0.62, (0, 0, 0, 0)).save("assets/icon-foreground.png")
Image.new("RGBA", (1024, 1024), BG + (255,)).save("assets/icon-background.png")
sp = Image.new("RGBA", (2732, 2732), BG + (255,))
sp.alpha_composite(mark(700, 0.9, (0, 0, 0, 0)), (1016, 1016))
sp.save("assets/splash.png"); sp.save("assets/splash-dark.png")
print("icons ready")

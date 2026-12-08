"""Generate favicon files from the client's logo mark (navy + blue on a white tile).
Run: python3 build/make_favicons.py  (needs Pillow). Outputs to the site root.
The mark's polygons match images/logo-mark.svg (viewBox 0 0 924 1024).
A white tile keeps the dark navy readable in both light and dark browser tabs."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
TILE, NAVY, BLUE = "#FFFFFF", "#0A1A3D", "#0077FA"
VW, VH = 924, 1024
NAVY_POLYS = [
    [(30, 350), (755, 64), (528, 329), (206, 454), (206, 575), (30, 769)],
    [(4, 951), (248, 614), (474, 511), (917, 4), (917, 321)],
    [(442, 739), (579, 641), (727, 724), (919, 1019)],
]
BLUE_POLYS = [[(727, 534), (917, 393), (919, 1019), (727, 724)]]


def _d(polys):
    return "".join("M" + " ".join(f"{x} {y}" for x, y in p) + "Z" for p in polys)


# Mark is 22/32 of the tile tall, centred.
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
       f'<rect width="32" height="32" rx="8" fill="{TILE}"/>'
       f'<g transform="translate({(32 - 22 * VW / VH) / 2:.3f} 5) scale({22 / VH:.6f})">'
       f'<path fill="{NAVY}" d="{_d(NAVY_POLYS)}"/><path fill="{BLUE}" d="{_d(BLUE_POLYS)}"/></g></svg>\n')


def draw(size, rounded=True, mark=22 / 32):
    s = 8  # supersample
    big = size * s
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    radius = big * 8 / 32 if rounded else 0
    d.rounded_rectangle([0, 0, big - 1, big - 1], radius=radius, fill=TILE)
    scale = big * mark / VH
    ox, oy = (big - VW * scale) / 2, (big - VH * scale) / 2
    for polys, colour in ((NAVY_POLYS, NAVY), (BLUE_POLYS, BLUE)):
        for p in polys:
            d.polygon([(ox + x * scale, oy + y * scale) for x, y in p], fill=colour)
    return img.resize((size, size), Image.LANCZOS)


def main():
    (ROOT / "favicon.svg").write_text(SVG)
    draw(32, mark=26 / 32).save(ROOT / "favicon-32x32.png")
    draw(16, mark=28 / 32).save(ROOT / "favicon-16x16.png")
    draw(180, rounded=False, mark=0.6).convert("RGB").save(ROOT / "apple-touch-icon.png")  # iOS rounds it itself
    draw(192).save(ROOT / "icon-192.png")
    draw(512).save(ROOT / "icon-512.png")
    draw(512, rounded=False, mark=0.56).save(ROOT / "icon-maskable-512.png")  # inside the maskable safe zone
    draw(256, mark=26 / 32).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


if __name__ == "__main__":
    main()

"""Generate favicon files from the navbar logo mark (lime arrow on ink square).
Run: python3 build/make_favicons.py  (needs Pillow). Outputs to the site root."""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
INK, LIME = "#111111", "#C8F031"
# Navbar mark: 32px box, 20px icon centred, icon path in a 24-unit viewBox.
ARROW = [(5, 19), (12, 5), (19, 19), (12, 15)]
SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
       '<rect width="32" height="32" rx="8" fill="#111111"/>'
       '<g transform="translate(6 6) scale(.8333)"><path d="M5 19 12 5l7 14-7-4-7 4Z" fill="#C8F031"/></g></svg>\n')


def draw(size, rounded=True):
    s = 8  # supersample
    big = size * s
    img = Image.new("RGBA", (big, big), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    radius = big * 8 / 32 if rounded else 0
    d.rounded_rectangle([0, 0, big - 1, big - 1], radius=radius, fill=INK)
    unit = big / 32
    pts = [((6 + x * 20 / 24) * unit, (6 + y * 20 / 24) * unit) for x, y in ARROW]
    d.polygon(pts, fill=LIME)
    return img.resize((size, size), Image.LANCZOS)


def main():
    (ROOT / "favicon.svg").write_text(SVG)
    draw(32).save(ROOT / "favicon-32x32.png")
    draw(16).save(ROOT / "favicon-16x16.png")
    draw(180, rounded=False).convert("RGB").save(ROOT / "apple-touch-icon.png")  # iOS rounds it itself
    draw(192).save(ROOT / "icon-192.png")
    draw(512).save(ROOT / "icon-512.png")
    draw(512, rounded=False).save(ROOT / "icon-maskable-512.png")
    draw(256).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])


if __name__ == "__main__":
    main()

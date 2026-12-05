"""Génère la pochette de Derrière l'écran (3000 x 3000, JPEG, RVB) sans ressource externe."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N = 3000
y, x = np.mgrid[0:N, 0:N] / N
c1, c2 = np.array([18, 10, 38]), np.array([6, 40, 52])
t = (y * 0.7 + x * 0.3)[..., None]
im = Image.fromarray((c1 + (c2 - c1) * t).clip(0, 255).astype('uint8'), 'RGB')
# halo derrière le téléphone
glow = Image.new('L', (N, N), 0)
ImageDraw.Draw(glow).ellipse([850, 250, 2150, 1650], fill=140)
glow = glow.filter(ImageFilter.GaussianBlur(240))
im = Image.composite(Image.new('RGB', (N, N), (255, 90, 120)), im, glow.point(lambda v: v * 0.4))
d = ImageDraw.Draw(im)
pink, cyan, pale = (255, 96, 128), (80, 220, 230), (240, 240, 250)
# téléphone
d.rounded_rectangle([1140, 330, 1860, 1640], radius=110, outline=pale, width=34)
d.rounded_rectangle([1400, 390, 1600, 430], radius=20, fill=pale)
# fil sans fin : cartes qui défilent dans l'écran
for k, yy in enumerate([520, 800, 1080, 1360]):
    d.rounded_rectangle([1230, yy, 1770, yy + 220], radius=36, fill=(60, 50, 95) if k != 1 else pink)
    d.ellipse([1270, yy + 50, 1390, yy + 170], fill=pale if k != 1 else (255, 220, 230))
    d.rounded_rectangle([1430, yy + 70, 1720, yy + 105], radius=16, fill=(120, 110, 160))
    d.rounded_rectangle([1430, yy + 130, 1640, yy + 160], radius=14, fill=(120, 110, 160))
# cœur « j'aime » qui s'échappe, et loupe (on regarde derrière)
def coeur(cx, cy, r, fill):
    d.ellipse([cx - r, cy - r, cx, cy], fill=fill); d.ellipse([cx, cy - r, cx + r, cy], fill=fill)
    d.polygon([(cx - r, cy - r * 0.45), (cx + r, cy - r * 0.45), (cx, cy + r * 1.05)], fill=fill)
coeur(2080, 560, 120, pink)
d.ellipse([700, 1080, 1060, 1440], outline=cyan, width=40)
d.line([(1010, 1390), (1160, 1540)], fill=cyan, width=60)
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def centre(txt, yy, font, fill):
    w = d.textlength(txt, font=font)
    d.text(((N - w) / 2, yy), txt, font=font, fill=fill)
centre("Derrière", 1760, ImageFont.truetype(bold, 330), (255, 255, 255))
centre("l'écran", 2110, ImageFont.truetype(bold, 330), pink)
centre("Comment les réseaux sociaux sont conçus", 2530, ImageFont.truetype(reg, 110), pale)
centre("et ce qu'ils font vraiment aux ados", 2670, ImageFont.truetype(reg, 110), pale)
out = sys.argv[1] if len(sys.argv) > 1 else 'cover.jpg'
im.save(out, 'JPEG', quality=88)
print(out)

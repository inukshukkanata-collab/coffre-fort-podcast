"""Génère la pochette de Productiv'IA (3000 x 3000, JPEG, RVB) sans ressource externe."""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N = 3000
y, x = np.mgrid[0:N, 0:N] / N
# dégradé diagonal : bleu nuit -> violet -> corail discret
c1, c2, c3 = np.array([12, 20, 48]), np.array([72, 38, 140]), np.array([236, 112, 99])
t = (x * 0.55 + y * 0.45)
img = np.where(t[..., None] < 0.6, c1 + (c2 - c1) * (t[..., None] / 0.6), c2 + (c3 - c2) * ((t[..., None] - 0.6) / 0.4))
im = Image.fromarray(img.clip(0, 255).astype('uint8'), 'RGB')
glow = Image.new('L', (N, N), 0)
gd = ImageDraw.Draw(glow)
cx, cy = 1500, 1080
gd.ellipse([cx - 620, cy - 620, cx + 620, cy + 620], fill=150)
glow = glow.filter(ImageFilter.GaussianBlur(220))
im = Image.composite(Image.new('RGB', (N, N), (255, 214, 120)), im, glow.point(lambda v: v * 0.45))
d = ImageDraw.Draw(im)
# cinq « étincelles » en arc : les cinq outils du jour
for k in range(5):
    a = math.pi * (0.9 + 1.2 * k / 4)
    px, py = cx + 470 * math.cos(a), cy + 470 * math.sin(a)
    r = 95 if k == 2 else 70
    pts = []
    for j in range(8):
        rr = r if j % 2 == 0 else r * 0.32
        aa = j * math.pi / 4 - math.pi / 2
        pts.append((px + rr * math.cos(aa), py + rr * math.sin(aa)))
    d.polygon(pts, fill=(255, 236, 190))
# éclair central (productivité)
s = 1.0
bolt = [(1560, 760), (1330, 1130), (1480, 1130), (1410, 1420), (1680, 1010), (1520, 1010), (1610, 760)]
d.polygon(bolt, fill=(255, 255, 255))
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def centre(txt, yy, font, fill):
    w = d.textlength(txt, font=font)
    d.text(((N - w) / 2, yy), txt, font=font, fill=fill)
centre("Productiv'IA", 1800, ImageFont.truetype(bold, 380), (255, 255, 255))
centre("5 outils d'IA par jour", 2290, ImageFont.truetype(reg, 150), (255, 240, 225))
centre("cas d'usage concrets · sources vérifiées", 2490, ImageFont.truetype(reg, 118), (255, 225, 205))
out = sys.argv[1] if len(sys.argv) > 1 else 'cover.jpg'
im.save(out, 'JPEG', quality=88)
print(out)

"""Génère la pochette de Deal'IA (3000 x 3000, JPEG, RVB) sans ressource externe."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N = 3000
y, x = np.mgrid[0:N, 0:N] / N
# dégradé vertical : bleu nuit profond -> bleu ardoise
c1, c2 = np.array([8, 18, 32]), np.array([24, 52, 78])
t = (y * 0.75 + x * 0.25)[..., None]
im = Image.fromarray((c1 + (c2 - c1) * t).clip(0, 255).astype('uint8'), 'RGB')
# halo doré derrière le graphique
glow = Image.new('L', (N, N), 0)
ImageDraw.Draw(glow).ellipse([700, 350, 2300, 1650], fill=120)
glow = glow.filter(ImageFilter.GaussianBlur(260))
im = Image.composite(Image.new('RGB', (N, N), (216, 180, 90)), im, glow.point(lambda v: v * 0.35))
d = ImageDraw.Draw(im)
gold, pale = (216, 180, 90), (240, 222, 170)
# fines lignes de grille
for k in range(6):
    yy = 520 + k * 200
    d.line([(620, yy), (2380, yy)], fill=(40, 70, 98), width=6)
# cinq barres croissantes (les cinq outils du jour) et courbe de création de valeur
base_y, w = 1520, 210
hs = [300, 430, 560, 760, 980]
pts = []
for k, h in enumerate(hs):
    x0 = 720 + k * 330
    d.rounded_rectangle([x0, base_y - h, x0 + w, base_y], radius=28, fill=gold if k == 4 else (58, 96, 128))
    pts.append((x0 + w / 2, base_y - h - 90))
d.line(pts, fill=pale, width=26, joint='curve')
for p in pts:
    d.ellipse([p[0] - 34, p[1] - 34, p[0] + 34, p[1] + 34], fill=pale)
# flèche finale
(ax, ay), (ex, ey) = pts[-2], pts[-1]
v = np.array([ex - ax, ey - ay]); v = v / np.linalg.norm(v); nrm = np.array([-v[1], v[0]])
tip = np.array([ex, ey]) + v * 190; b = np.array([ex, ey]) + v * 40
d.line([(ex, ey), tuple(b)], fill=pale, width=26)
d.polygon([tuple(tip), tuple(b + nrm * 80), tuple(b - nrm * 80)], fill=pale)
d.line([(620, base_y + 8), (2380, base_y + 8)], fill=pale, width=10)
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def centre(txt, yy, font, fill):
    w = d.textlength(txt, font=font)
    d.text(((N - w) / 2, yy), txt, font=font, fill=fill)
centre("Deal'IA", 1760, ImageFont.truetype(bold, 470), (255, 255, 255))
centre("L'IA au service des transactions et des PME", 2340, ImageFont.truetype(reg, 118), pale)
centre("capital-investissement · rachats · conseils · direction", 2520, ImageFont.truetype(reg, 100), (190, 205, 220))
centre("Canada", 2700, ImageFont.truetype(bold, 100), gold)
out = sys.argv[1] if len(sys.argv) > 1 else 'cover.jpg'
im.save(out, 'JPEG', quality=88)
print(out)

"""Génère la pochette de Local'IA (3000 x 3000, JPEG, RVB) sans ressource externe."""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
N = 3000
y, x = np.mgrid[0:N, 0:N] / N
c1, c2 = np.array([4, 22, 20]), np.array([10, 48, 44])
t = (y * 0.6 + x * 0.4)[..., None]
im = Image.fromarray((c1 + (c2 - c1) * t).clip(0, 255).astype('uint8'), 'RGB')
glow = Image.new('L', (N, N), 0)
ImageDraw.Draw(glow).ellipse([700, 200, 2300, 1700], fill=150)
glow = glow.filter(ImageFilter.GaussianBlur(260))
im = Image.composite(Image.new('RGB', (N, N), (95, 224, 181)), im, glow.point(lambda v: v * 0.35))
d = ImageDraw.Draw(im)
mint, pale, amber = (95, 224, 181), (235, 245, 242), (255, 196, 92)
# ordinateur portable
d.rounded_rectangle([900, 520, 2100, 1300], radius=60, outline=pale, width=34)
d.polygon([(760, 1330), (2240, 1330), (2340, 1430), (660, 1430)], fill=pale)
# puce au centre de l'écran, reliée par des pistes
d.rounded_rectangle([1320, 720, 1680, 1080], radius=40, fill=mint)
for k in range(5):
    o = 760 + k * 70
    d.line([(1220, o), (1320, o)], fill=mint, width=18); d.line([(1680, o), (1780, o)], fill=mint, width=18)
    d.line([(o + 600, 620), (o + 600, 720)], fill=mint, width=18); d.line([(o + 600, 1080), (o + 600, 1180)], fill=mint, width=18)
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
reg = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
d.text((1500, 900), "IA", font=ImageFont.truetype(bold, 170), fill=(6, 30, 26), anchor='mm')
# cadenas : les données restent sur le Mac
d.rounded_rectangle([2230, 380, 2530, 620], radius=30, fill=amber)
d.arc([2280, 230, 2480, 450], 180, 360, fill=amber, width=40)
d.rectangle([2280, 335, 2320, 400], fill=amber); d.rectangle([2440, 335, 2480, 400], fill=amber)
d.ellipse([2360, 460, 2400, 500], fill=(6, 30, 26))
def centre(txt, yy, font, fill):
    w = d.textlength(txt, font=font)
    d.text(((N - w) / 2, yy), txt, font=font, fill=fill)
centre("Local'IA", 1680, ImageFont.truetype(bold, 400), (255, 255, 255))
centre("Votre assistant IA, 100 % sur votre Mac", 2250, ImageFont.truetype(reg, 118), pale)
centre("Vos données ne sortent pas", 2420, ImageFont.truetype(reg, 118), mint)
out = sys.argv[1] if len(sys.argv) > 1 else 'cover.jpg'
im.save(out, 'JPEG', quality=88)
print(out)

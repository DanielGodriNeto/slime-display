"""Fundos estáticos de Z1, Z2, K1, K2, K3 (mockup v5): moldura, rótulos e logos. Relógio, título, progresso, botões e EQ são do firmware."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'themes')
FONT = os.path.join(HERE, '..', 'fonts')
W, H = 480, 320


def fnt(name, px):
    return ImageFont.truetype(os.path.join(FONT, name), px)


def logo(key, w, fill=None):
    im = Image.open(os.path.join(HERE, key + '.png')).convert('RGBA')
    im = im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)
    if fill:
        a = im.getchannel('A')
        im = Image.new('RGBA', im.size, fill)
        im.putalpha(a)
    return im


def paste(c, im, x, y):
    c.paste(im, (x, y), im)


def text(d, xy, s, font, fill, anchor='ls'):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)


def grid(c, col, alpha):
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    o = ImageDraw.Draw(ov)
    for x in range(0, W, 24):
        o.line([(x, 0), (x, H)], fill=col + (alpha,))
    for y in range(0, H, 24):
        o.line([(0, y), (W, y)], fill=col + (alpha,))
    c.alpha_composite(ov)


def hazard(d, y, h, a, b):
    d.rectangle([0, y, W, y + h], fill=b)
    for x in range(-h * 2, W + h, h * 2):
        d.polygon([(x, y + h), (x + h, y), (x + h * 1.5, y), (x + h * .5, y + h)], fill=a)


def z1():
    c = Image.new('RGBA', (W, H), '#000000')
    d = ImageDraw.Draw(c)
    d.rectangle([8, 8, 471, 311], outline='#9a9a9a', width=1)
    f = fnt('Exo2.ttf', 13)
    for y, s in ((9, 'VALUTECH  ·  WALKIE TALKIE'), (116, 'AGORA TOCANDO')):
        d.rectangle([9, y, 470, y + 20], fill='#3a3a3a')
        text(d, (18, y + 14), s, f, '#c8c8c8')
    d.rectangle([24, 188, 455, 199], outline='#9a9a9a', width=1)
    text(d, (456, 286), 'VOL', f, '#b0b0b0', 'rs')
    return c


def z2():
    G, D, DK = '#1aff80', '#0c8a45', '#04170c'
    c = Image.new('RGBA', (W, H), '#2a2b20')
    d = ImageDraw.Draw(c)
    d.rectangle([6, 6, 473, 313], fill='#4a4b3e')
    d.rectangle([6, 6, 473, 8], fill='#8c8d7c')
    d.rectangle([6, 6, 8, 313], fill='#8c8d7c')
    d.rectangle([6, 311, 473, 313], fill='#26271e')
    d.rectangle([471, 6, 473, 313], fill='#26271e')
    for x, y in ((16, 16), (464, 16), (16, 304), (464, 304)):
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill='#a4a58e')
        d.line([(x - 4, y), (x + 4, y)], fill='#26271e')
    text(d, (240, 24), 'VAULT-TEC  ·  RADIO MODEL 91.5', fnt('Michroma-Regular.ttf', 8), '#c4c5ac', 'ms')
    d.rectangle([28, 34, 451, 191], fill='#0a0b07')
    d.rectangle([32, 38, 447, 187], fill=DK)
    for y in range(38, 188, 3):
        d.line([(32, y), (447, y)], fill='#0b2a17')
    f = fnt('Exo2.ttf', 11)
    for i, s in enumerate(('STAT', 'INV', 'DATA', 'MAP', 'RADIO')):
        x = 40 + i * 66
        if i == 4:
            d.rectangle([x, 42, x + 61, 57], fill=G)
        text(d, (x + 31, 55), s, f, DK if i == 4 else '#22c46a', 'ms')
    d.line([(40, 62), (439, 62)], fill=D)
    return c


def k1():
    yl, bk = '#f5d90a', '#0b0b0c'
    c = Image.new('RGBA', (W, H), bk)
    d = ImageDraw.Draw(c)
    hazard(d, 0, 14, yl, bk)
    hazard(d, H - 14, 14, yl, bk)
    paste(c, logo('mil', 64), 24, 20)
    text(d, (100, 52), 'INTERNATIONAL ARMAMENTS', fnt('Michroma-Regular.ttf', 10), '#b4b48e')
    text(d, (456, 44), 'SN 7731-AX', fnt('Michroma-Regular.ttf', 9), '#b4b48e', 'rs')
    d.rectangle([24, 168, 455, 201], fill='#1c1c18', outline=yl, width=2)
    return c


def k23(third):
    MB, LT = '#2a35a8', '#8fa0ff'
    c = Image.new('RGBA', (W, H), MB if third else '#0d0f1c')
    d = ImageDraw.Draw(c)
    grid(c, (143, 160, 255) if third else (90, 105, 230), 46 if third else 40)
    d = ImageDraw.Draw(c)
    if third:
        d.polygon([(300, 0), (W, 0), (W, 266), (240, 266)], fill='#1f2890')
        d.rectangle([0, 0, W, 6], fill='#fff')
        d.rectangle([0, 10, W, 12], fill='#0b0d3a')
        for x, y, sx in ((10, 18, 1), (470, 18, -1)):
            d.line([(x, y + 16), (x, y), (x + sx * 16, y)], fill='#c8ceff', width=3)
        d.line([(368, 16), (368, 116)], fill=LT)
        paste(c, logo('mt_word', 190), 24, 22)
        paste(c, logo('mt_badge86', 86), 378, 16)
        d.rectangle([24, 150, 363, 177], fill='#0b0d3a')
        d.rectangle([0, 266, W, H], fill='#fcee09')
        d.rectangle([0, 266, W, 268], fill='#0b0b0c')
        text(d, (20, 284), 'LOGO-TYPE →', fnt('Michroma-Regular.ttf', 9), '#0b0b0c')
        text(d, (20, 308), 'MAX-TAC', fnt('Exo2.ttf', 20), '#0b0b0c')
    else:
        d.rectangle([0, 0, W, 5], fill=MB)
        d.rectangle([0, H - 6, W, H], fill=MB)
        d.rectangle([0, 6, W, 7], fill='#0b0d3a')
        for x, y, sx, sy in ((12, 16, 1, 1), (468, 16, -1, 1), (12, 304, 1, -1), (468, 304, -1, -1)):
            d.line([(x, y + sy * 22), (x, y), (x + sx * 22, y)], fill=LT, width=3)
        paste(c, logo('mt_word', 150), 26, 24)
        text(d, (26, 66), 'NCPD  ·  MAXIMUM TACTICAL', fnt('Michroma-Regular.ttf', 9), '#aab0e8')
        d.line([(350, 24), (350, 224)], fill=MB)
        paste(c, logo('mt_badge', 100), 368, 24)
        m = fnt('Michroma-Regular.ttf', 9)
        text(d, (418, 176), 'NCPD', m, '#aab0e8', 'ms')
        text(d, (418, 192), 'CODE: PSYCHO', m, LT, 'ms')
        d.rectangle([26, 166, 325, 195], fill='#0b0d1c', outline=MB, width=2)
    return c


if __name__ == '__main__':
    for key, im in (('z1', z1()), ('z2', z2()), ('k1', k1()), ('k2', k23(False)), ('k3', k23(True))):
        im.convert('RGB').save(os.path.join(OUT, key, 'bg.png'))
        print('ok', key)

# Fundo estático da capa N1 (Death Note): moldura, cantos e texto fixo. Relógio, título, artista, progresso e botões vêm do firmware.
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 480, 320
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_SERIF_BOLD = 'C:/Windows/Fonts/timesbd.ttf'
BLACK = (6, 6, 6)
STRIPE = (10, 10, 10)
SILVER = (207, 207, 207)
FRAME = (90, 90, 90)
GREY = (138, 138, 138)
SUB = (122, 122, 122)


def corner(d, x, y, sx, sy):
    d.line([(x, y + sy * 22), (x, y), (x + sx * 22, y)], fill=SILVER, width=2)
    cx, cy = x + sx * 8, y + sy * 8
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=SILVER)


def background():
    img = Image.new('RGB', (W, H), BLACK)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 3):
        d.line([(x, 0), (x, H - 1)], fill=STRIPE)
    d.rectangle([14, 14, 466, 306], outline=FRAME, width=1)
    for x, y, sx, sy in ((20, 20, 1, 1), (460, 20, -1, 1), (20, 300, 1, -1), (460, 300, -1, -1)):
        corner(d, x, y, sx, sy)
    d.text((240, 52), 'DEATH NOTE', font=ImageFont.truetype(FONT_SERIF_BOLD, 26), fill=SILVER, anchor='ms')
    d.text((240, 68), 'How to use it', font=ImageFont.truetype(FONT_SERIF_BOLD, 11), fill=SUB, anchor='ms')
    for i in range(4):
        x = 40 + 104 * i
        d.rectangle([x, 226, x + 94, 256], outline=GREY, width=1)
    return img


if __name__ == '__main__':
    background().save(os.path.join(HERE, 'bg.png'))
    print('fundo gerado em', os.path.join(HERE, 'bg.png'))

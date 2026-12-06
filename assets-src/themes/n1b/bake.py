# Fundo estático da Capa do caderno vermelha (N1b): fundo listrado, moldura, cantos, textos fixos e contornos dos botões.
# Relógio, título, artista, progresso, equalizador e ícones dos botões ficam por conta do firmware.
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 480, 320
HERE = os.path.dirname(os.path.abspath(__file__))
SERIF_BOLD = 'C:/Windows/Fonts/timesbd.ttf'
BG = (6, 6, 6)
STRIPE = (10, 10, 10)
FRAME = (90, 90, 90)
RED = (179, 32, 42)
TEXT = (207, 207, 207)
SUB = (122, 122, 122)
BUTTON = (138, 138, 138)
BUTTON_X0, BUTTON_STEP, BUTTON_W, BUTTON_Y, BUTTON_H = 40, 104, 94, 226, 30


def corner(d, x, y, sx, sy):
    d.line([(x, y + sy * 22), (x, y), (x + sx * 22, y)], fill=RED, width=2)
    cx, cy = x + sx * 8, y + sy * 8
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=RED)


def bake():
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    for x in range(0, W, 3):
        d.line([(x, 0), (x, H - 1)], fill=STRIPE)
    d.rectangle([14, 14, 466, 306], outline=FRAME, width=1)
    for x, y, sx, sy in ((20, 20, 1, 1), (460, 20, -1, 1), (20, 300, 1, -1), (460, 300, -1, -1)):
        corner(d, x, y, sx, sy)
    title_font = ImageFont.truetype(SERIF_BOLD, 26)
    sub_font = ImageFont.truetype(SERIF_BOLD, 11)
    d.text((240, 52), 'DEATH NOTE', font=title_font, fill=TEXT, anchor='ms')
    d.text((240, 68), 'How to use it', font=sub_font, fill=SUB, anchor='ms')
    d.rectangle([150, 74, 329, 74], fill=RED)
    for i in range(4):
        x = BUTTON_X0 + i * BUTTON_STEP
        active = i == 1
        d.rectangle([x, BUTTON_Y, x + BUTTON_W, BUTTON_Y + BUTTON_H],
                    outline=RED if active else BUTTON, width=2 if active else 1)
    return img


if __name__ == '__main__':
    out = os.path.join(HERE, 'bg.png')
    bake().save(out)
    print('fundo gerado em', out)

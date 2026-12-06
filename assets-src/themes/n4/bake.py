# Fundo estático N4 (Light / Kira): moldura, kanji e texto fixo; relógio, título, artista, progresso e botões vêm do firmware.
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 480, 320
HERE = os.path.dirname(os.path.abspath(__file__))
FD = 'C:/Windows/Fonts/'
SERIF_BD = FD + 'timesbd.ttf'
JP = FD + 'msgothic.ttc'
BG = (0x0c, 0x07, 0x06)
RED = (0xc0, 0x26, 0x1f)
CREAM = (0xef, 0xe3, 0xcf)
BTN = (0x6a, 0x56, 0x48)
KANJI = '新世界神'


def rect(d, x, y, w, h, fill):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill)


def main():
    img = Image.new('RGB', (W, H), BG)
    d = ImageDraw.Draw(img)
    rect(d, 0, 0, W, 8, RED)
    rect(d, 0, H - 8, W, 8, RED)
    kanji = ImageFont.truetype(JP, 34, index=0)
    for i, ch in enumerate(KANJI):
        d.text((447, 50 + i * 37), ch, font=kanji, fill=RED, anchor='ms')
    d.text((28, 50), 'KIRA', font=ImageFont.truetype(SERIF_BD, 26), fill=CREAM, anchor='ls')
    rect(d, 28, 56, 150, 1, RED)
    for i in range(4):
        x = 28 + i * 106
        d.rectangle([x, 228, x + 97, 259], outline=RED if i == 1 else BTN, width=2)
    img.save(os.path.join(HERE, 'bg.png'))
    print('bg.png', img.size)


if __name__ == '__main__':
    main()

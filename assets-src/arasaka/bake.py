# Fundo estático Arasaka (A1, A2). Só a camada fixa (moldura, logo, textos fixos); ícones e dinâmico ficam no firmware.
import base64
import io
import os
import re
from PIL import Image, ImageDraw, ImageFont

W, H = 480, 320
HERE = os.path.dirname(os.path.abspath(__file__))
MOCKUP = os.path.join(HERE, '..', '..', 'docs', 'temas-jogos-v5.html')
OUT = HERE
FD = 'C:/Windows/Fonts/'
MICH = os.path.join(HERE, '..', 'fonts', 'Michroma-Regular.ttf')  # Google Fonts (OFL), mesma do mockup
ARIAL_BD = FD + 'arialbd.ttf'
JP = FD + 'msgothic.ttc'
SYM = FD + 'seguisym.ttf'
RED = (0xe0, 0x1b, 0x24)
BLK = (0x0a, 0x0a, 0x0a)


def font(path, size, index=0):
    return ImageFont.truetype(path, size, index=index)


def text(d, xy, s, f, fill, anchor='ls'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def stretch_text(img, xy, s, f, fill, sx):
    """Texto esticado na horizontal (sx vezes), com o topo do traço em xy."""
    l, t, r, b = ImageDraw.Draw(Image.new('L', (1, 1))).textbbox((0, 0), s, font=f)
    tmp = Image.new('RGBA', (r - l, b - t), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((-l, -t), s, font=f, fill=fill + (255,))
    tmp = tmp.resize((round(tmp.width * sx), tmp.height), Image.LANCZOS)
    img.alpha_composite(tmp, xy)


def ara_b64():
    m = re.search(r'"ara": "data:image/png;base64,([A-Za-z0-9+/=]+)"', open(MOCKUP, encoding='utf8').read())
    return m.group(1)


def logo(img, x, y, h, tint=None):
    src = Image.open(io.BytesIO(base64.b64decode(ara_b64()))).convert('RGBA')
    w = round(src.width * h / src.height)
    lg = src.resize((w, h), Image.LANCZOS)
    if tint:
        solid = Image.new('RGBA', lg.size, tint + (255,))
        solid.putalpha(lg.getchannel('A'))
        lg = solid
    img.alpha_composite(lg, (x, y))


def a1():
    img = Image.new('RGBA', (W, H), (8, 8, 8, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 43, H], fill=RED)
    # texto vertical "A R A S A K A CORPORATION", lido de baixo para cima
    tf = font(ARIAL_BD, 16)
    tmp = Image.new('RGBA', (320, 24), (0, 0, 0, 0))
    ImageDraw.Draw(tmp).text((160, 12), 'A R A S A K A   C O R P O R A T I O N',
                             font=tf, fill=(8, 8, 8, 255), anchor='mm')
    tmp = tmp.rotate(90, expand=True)
    img.alpha_composite(tmp, (22 - tmp.width // 2, H // 2 - tmp.height // 2))
    jp = font(JP, 24)
    text(d, (90, 40), '荒坂', jp, RED)
    text(d, (90, 58), '127.0.0.1  //  AUDIO.NODE-07', font(MICH, 9), (122, 122, 122))
    logo(img, 418, 14, 46)
    d.rectangle([70, 158, 455, 158], fill=RED)
    # segmentos vazios da barra de progresso (o preenchido vem do firmware)
    # mesma conta do firmware: x + i * largura // 60 (largura 386, bloco de 4 px, y 212..219)
    for i in range(60):
        x = 70 + i * 386 // 60
        d.rectangle([x, 212, x + 3, 219], fill=(42, 11, 13))
    # caixas dos botões de mídia (mesmas coordenadas do pc/themes/a1.py)
    for i in range(4):
        x = 70 + i * 98
        d.line([(x + 10, 232), (x + 88, 232), (x + 88, 254), (x, 254), (x, 242), (x + 10, 232)],
               fill=RED, width=2)
    return img.convert('RGB')


def a2():
    img = Image.new('RGBA', (W, H), (200, 20, 28, 255))
    d = ImageDraw.Draw(img)
    for y in range(0, H, 3):
        d.rectangle([0, y, W, y], fill=(189, 17, 25))
    logo(img, 206, 22, 36, tint=(242, 242, 242))
    d.rectangle([24, 22, 455, 22], fill=BLK)
    stretch_text(img, (24, 30), 'ARASAKA', font(MICH, 22), BLK, 1.0)
    text(d, (456, 46), '荒坂', font(JP, 20), BLK, 'rs')
    d.rectangle([24, 160, 455, 193], fill=BLK)
    d.rectangle([24, 222, 455, 227], fill=(122, 11, 16))
    for i in range(4):
        d.rectangle([24 + i * 110, 252, 24 + i * 110 + 99, 287], fill=BLK)
    return img.convert('RGB')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    a1().save(os.path.join(OUT, 'A1_bg.png'))
    a2().save(os.path.join(OUT, 'A2_bg.png'))
    print('fundos gerados em', OUT)

"""Fundo estÃ¡tico N3 (L real gigante): fundo preto, imagem do L e vÃ©u escuro. RelÃ³gio, textos, progresso e botÃµes vÃªm do firmware."""
import base64
import io
import os
import re

from PIL import Image

W, H = 480, 320
HERE = os.path.dirname(os.path.abspath(__file__))
MOCKUP = os.path.join(HERE, '..', '..', '..', 'docs', 'temas-jogos-v5.html')
L_X, L_Y, L_W = 322, 130, 140
L_ALPHA = 0.9
VEIL = 0.25


def l_image():
    html = open(MOCKUP, encoding='utf8').read()
    m = re.search(r'"L": "data:image/png;base64,([A-Za-z0-9+/=]+)"', html)
    return Image.open(io.BytesIO(base64.b64decode(m.group(1)))).convert('RGBA')


def bake():
    img = Image.new('RGBA', (W, H), (0, 0, 0, 255))
    src = l_image()
    lg = src.resize((L_W, round(L_W * src.height / src.width)), Image.LANCZOS)
    lg.putalpha(lg.getchannel('A').point(lambda a: round(a * L_ALPHA)))
    img.alpha_composite(lg, (L_X, L_Y))
    img.alpha_composite(Image.new('RGBA', (W, H), (0, 0, 0, round(255 * VEIL))))
    return img.convert('RGB')


if __name__ == '__main__':
    bake().save(os.path.join(HERE, 'bg.png'))
    print('bg.png gerado')

"""Imagem de fundo -> vaga da placa: paleta de 256 cores RGB565 (512 bytes) + índices 480x320, completada até SLOT_BYTES."""
from PIL import Image

W, H = 480, 320
SLOT_BYTES = 0x26000
BLACK_LIFT, GAMMA = 24, 0.8  # a tela da placa tem pouco contraste: o preto sobe para ~#181818 e os tons escuros clareiam


def cover(im):
    """Corta a imagem para 480x320 (cover, centralizada)."""
    im = im.convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    left, top = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((left, top, left + W, top + H))


def lift(im):
    table = [round(BLACK_LIFT + (255 - BLACK_LIFT) * (v / 255) ** GAMMA) for v in range(256)]
    return im.point(table * 3)


def to_slot(im, dither=False):
    """Bytes da vaga. `dither=True` para fotos; arte chapada fica mais limpa sem."""
    im = lift(cover(im))
    q = im.quantize(256, method=Image.Quantize.MEDIANCUT,
                    dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE)
    pal = q.getpalette()[:768] + [0] * 768
    pal565 = bytearray()
    for i in range(256):
        r, g, b = pal[i * 3:i * 3 + 3]
        pal565 += ((r & 0xF8) << 8 | (g & 0xFC) << 3 | b >> 3).to_bytes(2, 'little')
    data = bytes(pal565) + q.tobytes()
    return data + bytes(SLOT_BYTES - len(data))

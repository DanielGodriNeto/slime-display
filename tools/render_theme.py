"""Desenha o tema como a placa desenha (firmware no simulador do PC): python render_theme.py <saida> [CHAVE ...]
Gera <saida>/<CHAVE>.png no mesmo instante do mockup v5 (21:48:07, 1:19 / 3:45, tocando)."""
import os
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', 'pc'), HERE]
import layout  # noqa: E402
import themes  # noqa: E402
from slot_image import SLOT_BYTES, to_slot  # noqa: E402
from theme_bg import BG, path  # noqa: E402

HOST = os.path.join(HERE, '..', 'firmware', 'host')
SCRIPT = ['S 0', 'T 21:48:07', 'N 1|79|225|I Really Want to Stay at Your House|Rosa Walton', 'V 7',
          'E 345678987654321234567898']


def photos_bin(keys):
    """Só as vagas dos temas pedidos; as outras ficam apagadas (0xFF)."""
    slots = {themes.THEMES[k].SLOT: k for k in keys if k in BG and os.path.exists(path(k))}
    data = bytearray(b'\xff' * (SLOT_BYTES * (max(slots) + 1)))
    for slot, k in slots.items():
        data[slot * SLOT_BYTES:(slot + 1) * SLOT_BYTES] = to_slot(Image.open(path(k)), BG[k][1])
    return bytes(data)


def render(key, out_dir, bin_path):
    theme = themes.THEMES[key]
    script = os.path.join(out_dir, f'{key}.txt')
    lines = SCRIPT + layout.wire(theme.build(), '') + [f'G {theme.SLOT}', '@wait 1500']
    open(script, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    ppm = os.path.join(out_dir, f'{key}.ppm')
    subprocess.run([os.path.join(HOST, 'slime_host.exe'), bin_path, script, ppm], check=True, capture_output=True)
    Image.open(ppm).convert('RGB').save(os.path.join(out_dir, f'{key}.png'))
    os.remove(ppm)


if __name__ == '__main__':
    out = sys.argv[1]
    keys = sys.argv[2:] or [m.KEY for m in themes.MODULES if m.KEY in BG]
    os.makedirs(out, exist_ok=True)
    bin_path = os.path.join(out, 'photos.bin')
    open(bin_path, 'wb').write(photos_bin(keys))
    for k in keys:
        render(k, out, bin_path)
        print('ok', k)

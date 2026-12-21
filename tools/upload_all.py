"""Envia o fundo de todos os temas para a placa: python upload_all.py [COM5]  (feche o SlimeDisplay antes)."""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, '..', 'pc'), HERE]
import themes  # noqa: E402
from photo_tool import upload  # noqa: E402
from theme_bg import BG, path  # noqa: E402

port = sys.argv[1] if len(sys.argv) > 1 else 'COM5'
for m in themes.MODULES:
    if m.KEY in BG and os.path.exists(path(m.KEY)):
        upload(m.SLOT, path(m.KEY), port, BG[m.KEY][1])

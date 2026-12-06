"""Foto 1 do template (slot 11): relógio, título, artista, progresso e botões vêm do firmware."""
from layout import photo_layout

KEY, TITLE, SLOT = 'P1', 'Foto 1', 11


def build():
    els = photo_layout('#8fe3d0')
    for el in els:
        if el['type'] == 'clock':
            el.update(x=100, scale=3)
        elif el['type'] == 'title':
            el.update(y=212, scale=1)
        elif el['type'] == 'artist':
            el.update(y=240, main='#ffffff', accent='#ffffff')
    return els

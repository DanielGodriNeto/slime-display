"""Foto 4 do template (slot 14): relógio, título, artista, progresso e botões vêm do firmware."""
from layout import photo_layout

KEY, TITLE, SLOT = 'P4', 'Foto 4', 14


def build():
    els = photo_layout('#4dffd0')
    for el in els:
        if el['type'] == 'clock':
            el.update(x=100, scale=3)
        elif el['type'] == 'title':
            el.update(y=212, scale=1)
        elif el['type'] == 'artist':
            el.update(y=240, main='#ffffff', accent='#ffffff')
    return els

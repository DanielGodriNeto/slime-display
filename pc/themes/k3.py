"""NCPD: Max-Tac claro: fundo vem da foto (slot 10); relógio, título, artista, progresso, equalizador e botões vêm do firmware."""
from layout import MEDIA_KINDS, element

KEY, TITLE, SLOT = 'K3', 'NCPD Max-Tac claro', 10
WHITE, PALE = '#ffffff', '#c8ceff'


def build():
    keys = [element('media', x=24 + 114 * i, y=222, w=104, h=30, kind=k, main=PALE,
                    accent=WHITE if k == 'play' else WHITE)
            for i, k in enumerate(MEDIA_KINDS)]
    return [element('clock', x=24, y=68, scale=3, main=WHITE, accent=PALE, seconds=True),
            element('title', x=32, y=157, w=324, scale=1, main=WHITE, font=2),
            element('artist', x=24, y=185, w=340, main='#e8edff', accent='#e8edff', font=2),
            element('progress', x=24, y=203, w=340, main='#6a76d8', accent=WHITE),
            element('eq', x=200, y=272, w=260, h=42, main='#0b0b0c', accent='#0b0b0c', dot=6)] + keys

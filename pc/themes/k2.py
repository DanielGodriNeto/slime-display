"""NCPD: Max-Tac: fundo vem da foto (slot 9); relógio, título, artista, progresso, equalizador e botões vêm do firmware."""
from layout import MEDIA_KINDS, element

KEY, TITLE, SLOT = 'K2', 'NCPD Max-Tac', 9
WHITE, LIGHT, BLUE = '#ffffff', '#8fa0ff', '#4a58d8'


def build():
    keys = [element('media', x=26 + 114 * i, y=238, w=104, h=34, kind=k, main=BLUE,
                    accent=LIGHT if k == 'play' else WHITE)
            for i, k in enumerate(MEDIA_KINDS)]
    return [element('clock', x=26, y=82, scale=3, main=WHITE, accent=LIGHT, seconds=True),
            element('title', x=34, y=172, w=284, scale=1, main=WHITE, font=2),
            element('artist', x=26, y=200, w=300, main='#b8c6ec', accent='#b8c6ec', font=2),
            element('progress', x=26, y=219, w=300, main='#5a66d0', accent=LIGHT),
            element('eq', x=26, y=284, w=420, h=28, main=BLUE, accent=LIGHT, dot=6)] + keys

"""Militech: fundo vem da foto (slot 8); relógio, título, artista, progresso, equalizador e botões vêm do firmware."""
from layout import MEDIA_KINDS, element

KEY, TITLE, SLOT = 'K1', 'Militech', 8
YELLOW, WHITE = '#f5d90a', '#f2f2e6'


def build():
    keys = [element('media', x=24 + 110 * i, y=242, w=100, h=34, kind=k, main=YELLOW,
                    accent=YELLOW if k == 'play' else YELLOW)
            for i, k in enumerate(MEDIA_KINDS)]
    return [element('clock', x=24, y=86, scale=4, main=YELLOW, accent=WHITE, seconds=True),
            element('title', x=34, y=178, w=412, scale=1, main=WHITE, font=2),
            element('artist', x=24, y=206, w=432, main=YELLOW, accent=YELLOW, font=2),
            element('progress', x=24, y=224, w=432, main='#a89418', accent=YELLOW),
            element('eq', x=24, y=284, w=420, h=22, main=YELLOW, accent=WHITE, dot=6)] + keys

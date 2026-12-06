"""Zomboid: rádio ValuTech: fundo vem da foto (slot 6); relógio, título, artista, progresso, equalizador e botões vêm do firmware."""
from layout import MEDIA_KINDS, element

KEY, TITLE, SLOT = 'Z1', 'Zomboid - ValuTech', 6
LIGHT, GREY, RED = '#f0f0f0', '#b8b8b8', '#e0453a'


def build():
    keys = [element('media', x=24 + 110 * i, y=214, w=100, h=38, kind=k, main=RED,
                    accent=LIGHT if k == 'play' else LIGHT)
            for i, k in enumerate(MEDIA_KINDS)]
    return [element('clock', x=24, y=48, scale=3, main=LIGHT, accent=GREY),
            element('title', x=24, y=141, w=432, scale=1, main=LIGHT, font=2),
            element('artist', x=24, y=166, w=432, main=GREY, accent=GREY, font=2),
            element('progress', x=26, y=190, w=428, main='#8a8a8a', accent=RED),
            element('eq', x=276, y=48, w=180, h=66, main=GREY, accent=RED, dot=8)] + keys

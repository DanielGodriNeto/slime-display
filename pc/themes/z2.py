"""Fallout: rádio Vault-Tec: fundo vem da foto (slot 7); relógio, título, artista, progresso, equalizador e botões vêm do firmware."""
from layout import MEDIA_KINDS, element

KEY, TITLE, SLOT = 'Z2', 'Fallout - Vault-Tec', 7
GREEN, DARK = '#1aff80', '#7cffb0'


def build():
    keys = [element('media', x=24 + 110 * i, y=238, w=100, h=36, kind=k, main=GREEN,
                    accent='#e01b24' if k == 'play' else '#f2f2f2')
            for i, k in enumerate(MEDIA_KINDS)]
    return [element('clock', x=44, y=72, scale=2, main=GREEN, accent=GREEN, seconds=True),
            element('title', x=44, y=122, w=392, scale=1, main=GREEN, font=2),
            element('artist', x=44, y=146, w=392, main=DARK, accent=DARK, font=2),
            element('progress', x=44, y=164, w=392, main='#1aa05a', accent=GREEN),
            element('eq', x=24, y=284, w=420, h=26, main='#6b6c5e', accent=GREEN, dot=5)] + keys

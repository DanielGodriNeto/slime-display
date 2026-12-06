"""Fundo de cada tema: chave -> (imagem 480x320, dithering). A vaga da placa é o SLOT do módulo em pc/themes."""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'assets-src', 'themes')
BG = {
    'N1': ('n1/bg.png', False), 'N1b': ('n1b/bg.png', False), 'N3': ('n3/bg.png', True), 'N4': ('n4/bg.png', False),
    'A1': ('../arasaka/A1_bg.png', False), 'A2': ('../arasaka/A2_bg.png', False),
    'Z1': ('z1/bg.png', False), 'Z2': ('z2/bg.png', False),
    'K1': ('k1/bg.png', False), 'K2': ('k2/bg.png', False), 'K3': ('k3/bg.png', False),
    'P1': ('p1/bg.png', True), 'P2': ('p2/bg.png', True), 'P3': ('p3/bg.png', True), 'P4': ('p4/bg.png', True),
}


def path(key):
    return os.path.join(SRC, BG[key][0])

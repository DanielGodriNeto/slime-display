"""Envia uma imagem para a placa: python photo_tool.py <vaga 0-15> <imagem> [COM5]  (feche o SlimeDisplay antes)."""
import sys
import time

import serial
from PIL import Image

from slot_image import to_slot

CHUNK = 4096


def wait(ser, want):
    line = ser.readline().strip()
    while line and line not in (b'A', b'OK', b'U ERR'):
        line = ser.readline().strip()
    if line != want and not (want == b'A' and line == b'OK'):
        raise RuntimeError(f'placa respondeu {line!r}')


def upload(slot, path, port, dither=True):
    data = to_slot(Image.open(path), dither)
    with serial.Serial(port, 921600, timeout=5) as ser:
        time.sleep(2)
        ser.reset_input_buffer()
        ser.write(f'U {slot} {len(data)}\n'.encode())
        wait(ser, b'A')
        for i in range(0, len(data), CHUNK):
            ser.write(data[i:i + CHUNK])
            wait(ser, b'A')
    print('ok', slot, path)


if __name__ == '__main__':
    upload(int(sys.argv[1]), sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else 'COM5')

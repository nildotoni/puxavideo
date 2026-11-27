"""Gera assets/puxavideo.ico (quadrado arredondado em degradê com seta para baixo). Só Python puro."""

import struct
import zlib
from pathlib import Path

DESTINO = Path(__file__).resolve().parent.parent / "assets" / "puxavideo.ico"
COR1, COR2 = (255, 61, 110), (255, 138, 61)


def dentro(x: float, y: float) -> tuple[bool, bool]:
    """Coordenadas 0..1. Retorna (no fundo, na seta)."""
    r = 0.22
    cx, cy = min(max(x, r), 1 - r), min(max(y, r), 1 - r)
    fundo = (x - cx) ** 2 + (y - cy) ** 2 <= r * r
    haste = 0.42 <= x <= 0.58 and 0.20 <= y <= 0.55
    ponta = 0.50 <= y <= 0.72 and abs(x - 0.5) <= (0.72 - y) * 1.15
    base = 0.24 <= x <= 0.76 and 0.77 <= y <= 0.84
    return fundo, (haste or ponta or base)


def png(tam: int) -> bytes:
    amostras = 4
    linhas = bytearray()
    for py in range(tam):
        linhas.append(0)
        for px in range(tam):
            a = s = 0
            for sy in range(amostras):
                for sx in range(amostras):
                    x = (px + (sx + 0.5) / amostras) / tam
                    y = (py + (sy + 0.5) / amostras) / tam
                    f, seta = dentro(x, y)
                    a += f
                    s += f and seta
            n = amostras * amostras
            t = (px + py) / (2 * tam)
            cor = [round(c1 + (c2 - c1) * t) for c1, c2 in zip(COR1, COR2)]
            k = s / a if a else 0
            cor = [round(c + (255 - c) * k) for c in cor]
            linhas += bytes(cor + [round(255 * a / n)])

    def bloco(tipo: bytes, dados: bytes) -> bytes:
        return struct.pack(">I", len(dados)) + tipo + dados + struct.pack(">I", zlib.crc32(tipo + dados))

    ihdr = struct.pack(">IIBBBBB", tam, tam, 8, 6, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + bloco(b"IHDR", ihdr) + bloco(b"IDAT", zlib.compress(bytes(linhas), 9)) + bloco(b"IEND", b"")


def main() -> None:
    tamanhos = [16, 24, 32, 48, 64, 128, 256]
    imagens = [png(t) for t in tamanhos]
    cab = struct.pack("<HHH", 0, 1, len(imagens))
    pos = 6 + 16 * len(imagens)
    dirs = b""
    for t, img in zip(tamanhos, imagens):
        dirs += struct.pack("<BBBBHHII", t % 256, t % 256, 0, 0, 1, 32, len(img), pos)
        pos += len(img)
    DESTINO.parent.mkdir(exist_ok=True)
    DESTINO.write_bytes(cab + dirs + b"".join(imagens))
    print("Ícone salvo em", DESTINO)


if __name__ == "__main__":
    main()

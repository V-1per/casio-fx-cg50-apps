# Cria uma copia do PythonExtra.g3a com outro nome, nome interno e icones.
# Formato do cabecalho: fxSDK/fxgxa (g3a.h, edit.c, util.c). So muda o cabecalho; o codigo fica igual.
import struct
import sys
from PIL import Image


def rgb565be(png):
    im = Image.open(png).convert("RGB")
    assert im.size == (92, 64), im.size
    out = bytearray()
    for y in range(64):
        for x in range(92):
            r, g, b = im.getpixel((x, y))
            out += struct.pack(">H", ((r >> 3) << 11) | ((g >> 2) << 5) | (b >> 3))
    return out


def setstr(d, off, size, s):
    b = s.encode("ascii")[:size]
    d[off:off + size] = b + bytes(size - len(b))


def patch(src, dst, name, internal, uns, sel):
    d = bytearray(open(src, "rb").read())
    n = len(d)
    h = bytearray(b ^ 0xFF for b in d[:0x20])
    assert h[:8] == b"USBPower" and h[8] == 0x2C, "nao e um g3a"
    setstr(d, 0x40, 16, name)
    for j in range(8):
        setstr(d, 0x6B + 24 * j, 24, name)
    setstr(d, 0x60, 11, internal)
    d[0x1000:0x1000 + 92 * 64 * 2] = rgb565be(uns)
    d[0x4000:0x4000 + 92 * 64 * 2] = rgb565be(sel)
    # checksum 1 (8 shorts em 0x7100, nao muda) e checksum 2 (bytes do ficheiro)
    cs2 = (sum(d[:0x20]) + sum(d[0x24:n - 4])) & 0xFFFFFFFF
    d[0x20:0x24] = struct.pack(">I", cs2)
    d[n - 4:n] = struct.pack(">I", cs2)
    open(dst, "wb").write(d)
    return d


if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    patch(src, dst, "Materiais Met", "@MATMETAL", "icon-uns.png", "icon-sel.png")

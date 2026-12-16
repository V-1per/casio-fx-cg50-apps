# Desassemblador SH-4 minimo (instrucoes inteiras e algumas FPU) para estudar o PythonExtra.g3a.
# Uso: python sh4dis.py ficheiro.g3a 0xINICIO 0xFIM   (enderecos de memoria, carregado em 0x300000)
import re
import struct
import sys

LOAD = 0x300000 - 0x7000  # endereco = LOAD + offset no ficheiro

T = [
    # (mascara, valor, formato)
    (0xFFFF, 0x0009, "nop"), (0xFFFF, 0x000B, "rts"), (0xFFFF, 0x0008, "clrt"), (0xFFFF, 0x0018, "sett"),
    (0xFFFF, 0x0019, "div0u"), (0xFFFF, 0x0028, "clrmac"), (0xFFFF, 0x002B, "rte"),
    (0xF0FF, 0x0002, "stc sr,r{n}"), (0xF0FF, 0x0012, "stc gbr,r{n}"), (0xF0FF, 0x000A, "sts mach,r{n}"),
    (0xF0FF, 0x001A, "sts macl,r{n}"), (0xF0FF, 0x002A, "sts pr,r{n}"), (0xF0FF, 0x0029, "movt r{n}"),
    (0xF0FF, 0x0003, "bsrf r{n}"), (0xF0FF, 0x0023, "braf r{n}"), (0xF0FF, 0x005A, "sts fpul,r{n}"),
    (0xF0FF, 0x006A, "sts fpscr,r{n}"),
    (0xF00F, 0x0004, "mov.b r{m},@(r0,r{n})"), (0xF00F, 0x0005, "mov.w r{m},@(r0,r{n})"),
    (0xF00F, 0x0006, "mov.l r{m},@(r0,r{n})"), (0xF00F, 0x0007, "mul.l r{m},r{n}"),
    (0xF00F, 0x000C, "mov.b @(r0,r{m}),r{n}"), (0xF00F, 0x000D, "mov.w @(r0,r{m}),r{n}"),
    (0xF00F, 0x000E, "mov.l @(r0,r{m}),r{n}"),
    (0xF000, 0x1000, "mov.l r{m},@({d4l},r{n})"),
    (0xF00F, 0x2000, "mov.b r{m},@r{n}"), (0xF00F, 0x2001, "mov.w r{m},@r{n}"), (0xF00F, 0x2002, "mov.l r{m},@r{n}"),
    (0xF00F, 0x2004, "mov.b r{m},@-r{n}"), (0xF00F, 0x2005, "mov.w r{m},@-r{n}"), (0xF00F, 0x2006, "mov.l r{m},@-r{n}"),
    (0xF00F, 0x2007, "div0s r{m},r{n}"), (0xF00F, 0x2008, "tst r{m},r{n}"), (0xF00F, 0x2009, "and r{m},r{n}"),
    (0xF00F, 0x200A, "xor r{m},r{n}"), (0xF00F, 0x200B, "or r{m},r{n}"), (0xF00F, 0x200C, "cmp/str r{m},r{n}"),
    (0xF00F, 0x200D, "xtrct r{m},r{n}"), (0xF00F, 0x200E, "mulu.w r{m},r{n}"), (0xF00F, 0x200F, "muls.w r{m},r{n}"),
    (0xF00F, 0x3000, "cmp/eq r{m},r{n}"), (0xF00F, 0x3002, "cmp/hs r{m},r{n}"), (0xF00F, 0x3003, "cmp/ge r{m},r{n}"),
    (0xF00F, 0x3004, "div1 r{m},r{n}"), (0xF00F, 0x3005, "dmulu.l r{m},r{n}"), (0xF00F, 0x3006, "cmp/hi r{m},r{n}"),
    (0xF00F, 0x3007, "cmp/gt r{m},r{n}"), (0xF00F, 0x3008, "sub r{m},r{n}"), (0xF00F, 0x300A, "subc r{m},r{n}"),
    (0xF00F, 0x300C, "add r{m},r{n}"), (0xF00F, 0x300D, "dmuls.l r{m},r{n}"), (0xF00F, 0x300E, "addc r{m},r{n}"),
    (0xF0FF, 0x4000, "shll r{n}"), (0xF0FF, 0x4001, "shlr r{n}"), (0xF0FF, 0x4002, "sts.l mach,@-r{n}"),
    (0xF0FF, 0x4010, "dt r{n}"), (0xF0FF, 0x4011, "cmp/pz r{n}"), (0xF0FF, 0x4012, "sts.l macl,@-r{n}"),
    (0xF0FF, 0x4015, "cmp/pl r{n}"), (0xF0FF, 0x4020, "shal r{n}"), (0xF0FF, 0x4021, "shar r{n}"),
    (0xF0FF, 0x4022, "sts.l pr,@-r{n}"), (0xF0FF, 0x4024, "rotcl r{n}"), (0xF0FF, 0x4025, "rotcr r{n}"),
    (0xF0FF, 0x4004, "rotl r{n}"), (0xF0FF, 0x4005, "rotr r{n}"),
    (0xF0FF, 0x4026, "lds.l @r{n}+,pr"), (0xF0FF, 0x4008, "shll2 r{n}"), (0xF0FF, 0x4009, "shlr2 r{n}"),
    (0xF0FF, 0x4018, "shll8 r{n}"), (0xF0FF, 0x4019, "shlr8 r{n}"), (0xF0FF, 0x4028, "shll16 r{n}"),
    (0xF0FF, 0x4029, "shlr16 r{n}"), (0xF0FF, 0x402A, "lds r{n},pr"), (0xF0FF, 0x400B, "jsr @r{n}"),
    (0xF0FF, 0x402B, "jmp @r{n}"), (0xF0FF, 0x401B, "tas.b @r{n}"), (0xF0FF, 0x405A, "lds r{n},fpul"),
    (0xF0FF, 0x406A, "lds r{n},fpscr"), (0xF0FF, 0x4056, "lds.l @r{n}+,fpul"), (0xF0FF, 0x4066, "lds.l @r{n}+,fpscr"),
    (0xF0FF, 0x4052, "sts.l fpul,@-r{n}"), (0xF0FF, 0x4062, "sts.l fpscr,@-r{n}"),
    (0xF0FF, 0x400E, "ldc r{n},sr"), (0xF0FF, 0x401E, "ldc r{n},gbr"), (0xF0FF, 0x4016, "lds.l @r{n}+,macl"),
    (0xF0FF, 0x4006, "lds.l @r{n}+,mach"), (0xF0FF, 0x401A, "lds r{n},macl"), (0xF0FF, 0x400A, "lds r{n},mach"),
    (0xF00F, 0x400C, "shad r{m},r{n}"), (0xF00F, 0x400D, "shld r{m},r{n}"), (0xF00F, 0x400F, "mac.w @r{m}+,@r{n}+"),
    (0xF000, 0x5000, "mov.l @({d4l},r{m}),r{n}"),
    (0xF00F, 0x6000, "mov.b @r{m},r{n}"), (0xF00F, 0x6001, "mov.w @r{m},r{n}"), (0xF00F, 0x6002, "mov.l @r{m},r{n}"),
    (0xF00F, 0x6003, "mov r{m},r{n}"), (0xF00F, 0x6004, "mov.b @r{m}+,r{n}"), (0xF00F, 0x6005, "mov.w @r{m}+,r{n}"),
    (0xF00F, 0x6006, "mov.l @r{m}+,r{n}"), (0xF00F, 0x6007, "not r{m},r{n}"), (0xF00F, 0x6008, "swap.b r{m},r{n}"),
    (0xF00F, 0x6009, "swap.w r{m},r{n}"), (0xF00F, 0x600A, "negc r{m},r{n}"), (0xF00F, 0x600B, "neg r{m},r{n}"),
    (0xF00F, 0x600C, "extu.b r{m},r{n}"), (0xF00F, 0x600D, "extu.w r{m},r{n}"), (0xF00F, 0x600E, "exts.b r{m},r{n}"),
    (0xF00F, 0x600F, "exts.w r{m},r{n}"),
    (0xF000, 0x7000, "add #{i8},r{n}"),
    (0xFF00, 0x8000, "mov.b r0,@({d4b},r{m})"), (0xFF00, 0x8100, "mov.w r0,@({d4w},r{m})"),
    (0xFF00, 0x8400, "mov.b @({d4b},r{m}),r0"), (0xFF00, 0x8500, "mov.w @({d4w},r{m}),r0"),
    (0xFF00, 0x8800, "cmp/eq #{i8},r0"), (0xFF00, 0x8900, "bt {b8}"), (0xFF00, 0x8B00, "bf {b8}"),
    (0xFF00, 0x8D00, "bt/s {b8}"), (0xFF00, 0x8F00, "bf/s {b8}"),
    (0xF000, 0x9000, "mov.w {pw},r{n}"), (0xF000, 0xA000, "bra {b12}"), (0xF000, 0xB000, "bsr {b12}"),
    (0xFF00, 0xC000, "mov.b r0,@({u8},gbr)"), (0xFF00, 0xC100, "mov.w r0,@({u8x2},gbr)"),
    (0xFF00, 0xC200, "mov.l r0,@({u8x4},gbr)"), (0xFF00, 0xC300, "trapa #{u8}"),
    (0xFF00, 0xC400, "mov.b @({u8},gbr),r0"), (0xFF00, 0xC500, "mov.w @({u8x2},gbr),r0"),
    (0xFF00, 0xC600, "mov.l @({u8x4},gbr),r0"), (0xFF00, 0xC700, "mova {pl},r0"),
    (0xFF00, 0xC800, "tst #{u8},r0"), (0xFF00, 0xC900, "and #{u8},r0"), (0xFF00, 0xCA00, "xor #{u8},r0"),
    (0xFF00, 0xCB00, "or #{u8},r0"),
    (0xF000, 0xD000, "mov.l {pl},r{n}"), (0xF000, 0xE000, "mov #{i8},r{n}"),
]


class Dis:
    def __init__(self, path):
        self.d = open(path, "rb").read()

    def u16(self, a):
        return struct.unpack(">H", self.d[a - LOAD:a - LOAD + 2])[0]

    def u32(self, a):
        return struct.unpack(">I", self.d[a - LOAD:a - LOAD + 4])[0]

    def s(self, a):
        o = a - LOAD
        if 0 <= o < len(self.d):
            m = re.match(rb"[\x20-\x7e]{3,40}\x00", self.d[o:o + 41])
            if m:
                return ' "' + m.group()[:-1].decode() + '"'
        return ""

    def one(self, a):
        w = self.u16(a)
        n, m = (w >> 8) & 15, (w >> 4) & 15
        for mask, val, f in T:
            if w & mask == val:
                break
        else:
            if w >> 12 == 0xF:
                return "fpu %04x" % w, ""
            return ".word %04x" % w, ""
        i8 = w & 255
        i8 = i8 - 256 if i8 > 127 else i8
        b8 = a + 4 + 2 * i8
        b12 = w & 0xFFF
        b12 = b12 - 4096 if b12 > 2047 else b12
        b12 = a + 4 + 2 * b12
        pl = ((a + 4) & ~3) + 4 * (w & 255)
        pw = a + 4 + 2 * (w & 255)
        txt = f.format(n=n, m=m, i8=i8, b8=hex(b8), b12=hex(b12), pl=hex(pl), pw=hex(pw), u8=w & 255,
                       u8x2=2 * (w & 255), u8x4=4 * (w & 255), d4l=4 * (w & 15), d4b=w & 15, d4w=2 * (w & 15))
        cmt = ""
        if f.startswith("mov.l {pl}"):
            v = self.u32(pl)
            cmt = "; =%#x%s" % (v, self.s(v))
        elif f.startswith("mov.w {pw}"):
            v = self.u16(pw)
            cmt = "; =%#x (%d)" % (v, v - 65536 if v > 32767 else v)
        elif f.startswith("mova"):
            cmt = "; ->%#x%s" % (pl, self.s(pl))
        return txt, cmt


if __name__ == "__main__":
    D = Dis(sys.argv[1])
    a, b = int(sys.argv[2], 16), int(sys.argv[3], 16)
    while a < b:
        t, c = D.one(a)
        print("%08x  %04x  %-28s %s" % (a, D.u16(a), t, c))
        a += 2

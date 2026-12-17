# Arranque direto: faz uma copia do PythonExtra (pe-0.4.0-beta) abrir logo um script, como se
# o utilizador o tivesse escolhido no explorador de ficheiros.
#
# Uso: python patch_autorun.py entrada.g3a saida.g3a MM.py
#   (entrada = g3a ja com nome/icone feito pelo patch_g3a.py)
#
# Como funciona (enderecos de memoria; o g3a e carregado em 0x300000 a partir do offset 0x7000):
# - main() do PythonExtra, antes do ciclo de eventos, chama 0x321b2c(cena, fileselect) em 0x32adb2,
#   com o endereco tirado da pool em 0x32af1c. Mudamos essa pool para a nossa rotina.
# - A rotina: chama 0x321b2c como antes; poe fileselect->selected_file = strdup("/MM.py");
#   escreve na pilha do main() um evento falso JFILESELECT_VALIDATED (tipo no global 0x810189e)
#   e chama o tratador de eventos 0x321c44 como o main() faz. O tratador faz o mesmo que faria
#   com um ficheiro escolhido: "import MM". Quando a app acaba (EXIT), chama gint_osmenu()
#   (0x32778c, o mesmo que a tecla MENU): a calculadora volta ao menu principal com o add-in
#   suspenso. Ao abrir o icone outra vez, a rotina continua e corre a app de novo.
#   (Antes o main() terminava; o sistema da Casio falha a primeira vez que se reabre um add-in
#   que terminou, e por isso as vezes o icone voltava logo ao menu.)
# - A rotina (~120 bytes) fica por cima da mensagem de um assert interno do MicroPython em 0x33844c
#   (so e mostrada se o proprio MicroPython tiver um bug).
import struct
import sys

LOAD = 0x300000 - 0x7000
POOL = 0x32af1c          # pool lida por "mov.l @(pc),r1" em 0x32adac
F_ORIG = 0x321b2c        # funcao chamada originalmente
STRDUP = 0x32852c
VALID = 0x810189e        # uint16 JFILESELECT_VALIDATED
HANDLER = 0x321c44       # tratador de eventos chamado pelo main()
OSMENU = 0x32778c        # gint_osmenu(): o que a tecla MENU faz (vai ao menu sem fechar o add-in)
A = 0x33844c             # onde fica a rotina (mensagem de assert)
ASSERT_MSG = b"(MICROPY_PY_BUILTINS_BYTEARRAY && mp_obj_is_type(self_in, &mp_type_bytearray))"

# Verificacoes do codigo original (para nao aplicar a outra versao do PythonExtra)
EXPECT = {
    0x32adaa: "d84a d15b dc5c 5583 410b 5481 62f3 5481 722c 4c0b eb00",
    0x32adbe: "eb00 69f3 7910 60b3 8093 61f3 d056 7113 54fb 55fc 56fd 57fe 1f11 400b 2fb2 8493 2008 8dea",
    0x32af24: "0032 1c44",
    0x32778c: "4f22 e610 d008 7fe8 64f3 e500 400b 7408 51f5 d006 d406",
    0x3277bc: "0032 5c94",
    0x321cbe: "d167 6111 611d 3190 8f55 e200 dc5f 51c3 511f",
}


def rotina(path):
    code = [
        0x4F22,  # sts.l pr,@-r15
        0xD000,  # mov.l P_F,r0             (disp preenchido abaixo)
        0x400B,  # jsr @r0                  ; 0x321b2c(cena, fileselect), como no original
        0x0009,  # nop
        0x4F26,  # lds.l @r15+,pr           ; pilha igual a do main() (nunca voltamos ao main)
        # CICLO (indice 5): corre a app; no fim vai ao menu sem fechar o add-in
        0xD400,  # mov.l P_STR,r4
        0xD000,  # mov.l P_STRDUP,r0
        0x400B,  # jsr @r0                  ; r0 = strdup("/MM.py")
        0x0009,  # nop
        0x5183,  # mov.l @(12,r8),r1        ; r8 = PE; r1 = PE.fileselect
        0x110F,  # mov.l r0,@(60,r1)        ; fileselect->selected_file = r0
        0x62F3,  # mov r15,r2
        0x722C,  # add #44,r2               ; evento do main() em sp+44
        0xE100,  # mov #0,r1
        0x2212,  # mov.l r1,@r2             ; source = 0
        0x1212,  # mov.l r1,@(8,r2)
        0x1213,  # mov.l r1,@(12,r2)
        0xD100,  # mov.l P_VALID,r1
        0x6111,  # mov.w @r1,r1
        0x4128,  # shll16 r1
        0x1211,  # mov.l r1,@(4,r2)         ; type = JFILESELECT_VALIDATED
        # chamar o tratador como o main() faz (0x32adbe..0x32adda)
        0xEB00,  # mov #0,r11
        0x69F3,  # mov r15,r9
        0x7910,  # add #16,r9
        0x60B3,  # mov r11,r0
        0x8093,  # mov.b r0,@(3,r9)         ; sair = 0
        0x61F3,  # mov r15,r1
        0x7113,  # add #19,r1               ; &sair
        0x54FB,  # mov.l @(44,r15),r4
        0x55FC,  # mov.l @(48,r15),r5
        0x56FD,  # mov.l @(52,r15),r6
        0x57FE,  # mov.l @(56,r15),r7
        0x1F11,  # mov.l r1,@(4,r15)
        0x2FB2,  # mov.l r11,@r15
        0xD000,  # mov.l P_HANDLER,r0
        0x400B,  # jsr @r0                  ; corre "import MM" (volta quando a app acaba)
        0x0009,  # nop
        0xD000,  # mov.l P_OSMENU,r0
        0x400B,  # jsr @r0                  ; gint_osmenu(): menu da calculadora, add-in suspenso
        0x0009,  # nop
        0xA000,  # bra CICLO                ; ao voltar ao icone, a app recomeca
        0x0009,  # nop
    ]
    CICLO = 5
    BRA = 40
    code[BRA] |= ((CICLO - BRA - 2) & 0xFFF)
    pool = [("F", F_ORIG), ("STR", None), ("STRDUP", STRDUP), ("VALID", VALID),
            ("HANDLER", HANDLER), ("OSMENU", OSMENU)]
    use = {1: "F", 5: "STR", 6: "STRDUP", 17: "VALID", 34: "HANDLER", 37: "OSMENU"}
    for idx in use:
        assert code[idx] & 0xF0FF == 0xD000, idx
    n = len(code) * 2
    pbase = (n + 3) & ~3
    pad = pbase - n
    slot = {k: pbase + 4 * i for i, (k, v) in enumerate(pool)}
    sbase = pbase + 4 * len(pool)
    for idx, k in use.items():
        pc = A + 2 * idx
        disp = (A + slot[k] - ((pc + 4) & ~3)) // 4
        assert 0 <= disp < 256 and (A + slot[k]) % 4 == 0
        code[idx] |= disp
    b = b"".join(struct.pack(">H", w) for w in code) + b"\x00\x09" * (pad // 2)
    b += b"".join(struct.pack(">I", v if v is not None else A + sbase) for k, v in pool)
    s = path.encode("ascii")
    assert s.startswith(b"/") and s.endswith(b".py") and len(s) <= 12
    b += s + b"\x00"
    return b


def patch(src, dst, script):
    d = bytearray(open(src, "rb").read())
    n = len(d)

    def off(a):
        return a - LOAD

    for a, hx in EXPECT.items():
        want = bytes.fromhex(hx.replace(" ", ""))
        assert d[off(a):off(a) + len(want)] == want, "codigo diferente em %#x: versao errada?" % a
    assert struct.unpack(">I", d[off(POOL):off(POOL) + 4])[0] == F_ORIG, "pool inesperada"
    assert d[off(A):off(A) + len(ASSERT_MSG)] == ASSERT_MSG, "mensagem de assert nao encontrada"
    end = d.index(b"\x00", off(A))
    r = rotina("/" + script.lstrip("/"))
    assert len(r) <= end - off(A), "sem espaco"
    d[off(A):off(A) + len(r)] = r
    d[off(POOL):off(POOL) + 4] = struct.pack(">I", A)
    # checksum 2 (soma dos bytes), como no patch_g3a.py
    cs2 = (sum(d[:0x20]) + sum(d[0x24:n - 4])) & 0xFFFFFFFF
    d[0x20:0x24] = struct.pack(">I", cs2)
    d[n - 4:n] = struct.pack(">I", cs2)
    open(dst, "wb").write(d)


if __name__ == "__main__":
    patch(sys.argv[1], sys.argv[2], sys.argv[3])

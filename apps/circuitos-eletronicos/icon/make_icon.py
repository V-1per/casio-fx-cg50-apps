# Desenha o icone (92x64) da app Circuitos Eletronicos no estilo do icone do PythonExtra.
from PIL import Image, ImageDraw, ImageFont

S = 4  # supersampling


def box(sel):
    base = Image.open("orig_sel.png" if sel else "orig_uns.png").convert("RGB")
    big = base.resize((92 * S, 64 * S), Image.NEAREST)
    d = ImageDraw.Draw(big)
    face = (30, 110, 210) if not sel else (60, 140, 235)
    shade = (15, 55, 120)
    bg = base.getpixel((1, 30))
    d.rectangle([3 * S, 4 * S, 89 * S, 44 * S], fill=bg)
    d.rounded_rectangle([5 * S, 6 * S, 87 * S, 43 * S], 4 * S, fill=shade)
    d.rounded_rectangle([5 * S, 5 * S, 87 * S, 41 * S], 4 * S, fill=face)
    W = (255, 255, 255)
    lw = int(1.8 * S)
    # malha: fonte a esquerda, resistencia em cima, fio em baixo
    x0, x1, y0, y1 = 12 * S, 56 * S, 13 * S, 35 * S
    ym = (y0 + y1) // 2
    d.line([x0, y0, x0, ym - 5 * S], fill=W, width=lw)
    d.line([x0, ym + 5 * S, x0, y1], fill=W, width=lw)
    d.line([x0 - 6 * S, ym - 3 * S, x0 + 6 * S, ym - 3 * S], fill=W, width=lw)   # placa +
    d.line([x0 - 3 * S, ym + 3 * S, x0 + 3 * S, ym + 3 * S], fill=W, width=int(2.6 * S))  # placa -
    # resistencia em zigue-zague
    rx0, rx1 = 24 * S, 46 * S
    d.line([x0, y0, rx0, y0], fill=W, width=lw)
    pts = [(rx0, y0)]
    n = 6
    for i in range(1, n):
        pts.append((rx0 + (rx1 - rx0) * i // n, y0 + (-4 if i % 2 else 4) * S))
    pts.append((rx1, y0))
    d.line(pts, fill=W, width=lw, joint="curve")
    d.line([rx1, y0, x1, y0], fill=W, width=lw)
    d.line([x1, y0, x1, y1], fill=W, width=lw)
    d.line([x0, y1, x1, y1], fill=W, width=lw)
    # seta da corrente
    d.polygon([(x1 + 3 * S, ym - 3 * S), (x1 - 3 * S, ym - 3 * S), (x1, ym + 3 * S)], fill=W)
    try:
        f = ImageFont.truetype("arialbd.ttf", 11 * S)
    except OSError:
        f = ImageFont.load_default()
    d.text((73 * S, 16 * S), "CE", fill=W, font=f, anchor="mt")
    return big.resize((92, 64), Image.LANCZOS)


if __name__ == "__main__":
    u, s = box(False), box(True)
    u.save("icon-uns.png")
    s.save("icon-sel.png")
    W = Image.new("RGB", (92 * 2 + 10, 64), (0, 0, 0))
    W.paste(u, (0, 0))
    W.paste(s, (102, 0))
    W.resize((W.width * 4, W.height * 4), Image.NEAREST).save("preview.png")

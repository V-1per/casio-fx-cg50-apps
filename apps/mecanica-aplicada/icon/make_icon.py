# Desenha o icone (92x64) da app Mecanica Aplicada no estilo do icone do PythonExtra.
import math
from PIL import Image, ImageDraw, ImageFont

S = 4  # supersampling


def box(sel):
    base = Image.open("orig_sel.png" if sel else "orig_uns.png").convert("RGB")
    big = base.resize((92 * S, 64 * S), Image.NEAREST)
    d = ImageDraw.Draw(big)
    face = (232, 120, 30) if not sel else (245, 150, 60)
    shade = (150, 70, 15)
    # apagar a caixa roxa original e desenhar a nova
    bg = base.getpixel((1, 30))
    d.rectangle([3 * S, 4 * S, 89 * S, 44 * S], fill=bg)
    d.rounded_rectangle([5 * S, 6 * S, 87 * S, 43 * S], 4 * S, fill=shade)
    d.rounded_rectangle([5 * S, 5 * S, 87 * S, 41 * S], 4 * S, fill=face)
    W = (255, 255, 255)
    lw = int(2.2 * S)
    # manivela: centro O, raio, angulo
    ox, oy, rr = 22 * S, 22 * S, 9 * S
    th = math.radians(50)
    ax, ay = ox + rr * math.cos(th), oy - rr * math.sin(th)
    d.ellipse([ox - rr, oy - rr, ox + rr, oy + rr], outline=W, width=lw)
    d.line([ox, oy, ax, ay], fill=W, width=lw)
    # biela ate ao cursor B
    bx, by = 60 * S, oy
    d.line([ax, ay, bx, by], fill=W, width=lw)
    # cursor (bloco) e guia
    d.rectangle([bx - 6 * S, by - 5 * S, bx + 6 * S, by + 5 * S], fill=W)
    d.line([44 * S, by + 6 * S, 82 * S, by + 6 * S], fill=W, width=int(1.4 * S))
    for x in range(46, 82, 5):
        d.line([x * S, by + 6 * S, (x - 3) * S, by + 10 * S], fill=W, width=S)
    # articulacoes
    for (px, py) in ((ox, oy), (ax, ay), (bx, by)):
        d.ellipse([px - 2.2 * S, py - 2.2 * S, px + 2.2 * S, py + 2.2 * S], fill=shade, outline=W, width=S)
    # seta de omega
    d.arc([ox - 14 * S, oy - 14 * S, ox + 14 * S, oy + 14 * S], 200, 290, fill=W, width=int(1.4 * S))
    tx, ty = ox + 14 * S * math.cos(math.radians(290)), oy + 14 * S * math.sin(math.radians(290))
    d.polygon([(tx + 3 * S, ty), (tx - 2 * S, ty - 3 * S), (tx - 1 * S, ty + 3 * S)], fill=W)
    try:
        f = ImageFont.truetype("arialbd.ttf", 11 * S)
    except OSError:
        f = ImageFont.load_default()
    d.text((70 * S, 7 * S), "MA", fill=W, font=f, anchor="mt")
    return big.resize((92, 64), Image.LANCZOS)


if __name__ == "__main__":
    u, s = box(False), box(True)
    u.save("icon-uns.png")
    s.save("icon-sel.png")
    W = Image.new("RGB", (92 * 2 + 10, 64), (0, 0, 0))
    W.paste(u, (0, 0))
    W.paste(s, (102, 0))
    W.resize((W.width * 4, W.height * 4), Image.NEAREST).save("preview.png")

# Desenha o icone (92x64) da app Materiais Metalicos no estilo do icone do PythonExtra.
from PIL import Image, ImageDraw, ImageFont

S = 4  # supersampling


def box(sel):
    base = Image.open("orig_sel.png" if sel else "orig_uns.png").convert("RGB")
    big = base.resize((92 * S, 64 * S), Image.NEAREST)
    d = ImageDraw.Draw(big)
    face = (95, 110, 125) if not sel else (125, 140, 155)
    shade = (45, 55, 65)
    bg = base.getpixel((1, 30))
    d.rectangle([3 * S, 4 * S, 89 * S, 44 * S], fill=bg)
    d.rounded_rectangle([5 * S, 6 * S, 87 * S, 43 * S], 4 * S, fill=shade)
    d.rounded_rectangle([5 * S, 5 * S, 87 * S, 41 * S], 4 * S, fill=face)
    W = (255, 255, 255)
    # celula CCC (cubo de corpo centrado) em perspetiva
    a = 18 * S
    ox, oy = 12 * S, 17 * S
    dx, dy = 8 * S, -7 * S
    fr = [(ox, oy), (ox + a, oy), (ox + a, oy + a), (ox, oy + a)]
    bk = [(x + dx, y + dy) for (x, y) in fr]
    lw = int(1.3 * S)
    for P in (fr, bk):
        d.line(P + [P[0]], fill=W, width=lw)
    for p, q in zip(fr, bk):
        d.line([p, q], fill=W, width=lw)
    r = int(2.6 * S)
    for (x, y) in bk + fr:
        d.ellipse([x - r, y - r, x + r, y + r], fill=W)
    cx, cy = ox + a // 2 + dx // 2, oy + a // 2 + dy // 2
    rc = int(3.4 * S)
    d.ellipse([cx - rc, cy - rc, cx + rc, cy + rc], fill=(255, 200, 80), outline=W, width=S)
    try:
        f = ImageFont.truetype("arialbd.ttf", 11 * S)
    except OSError:
        f = ImageFont.load_default()
    d.text((66 * S, 16 * S), "MM", fill=W, font=f, anchor="mt")
    return big.resize((92, 64), Image.LANCZOS)


if __name__ == "__main__":
    u, s = box(False), box(True)
    u.save("icon-uns.png")
    s.save("icon-sel.png")
    W = Image.new("RGB", (92 * 2 + 10, 64), (0, 0, 0))
    W.paste(u, (0, 0))
    W.paste(s, (102, 0))
    W.resize((W.width * 4, W.height * 4), Image.NEAREST).save("preview.png")

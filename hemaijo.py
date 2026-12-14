import math
import cairo
import pygame


def buat_hitbox_obstacle_hemaijo(x, y, scale=0.45, pad_x=0.0, pad_y=0.0):
    offset_x = (38.0 + pad_x) * scale
    offset_y = (22.0 + pad_y) * scale
    hb_w = max(1.0, (44.0 - 2.0 * pad_x) * scale)
    hb_h = max(1.0, (118.0 - 2.0 * pad_y) * scale)
    return pygame.Rect(
        int(x + offset_x),
        int(y + offset_y),
        int(hb_w),
        int(hb_h),
    )

def gambar_obstacle_hemaijo(ctx, x, y, scale=0.45):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)

    garis = (0.09, 0.09, 0.11)
    putih = (1.0, 1.0, 1.0)
    kulit = (0.82, 0.62, 0.45)
    rambut = (0.12, 0.11, 0.14)
    baju = (0.23, 0.46, 0.46)     # kemeja ijo
    celana = (0.20, 0.21, 0.27)
    sepatu = (1.0, 1.0, 1.0)

    def isi(warna, alpha=1.0):
        ctx.set_source_rgba(*warna, alpha)
        ctx.fill()

    def warnai(warna, tebal=2.4):
        ctx.set_source_rgb(*warna)
        ctx.fill_preserve()
        ctx.set_source_rgb(*garis)
        ctx.set_line_width(tebal)
        ctx.stroke()

    def elips(cx, cy, rx, ry):
        ctx.new_path()
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(rx, ry)
        ctx.arc(0, 0, 1, 0, 2 * math.pi)
        ctx.restore()

    def poligon(titik):
        ctx.new_path()
        ctx.move_to(*titik[0])
        for p in titik[1:]:
            ctx.line_to(*p)
        ctx.close_path()

    # Badan
    for kx in (48, 62):
        ctx.rectangle(kx, 104, 10, 40)
        warnai(celana)
    for cx in (53, 67):
        elips(cx, 136, 8.5, 4.5)
        warnai(sepatu)

    ctx.rectangle(44, 78, 32, 28)
    warnai(baju)
    ctx.set_source_rgb(1, 1, 1)
    ctx.set_line_width(2)
    ctx.move_to(60, 78)
    ctx.line_to(60, 106)
    ctx.stroke()

    for lx, sudut in ((44, 0.3), (76, -0.3)):
        ctx.save()
        ctx.translate(lx, 86)
        ctx.rotate(sudut)
        ctx.rectangle(-4.5, -3, 9, 19)
        warnai(baju)
        elips(0, 18, 4.8, 4.8)
        warnai(kulit)
        ctx.restore()

    for cx in (24, 96):
        elips(cx, 58, 5, 6.5)
        warnai(kulit, 2)
    elips(60, 50, 35, 30)
    warnai(kulit)

    # Poni
    ctx.save()
    elips(60, 50, 35, 30)
    ctx.clip()
    poligon([
        (10, 5), (110, 5), (110, 64), (88, 64), (84, 47), (78, 41),
        (72, 47), (66, 40), (60, 47), (54, 40), (48, 47), (42, 41),
        (36, 47), (32, 64), (10, 64),
    ])
    isi(rambut)
    ctx.restore()

    # Wajah
    for cx in (47, 73):
        elips(cx, 60, 8.5, 9)
        warnai(putih, 2)
        elips(cx, 60.8, 4.8, 5.4)
        isi(garis)
        elips(cx - 1.7, 58.2, 1.8, 1.8)
        isi(putih)

    ctx.new_path()
    ctx.arc(60, 71, 3, 0.15 * math.pi, 0.85 * math.pi)
    ctx.set_source_rgb(*garis)
    ctx.set_line_width(1.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()

    ctx.restore()
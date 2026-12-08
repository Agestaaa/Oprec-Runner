import math
import cairo
import pygame

# Warna karakter
skin = (0.92, 0.72, 0.56)
rambut_warna = (0.14, 0.12, 0.12)
pdh_hitam = (0.16, 0.17, 0.19)
list_putih = (0.95, 0.96, 0.98)
celana = (0.22, 0.26, 0.34)

def buat_hitbox_obstacle_hemahitam(x, y, scale=0.40):
    w = 222.0 * scale
    h = 326.8 * scale

    offset_x = 139.0 * scale
    offset_y = 36.0 * scale

    return pygame.Rect(
        int(x + offset_x),
        int(y + offset_y),
        int(w),
        int(h)
    )

# Menggambar elips
def ellipse(ctx, x, y, rx, ry, color):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*color)


# Memberikan outline hitam
def pinggir(ctx):
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.stroke()


# Badan PDH
def badannya(ctx):
    ctx.save()
    ctx.translate(0, 202)
    ctx.scale(1.0, 0.8)
    ctx.translate(0, -202)

    ctx.set_source_rgb(*pdh_hitam)
    ctx.rectangle(211, 202, 77, 101)
    pinggir(ctx)

    ctx.set_source_rgb(*list_putih)
    ctx.rectangle(247, 202, 6, 101)
    ctx.fill()

    ctx.restore()


# Tangan kiri
def tangan_kiri(ctx):
    ctx.set_source_rgb(*pdh_hitam)
    ctx.move_to(211, 202)
    ctx.line_to(191, 265)
    ctx.line_to(207, 270)
    ctx.line_to(211, 218)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*list_putih)
    ctx.move_to(191, 265)
    ctx.line_to(207, 270)
    ctx.set_line_width(3.0)
    ctx.stroke()

    ellipse(ctx, 194, 282, 10, 11, skin)
    pinggir(ctx)


# Tangan kanan
def tangan_kanan(ctx):
    ctx.set_source_rgb(*pdh_hitam)
    ctx.move_to(288, 202)
    ctx.line_to(308, 265)
    ctx.line_to(292, 270)
    ctx.line_to(288, 218)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*list_putih)
    ctx.move_to(308, 265)
    ctx.line_to(292, 270)
    ctx.set_line_width(3.0)
    ctx.stroke()

    ellipse(ctx, 305, 282, 10, 11, skin)
    pinggir(ctx)


# Mata kiri
def mata_kiri(ctx):
    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(205, 132, 30, 0, 2 * math.pi)
    pinggir(ctx)

    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(209, 132, 19, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(202, 124, 7, 0, 2 * math.pi)
    ctx.fill()


# Mata kanan
def mata_kanan(ctx):
    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(295, 132, 30, 0, 2 * math.pi)
    pinggir(ctx)

    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(291, 132, 19, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(284, 124, 7, 0, 2 * math.pi)
    ctx.fill()


# Rambut
def rambut(ctx):
    ctx.set_source_rgb(*rambut_warna)
    ctx.move_to(153, 122)
    ctx.curve_to(150, 62, 192, 34, 250, 36)
    ctx.curve_to(308, 34, 350, 62, 347, 122)
    ctx.line_to(338, 122)
    ctx.line_to(333, 92)
    ctx.curve_to(308, 96, 275, 92, 252, 74)
    ctx.curve_to(225, 92, 192, 96, 167, 92)
    ctx.line_to(162, 122)
    ctx.close_path()
    pinggir(ctx)


# Mulut
def mulut(ctx):
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.move_to(240, 178)
    ctx.curve_to(240, 186, 260, 186, 260, 178)
    ctx.stroke()


# Kaki kiri
def kaki_kiri(ctx):
    ctx.save()
    ctx.translate(0, 40.4)
    ctx.scale(1.0, 0.8)

    ctx.set_source_rgb(0.12, 0.12, 0.14)
    ctx.move_to(211, 303)
    ctx.line_to(211, 380)
    ctx.curve_to(211, 403, 244.5, 403, 244.5, 380)
    ctx.line_to(244.5, 303)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*celana)
    ctx.rectangle(211, 303, 33.5, 70)
    pinggir(ctx)

    ctx.restore()


# Kaki kanan
def kaki_kanan(ctx):
    ctx.save()
    ctx.translate(0, 40.4)
    ctx.scale(1.0, 0.8)

    ctx.set_source_rgb(0.12, 0.12, 0.14)
    ctx.move_to(254.5, 303)
    ctx.line_to(254.5, 380)
    ctx.curve_to(254.5, 403, 288, 403, 288, 380)
    ctx.line_to(288, 303)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*celana)
    ctx.rectangle(254.5, 303, 33.5, 70)
    pinggir(ctx)

    ctx.restore()


# Fungsi utama untuk gameplay.py
def gambar_model_hemahitam(ctx, x=0, y=0, scale=1.0):
    ctx.save()

    ctx.translate(x, y)
    ctx.scale(scale, scale)

    tangan_kiri(ctx)
    tangan_kanan(ctx)

    ellipse(ctx, 152, 135, 13, 17, skin)
    pinggir(ctx)

    ellipse(ctx, 348, 135, 13, 17, skin)
    pinggir(ctx)

    ellipse(ctx, 250, 125, 96, 80, skin)
    pinggir(ctx)

    mata_kiri(ctx)
    mata_kanan(ctx)
    rambut(ctx)
    mulut(ctx)
    badannya(ctx)
    kaki_kiri(ctx)
    kaki_kanan(ctx)

    ctx.restore()
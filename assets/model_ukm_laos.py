
import math
import cairo


# Warna karakter
skin = (0.92, 0.72, 0.56)
hijab_navy = (0.13, 0.17, 0.28)
hijab_dalam = (0.09, 0.12, 0.21)
pdl_hijau = (0.16, 0.27, 0.21)
list_hitam = (0.12, 0.13, 0.14)
celana = (0.20, 0.22, 0.28)

derajat = math.pi / 180


# Menggambar elips
def ellipse(ctx, x, y, rx, ry, color):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*color)


# Outline hitam
def pinggir(ctx):
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.stroke()


# Badan PDL - dipendekkan 20%
def badannya(ctx):
    ctx.save()
    ctx.translate(0, 202)
    ctx.scale(1.0, 0.8)
    ctx.translate(0, -202)

    ctx.set_source_rgb(*pdl_hijau)
    ctx.rectangle(211, 202, 77, 101)
    pinggir(ctx)

    ctx.set_source_rgb(*list_hitam)
    ctx.rectangle(246, 202, 7, 101)
    ctx.fill()

    ctx.restore()


# Tangan kiri - tetap
def tangan_kiri(ctx):
    ctx.set_source_rgb(*pdl_hijau)
    ctx.move_to(211, 202)
    ctx.line_to(191, 265)
    ctx.line_to(207, 270)
    ctx.line_to(211, 218)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*list_hitam)
    ctx.move_to(191, 265)
    ctx.line_to(188, 275)
    ctx.line_to(204, 280)
    ctx.line_to(207, 270)
    ctx.close_path()
    pinggir(ctx)

    ellipse(ctx, 194, 286, 10, 11, skin)
    pinggir(ctx)


# Tangan kanan - tetap
def tangan_kanan(ctx):
    ctx.set_source_rgb(*pdl_hijau)
    ctx.move_to(288, 202)
    ctx.line_to(308, 265)
    ctx.line_to(292, 270)
    ctx.line_to(288, 218)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(*list_hitam)
    ctx.move_to(308, 265)
    ctx.line_to(311, 275)
    ctx.line_to(295, 280)
    ctx.line_to(292, 270)
    ctx.close_path()
    pinggir(ctx)

    ellipse(ctx, 305, 286, 10, 11, skin)
    pinggir(ctx)


# Hijab belakang - tetap
def hijab_belakang(ctx):
    ellipse(ctx, 250, 130, 114, 104, hijab_navy)
    pinggir(ctx)


# Mata kiri - tetap
def mata_kiri(ctx):
    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(205, 130, 32, 0, 2 * math.pi)
    pinggir(ctx)

    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(209, 130, 20, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(202, 122, 8, 0, 2 * math.pi)
    ctx.fill()


# Mata kanan - tetap
def mata_kanan(ctx):
    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(295, 130, 32, 0, 2 * math.pi)
    pinggir(ctx)

    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(291, 130, 20, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(284, 122, 8, 0, 2 * math.pi)
    ctx.fill()


# Ciput hijab
def ciput_hijab(ctx):
    ctx.set_source_rgb(*hijab_dalam)
    ctx.save()
    ctx.translate(250, 125)
    ctx.scale(96, 80)
    ctx.arc(0, 0, 1, 205 * derajat, 335 * derajat)
    ctx.restore()
    pinggir(ctx)


# Mulut - tetap
def mulut(ctx):
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.move_to(240, 178)
    ctx.curve_to(240, 186, 260, 186, 260, 178)
    ctx.stroke()


# Kaki kiri - dipendekkan 20%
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


# Kaki kanan - dipendekkan 20%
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
def draw_model_ukm_laos(ctx, x=0, y=0, scale=1.0):

    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)

    # Tangan dan kepala
    tangan_kiri(ctx)
    tangan_kanan(ctx)

    hijab_belakang(ctx)

    ellipse(ctx, 250, 125, 96, 80, skin)
    pinggir(ctx)

    mata_kiri(ctx)
    mata_kanan(ctx)
    ciput_hijab(ctx)
    mulut(ctx)

    # Badan dan kaki
    badannya(ctx)
    kaki_kiri(ctx)
    kaki_kanan(ctx)

    ctx.restore()
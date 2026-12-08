import math
import cairo
import pygame

BASE_W, BASE_H = 360, 270


def gambar_kaki(ctx, sisi="kiri"):
    s = -1 if sisi == "kiri" else 1

    # Celana
    ctx.set_source_rgb(0.318, 0.455, 0.612)
    ctx.move_to(20 * s, 310)
    ctx.line_to(20 * s, 370)
    ctx.curve_to(20 * s, 385, 0, 385, 0, 370)
    ctx.line_to(0, 310)
    ctx.close_path()
    ctx.fill()

    # Sepatu
    ctx.set_source_rgb(0, 0, 0)
    ctx.move_to(20 * s, 370)
    ctx.curve_to(20 * s, 385, 0, 385, 0, 370)
    ctx.close_path()
    ctx.fill()

    # Garis tepi
    ctx.move_to(20 * s, 310)
    ctx.line_to(20 * s, 370)
    ctx.curve_to(20 * s, 385, 0, 385, 0, 370)
    ctx.line_to(0, 310)
    ctx.set_line_width(2)
    ctx.stroke()


def gambar_tangan(ctx, sisi="kiri", sudut_derajat=0):
    s = -1 if sisi == "kiri" else 1

    ctx.save()
    if sudut_derajat != 0:
        pivot_x, pivot_y = 15 * s, 230
        ctx.translate(pivot_x, pivot_y)
        ctx.rotate(math.radians(sudut_derajat))
        ctx.translate(-pivot_x, -pivot_y)

    # Kulit
    ctx.set_source_rgb(0.988, 0.898, 0.749)
    ctx.move_to(20 * s, 230)
    ctx.line_to(40 * s, 310)
    ctx.curve_to(40 * s, 320, 30 * s, 320, 26 * s, 315)
    ctx.line_to(10 * s, 230)
    ctx.close_path()
    ctx.fill()

    # Lengan baju
    ctx.set_source_rgb(0.137, 0.161, 0.561)
    ctx.move_to(20 * s, 230)
    ctx.line_to(40 * s, 310)
    ctx.line_to(26 * s, 315)
    ctx.line_to(10 * s, 230)
    ctx.close_path()
    ctx.fill()

    # Garis tepi
    ctx.set_source_rgb(0, 0, 0)
    ctx.move_to(20 * s, 230)
    ctx.line_to(40 * s, 310)
    ctx.curve_to(40 * s, 320, 30 * s, 320, 26 * s, 315)
    ctx.line_to(10 * s, 230)
    ctx.close_path()
    ctx.set_line_width(2)
    ctx.stroke()

    ctx.restore()


def gambar_badan(ctx):
    ctx.set_source_rgb(0.137, 0.161, 0.561)
    ctx.move_to(-20, 230)
    ctx.line_to(-20, 310)
    ctx.line_to(20, 310)
    ctx.line_to(20, 230)
    ctx.close_path()
    ctx.fill_preserve()

    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2)
    ctx.stroke()

    # Garis kuning baju
    ctx.set_source_rgb(1, 0.745, 0)
    ctx.move_to(-20, 265)
    ctx.line_to(20, 265)
    ctx.set_line_width(2)
    ctx.stroke()


def gambar_kepala_dan_wajah(ctx):
    # Kepala
    ctx.set_source_rgb(0.988, 0.898, 0.749)
    ctx.arc(0, 200, 50, 0, 2 * math.pi)
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2)
    ctx.stroke()

    # Mata
    for s in (-1, 1):
        ctx.set_source_rgb(1, 1, 1)
        ctx.arc(25 * s, 200, 25, 0, 2 * math.pi)
        ctx.fill()

        ctx.set_source_rgb(0.482, 0.973, 1)
        ctx.arc(20 * s, 200, 20, 0, 2 * math.pi)
        ctx.fill()

        ctx.set_source_rgb(0, 0, 0)
        ctx.arc(15 * s, 200, 15, 0, 2 * math.pi)
        ctx.fill()

        ctx.set_source_rgb(1, 1, 1)
        ctx.arc(15 * s, 200, 9, 0, 2 * math.pi)
        ctx.fill()

        ctx.set_source_rgb(0, 0, 0)
        ctx.arc(25 * s, 200, 25, 0, 2 * math.pi)
        ctx.set_line_width(2)
        ctx.stroke()

    # Mulut
    ctx.set_source_rgb(0, 0, 0)
    ctx.move_to(-10, 230)
    ctx.curve_to(-5, 240, 5, 240, 10, 230)
    ctx.set_line_width(2)
    ctx.stroke()


def gambar_cewe(ctx, x=0, y=0, sudut_lambai=0):
    ctx.save()
    ctx.translate(x, y)

    # Rambut belakang
    ctx.set_source_rgb(0.22, 0.15, 0.12)
    ctx.move_to(0, 142)
    ctx.curve_to(58, 142, 68, 195, 60, 255)
    ctx.curve_to(30, 268, -30, 268, -60, 255)
    ctx.curve_to(-68, 195, -58, 142, 0, 142)
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2)
    ctx.stroke()

    gambar_kaki(ctx, "kiri")
    gambar_kaki(ctx, "kanan")
    gambar_tangan(ctx, "kiri", sudut_derajat=sudut_lambai)
    gambar_tangan(ctx, "kanan")
    gambar_badan(ctx)
    gambar_kepala_dan_wajah(ctx)

    # Rambut depan
    ctx.set_source_rgb(0.22, 0.15, 0.12)
    ctx.move_to(-50, 196)
    ctx.curve_to(-52, 152, -22, 143, 0, 143)
    ctx.curve_to(22, 143, 52, 152, 50, 196)
    ctx.curve_to(44, 176, 25, 174, 6, 178)
    ctx.line_to(0, 166)
    ctx.line_to(-6, 178)
    ctx.curve_to(-25, 174, -44, 176, -50, 196)
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2)
    ctx.stroke()

    ctx.restore()


def gambar_cowo(ctx, x=0, y=0):
    ctx.save()
    ctx.translate(x, y)

    gambar_kaki(ctx, "kiri")
    gambar_kaki(ctx, "kanan")
    gambar_tangan(ctx, "kiri")
    gambar_tangan(ctx, "kanan")
    gambar_badan(ctx)
    gambar_kepala_dan_wajah(ctx)

    # Rambut cowo
    ctx.set_source_rgb(0.15, 0.15, 0.18)
    ctx.move_to(-50, 196)
    ctx.curve_to(-56, 168, -44, 148, -22, 144)
    ctx.line_to(-14, 134)
    ctx.curve_to(-6, 140, 4, 138, 10, 133)
    ctx.curve_to(18, 140, 28, 142, 36, 147)
    ctx.curve_to(52, 158, 56, 174, 50, 196)
    ctx.line_to(44, 182)
    ctx.curve_to(36, 172, 24, 172, 16, 177)
    ctx.line_to(10, 166)
    ctx.curve_to(2, 174, -4, 176, -10, 178)
    ctx.line_to(-16, 166)
    ctx.curve_to(-24, 172, -36, 172, -44, 182)
    ctx.close_path()
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2)
    ctx.stroke()

    ctx.restore()

def render_obstacle_bpn(sudut_lambai=130, scale=0.6):
    w = int(BASE_W * scale)
    h = int(BASE_H * scale)

    cairo_surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    ctx = cairo.Context(cairo_surf)

    ctx.scale(scale, scale)
    ctx.translate(BASE_W / 2, -120)

    gambar_cewe(ctx, -75, 0, sudut_lambai=sudut_lambai)
    gambar_cowo(ctx, 75, 0)

    pg_surf = pygame.image.frombuffer(cairo_surf.get_data(), (w, h), "BGRA")
    return pg_surf.convert_alpha() if pygame.display.get_surface() else pg_surf.copy()

def buat_frames_obstacle_bpn(scale=0.6, jumlah_frame=20):
    frames = []
    for i in range(jumlah_frame):
        fase = (2 * math.pi * i) / jumlah_frame
        sudut_lambai = 130 + 18 * math.sin(fase)
        frames.append(render_obstacle_bpn(sudut_lambai, scale))
    return frames

def buat_hitbox_obstacle_bpn(pos_midbottom, scale=0.6):
    hitbox = pygame.Rect(0, 0, int(210 * scale), int(235 * scale))
    hitbox.midbottom = pos_midbottom
    return hitbox

def gambar_obstacle_bpn(ctx, x, y_tanah, waktu=0.0, scale=0.45):
    sudut_lambai = 130 + 18 * math.sin(waktu * 6)

    ctx.save()
    ctx.translate(x, y_tanah)
    ctx.scale(scale, scale)
    ctx.translate(0, -382)

    gambar_cewe(ctx, -75, 0, sudut_lambai=sudut_lambai)
    gambar_cowo(ctx, 75, 0)
    ctx.restore()
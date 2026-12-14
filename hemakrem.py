import math
import cairo
import pygame

skin = (0.933, 0.847, 0.773)
rambut = (0.98, 0.941, 0.745)
cream = (1.0, 0.992, 0.816)
derajat = math.pi / 180

def buat_hitbox_obstacle_hemakrem(x, y, scale=0.35):
    offset_x = 185.0 * scale
    offset_y = 42.0 * scale
    w = 130.0 * scale
    h = 356.0 * scale  

    return pygame.Rect(
        int(x + offset_x),
        int(y + offset_y),
        int(w),
        int(h),
    )

def ellipse(ctx, x, y, rx, ry, warna):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    ctx.set_source_rgb(*warna)

def pinggir(ctx):
    ctx.fill_preserve()
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.stroke()

def rambut_belakang(ctx, x, y, lebar, tinggi, warna):
    ctx.set_source_rgb(*warna)
    ctx.rectangle(x, y, lebar, tinggi)
    pinggir(ctx)

def badannya(ctx, x, y, lebar, tinggi, warna):
    ctx.set_source_rgb(*warna)
    ctx.rectangle(x, y, lebar, tinggi)
    pinggir(ctx)

def tangan_kiri(ctx, x, y, ujung, warna):
    ctx.set_source_rgb(*warna)
    ctx.move_to(x, y)
    p = math.sqrt(3969)
    x1 = (20 * (p + 30)) / p
    y1 = (63 * (p + 30)) / p
    ctx.line_to(x - 20, y + 63)
    ctx.curve_to(
        x - x1,
        y + y1,
        x - x1 + ((30 * math.sqrt(2)) / 2),
        y + y1 + ((30 * math.sqrt(2)) / 2),
        x - 20 + (32.5 / 2),
        y + 63 + math.sqrt(264.0625),
    )
    ctx.line_to(x, ujung)
    ctx.close_path()
    pinggir(ctx)

def mata_kiri(ctx, x, y, warna):
    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(x, y, 45, 0, 2 * math.pi)
    pinggir(ctx)

    ctx.set_source_rgb(*warna)
    ctx.arc(x + 6, y, 38, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(0, 0, 0)
    ctx.arc(x + 11, y, 34, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(x + 11, y, 20, 0, 2 * math.pi)
    ctx.fill()

def rambut_poni(ctx, x, y, rx, ry, warna):
    ctx.set_source_rgb(*warna)
    ctx.arc(x + 70, y - 195, 150, 85 * derajat, 117 * derajat)
    ctx.arc(x - 70, y - 195, 150, 63 * derajat, 95 * derajat)
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 210 * derajat, 330 * derajat)
    ctx.restore()
    pinggir(ctx)

def mulut(ctx, x, y):
    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(2.5)
    ctx.move_to(x, y)
    ctx.curve_to(x, y + 7, x + 20, y + 7, x + 20, y)
    ctx.stroke()

def kaki_kiri(ctx, x, y):
    ctx.set_source_rgb(0, 0, 0)
    ctx.move_to(x, y)
    ctx.line_to(x, y + 77)
    ctx.curve_to(x, y + 100, x + 32.5, y + 100, x + 32.5, y + 77)
    ctx.line_to(x + 32.5, y)
    ctx.close_path()
    pinggir(ctx)

    ctx.set_source_rgb(1, 1, 1)
    ctx.rectangle(x, y, 33.5, 70)
    pinggir(ctx)

    ctx.set_source_rgb(1, 1, 1)
    ctx.arc(x + 16.75, y + 82, 10, 2 * math.pi, math.pi)
    pinggir(ctx)

def gambar_model_hemakrem(ctx, x=0, y=0, scale=0.35):
    cx = 250.0 

    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)

    rambut_belakang(ctx, 150, 125, 200, 90, rambut)
    badannya(ctx, 211, 202, 78, 101, rambut)
    tangan_kiri(ctx, 211, 202, 218, skin)

    ctx.save()
    ctx.translate(cx, 0)
    ctx.scale(-1, 1)
    ctx.translate(-cx, 0)
    tangan_kiri(ctx, 211, 202, 218, skin)
    ctx.restore()

    ellipse(ctx, 250, 125, 100, 83, skin)
    pinggir(ctx)

    mata_kiri(ctx, 195, 128, cream)
    kaki_kiri(ctx, 211, 303)

    ctx.save()
    ctx.translate(cx, 0)
    ctx.scale(-1, 1)
    ctx.translate(-cx, 0)
    mata_kiri(ctx, 195, 128, cream)
    kaki_kiri(ctx, 211, 303)
    ctx.restore()

    rambut_poni(ctx, 250, 125, 100, 83, cream)
    mulut(ctx, 240, 183)

    ctx.restore()
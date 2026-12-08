import math
import cairo
import pygame

try:
    POSTER_IMG = cairo.ImageSurface.create_from_png("poster_oprec.png")
except Exception:
    POSTER_IMG = None


def gambar_obstacle_poster(ctx, x, y_center, waktu=0.0, scale=0.45):
    hover_y = math.sin(waktu * 7.0) * 6.0
    tilt_rad = math.sin(waktu * 5.0) * 0.08

    ctx.save()
    ctx.translate(x, y_center + hover_y)
    ctx.rotate(tilt_rad)
    ctx.scale(scale, scale)

    ctx.translate(-350, -275)

    ctx.move_to(250, 250)
    ctx.line_to(340, 150)
    ctx.curve_to(370, 170, 420, 240, 450, 320)
    ctx.line_to(340, 400)
    ctx.curve_to(300, 250, 250, 250, 250, 250)
    ctx.close_path()

    ctx.save()
    ctx.clip_preserve()

    if POSTER_IMG is not None:
        ctx.scale(0.1333, 0.1333)
        ctx.translate(1690, 1555)
        shear_matrix = cairo.Matrix(1.0, -0.65, 0.6, 1.0, 0.0, 0.0)
        ctx.transform(shear_matrix)
        ctx.set_source_surface(POSTER_IMG, 0, 0)
        ctx.paint()
    else:
        ctx.set_source_rgb(0.96, 0.94, 0.88)
        ctx.fill_preserve()

    ctx.restore()

    ctx.set_source_rgb(0, 0, 0)
    ctx.set_line_width(1.5)
    ctx.stroke()

    ctx.restore()


def buat_hitbox_obstacle_poster(x, y_center, scale=0.45):
    lebar = int(145 * scale)
    tinggi = int(220 * scale)
    rect = pygame.Rect(0, 0, lebar, tinggi)
    rect.center = (int(x), int(y_center))
    return rect
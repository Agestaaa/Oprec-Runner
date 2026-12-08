import math
import os
import cairo
import pygame

BASE_W, BASE_H = 600.0, 1100.0
KAKI_BOTTOM_Y = 1045.0
BANNER_BOX = (130.0, 100.0, 340.0, 880.0)  # bx, by, bw, bh

_CACHED_IMG = None
_CACHED_FILENAME = None


def _get_poster_image(nama_file="poster_oprec.png"):
    """Load PNG poster sekali saja (di-cache) agar performa gameplay tetap lancar."""
    global _CACHED_IMG, _CACHED_FILENAME
    if _CACHED_FILENAME == nama_file:
        return _CACHED_IMG

    _CACHED_FILENAME = nama_file
    _CACHED_IMG = None

    folder_lokal = os.path.dirname(os.path.abspath(__file__))
    path_foto = os.path.join(folder_lokal, nama_file)
    if os.path.exists(path_foto):
        _CACHED_IMG = cairo.ImageSurface.create_from_png(path_foto)
    return _CACHED_IMG


def _gambar_papan_dan_foto(ctx, bx, by, bw, bh, nama_file="poster_oprec.png"):
    """Gambar papan banner gradasi, foto poster di dalamnya, dan lubang sudut."""
    grad = cairo.LinearGradient(bx, by, bx, by + bh)
    grad.add_color_stop_rgb(0.0, 1.0, 0.86, 0.42)
    grad.add_color_stop_rgb(1.0, 0.95, 0.56, 0.14)

    ctx.set_source(grad)
    ctx.rectangle(bx, by, bw, bh)
    ctx.fill_preserve()

    ctx.set_source_rgb(0.85, 0.48, 0.1)
    ctx.set_line_width(3)
    ctx.stroke()

    img = _get_poster_image(nama_file)
    if img is not None:
        lebar_asli = img.get_width()
        tinggi_asli = img.get_height()

        skala_foto = max(bw / lebar_asli, bh / tinggi_asli)
        lebar_baru = lebar_asli * skala_foto
        tinggi_baru = tinggi_asli * skala_foto

        geser_x = bx + (bw - lebar_baru) / 2.0
        geser_y = by + (bh - tinggi_baru) / 2.0

        ctx.save()
        ctx.rectangle(bx, by, bw, bh)
        ctx.clip()

        ctx.translate(geser_x, geser_y)
        ctx.scale(skala_foto, skala_foto)
        ctx.set_source_surface(img, 0, 0)
        ctx.paint()
        ctx.restore()

    jarak = 14.0
    titik = [
        (bx + jarak, by + jarak),
        (bx + bw - jarak, by + jarak),
        (bx + jarak, by + bh - jarak),
        (bx + bw - jarak, by + bh - jarak),
    ]
    ctx.set_source_rgb(0.45, 0.45, 0.45)
    for sx, sy in titik:
        ctx.arc(sx, sy, 7, 0, 2 * math.pi)
        ctx.fill()


# --- OBSTACLE 1: X-BANNER (dengan tiang & kaki penyangga) ---

def buat_hitbox_obstacle_xbanner(x, y, scale=0.22, pad_x=18.0, pad_y=12.0):
    w = BASE_W * scale
    h = KAKI_BOTTOM_Y * scale
    px = pad_x * scale
    py = pad_y * scale
    return pygame.Rect(
        int(x + px),
        int(y + py),
        int(max(1.0, w - 2.0 * px)),
        int(max(1.0, h - py)),
    )


def gambar_obstacle_xbanner(ctx, x, y, waktu=0.0, scale=0.22, nama_file="poster_oprec.png"):
    bx, by, bw, bh = BANNER_BOX

    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)

    # Tiang penyangga X (dipertebal agar tetap terlihat saat di-scale kecil)
    ctx.set_source_rgb(0.18, 0.19, 0.22)
    ctx.set_line_width(20)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)

    # Kaki penyangga bagian bawah
    ctx.move_to(bx + bw / 2.0, by + bh / 2.0)
    ctx.line_to(bx + bw + 55.0, by + bh + 65.0)
    ctx.stroke()

    # Garis diagonal X kiri-atas ke kanan-bawah
    ctx.move_to(bx - 25.0, by - 35.0)
    ctx.line_to(bx + bw + 25.0, by + bh + 35.0)
    ctx.stroke()

    # Garis diagonal X kanan-atas ke kiri-bawah
    ctx.move_to(bx + bw + 25.0, by - 35.0)
    ctx.line_to(bx - 25.0, by + bh + 35.0)
    ctx.stroke()

    _gambar_papan_dan_foto(ctx, bx, by, bw, bh, nama_file=nama_file)
    ctx.restore()


# --- OBSTACLE 2: POSTER SAJA (tanpa tiang/kaki X) ---

def buat_hitbox_obstacle_poster(x, y, scale=0.22, pad_x=135.0, pad_y=105.0):
    _, _, bw, bh = BANNER_BOX
    w = bw * scale
    h = bh * scale
    px = pad_x * scale
    py = pad_y * scale
    return pygame.Rect(
        int(x + px),
        int(y + py),
        int(max(1.0, w - 2.0 * px)),
        int(max(1.0, h - 2.0 * py)),
    )


def gambar_obstacle_poster(ctx, x, y, waktu=0.0, scale=0.22, nama_file="poster_oprec.png"):
    _, _, bw, bh = BANNER_BOX
    bx, by = 0.0, 0.0

    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    _gambar_papan_dan_foto(ctx, bx, by, bw, bh, nama_file=nama_file)
    ctx.restore()
import os
import cairo

_CACHED_IMG = None
_CACHED_FILENAME = None


def _get_baliho_image(nama_file="selamat.png"):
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


def gambar_baliho(ctx, x, y, scale=0.55, nama_file="selamat.png"):
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    ctx.translate(-250, -500) 

    def pinggir():
        ctx.fill_preserve()
        ctx.set_source_rgb(0, 0, 0)
        ctx.set_line_width(2.5)
        ctx.stroke()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(110, 20, 280, 340)
    pinggir()

    bx, by, bw, bh = 125.0, 35.0, 250.0, 310.0
    ctx.set_source_rgb(1, 1, 1)
    ctx.rectangle(bx, by, bw, bh)
    ctx.fill()

    poster_img = _get_baliho_image(nama_file)
    if poster_img is not None:
        img_w = poster_img.get_width()
        img_h = poster_img.get_height()

        ctx.save()
        ctx.rectangle(bx, by, bw, bh)
        ctx.clip()

        skala = max(bw / img_w, bh / img_h)
        geser_x = bx + (bw - img_w * skala) / 2.0
        geser_y = by + (bh - img_h * skala) / 2.0

        ctx.translate(geser_x, geser_y)
        ctx.scale(skala, skala)
        ctx.set_source_surface(poster_img, 0, 0)
        ctx.paint()
        ctx.restore()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(110, 360, 15, 140)
    pinggir()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(375, 360, 15, 140)
    pinggir()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(210, 360, 15, 140)
    pinggir()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(275, 360, 15, 140)
    pinggir()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(110, 380, 280, 13)
    pinggir()

    ctx.restore()
from io import BytesIO
import cairo
from PIL import Image, ImageFilter

_BLUR_PAD = 20
_CACHE_BURAM = {}

def _gambar_vektor_gedung(ctx):
    def pinggir():
        ctx.fill_preserve()
        ctx.set_source_rgb(0, 0, 0)
        ctx.set_line_width(2.5)
        ctx.stroke()

    ctx.set_source_rgb(0.57, 0.57, 0.60)
    ctx.rectangle(100, 0, 300, 500)
    pinggir()

    for i in range(6):
        for j in range(5):
            ctx.set_source_rgb(1, 1, 0.878)
            ctx.rectangle(115 + (j * 57), 12 + (i * 78), 42, 66)
            ctx.fill()

def _get_surface_gedung_buram(blur_radius=3.5):
    """Render & blur gedung sekali saja lalu simpan di cache agar FPS tetap lancar."""
    if blur_radius in _CACHE_BURAM:
        return _CACHE_BURAM[blur_radius]

    w = 500 + _BLUR_PAD * 2
    h = 500 + _BLUR_PAD * 2

    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
    tmp_ctx = cairo.Context(surf)
    tmp_ctx.set_source_rgba(1, 1, 1, 0)
    tmp_ctx.paint()

    tmp_ctx.translate(_BLUR_PAD, _BLUR_PAD)
    _gambar_vektor_gedung(tmp_ctx)
    surf.flush()

    pil_img = Image.frombuffer(
        "RGBA",
        (w, h),
        bytes(surf.get_data()),
        "raw",
        "BGRA",
        0,
        1,
    )
    gedung_buram = pil_img.filter(ImageFilter.GaussianBlur(radius=blur_radius))

    # Konversi kembali ke Cairo ImageSurface melalui buffer memori (tanpa simpan file)
    buf = BytesIO()
    gedung_buram.save(buf, format="PNG")
    buf.seek(0)

    cairo_buram = cairo.ImageSurface.create_from_png(buf)
    _CACHE_BURAM[blur_radius] = cairo_buram
    return cairo_buram

def gambar_gedung(ctx, x, y, scale=0.5, buram=False, blur_radius=3.5):
    """Gambar background gedung dengan titik tumpu tengah-bawah di (x, y)."""
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(scale, scale)
    ctx.translate(-250, -500) 

    if buram:
        surf_buram = _get_surface_gedung_buram(blur_radius)
        ctx.set_source_surface(surf_buram, -_BLUR_PAD, -_BLUR_PAD)
        ctx.paint()
    else:
        _gambar_vektor_gedung(ctx)

    ctx.restore()
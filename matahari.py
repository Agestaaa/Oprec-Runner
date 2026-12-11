import math

def gambar_matahari(ctx, x, y, waktu=0.0, scale=0.35):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(waktu * 0.25)
    ctx.scale(scale, scale)

    ctx.translate(-250, -250)

    ctx.set_source_rgb(1, 0.8, 0)
    ctx.arc(250, 250, 100, 0, 2 * math.pi)
    ctx.fill()

    ctx.set_source_rgb(1, 0.6, 0)
    ctx.set_line_width(10)

    ctx.move_to(350, 250)
    ctx.line_to(400, 250)
    ctx.move_to(321, 321)
    ctx.line_to(356, 356)
    ctx.move_to(250, 350)
    ctx.line_to(250, 400)
    ctx.move_to(179, 321)
    ctx.line_to(144, 356)
    ctx.move_to(150, 250)
    ctx.line_to(100, 250)
    ctx.move_to(179, 179)
    ctx.line_to(144, 144)
    ctx.move_to(250, 150)
    ctx.line_to(250, 100)
    ctx.move_to(321, 179)
    ctx.line_to(356, 144)

    ctx.stroke()
    ctx.restore()
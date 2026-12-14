import math
import cairo

# Palette warna
OUTLINE = (0.13, 0.11, 0.10)
SKIN = (0.92, 0.72, 0.56)
BLUSH = (0.90, 0.52, 0.50)
HAIR = (0.14, 0.12, 0.12)
HAIR_HIGHLIGHT = (0.30, 0.32, 0.38)

OUTER_SHIRT = (0.26, 0.44, 0.62)    # Kemeja outer flanel biru
OUTER_CHECK = (0.20, 0.35, 0.50)    # Motif garis flanel
INNER_TEE = (0.96, 0.96, 0.94)      # Kaos daleman putih
JEANS = (0.22, 0.27, 0.36)          # Celana jeans gelap
SNEAKERS = (0.85, 0.28, 0.26)       # Sneakers merah bata
SOLE = (0.96, 0.96, 0.94)           # Sol sepatu putih
BACKPACK = (0.22, 0.23, 0.27)       # Tas ransel kuliah
BACKPACK_DARK = (0.15, 0.16, 0.19)  # Kantong ransel

FOOT_OFFSET_Y = 123.0


def _draw_path(ctx, color, width=3.2):
    ctx.set_source_rgb(*color)
    ctx.fill_preserve()
    ctx.set_source_rgb(*OUTLINE)
    ctx.set_line_width(width)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.stroke()


def _ellipse(ctx, cx, cy, rx, ry, color, width=3.2):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(rx, ry)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.restore()
    _draw_path(ctx, color, width)


def _draw_side_leg(ctx, hip_x, hip_y, angle_deg):
    ctx.save()
    ctx.translate(hip_x, hip_y)
    ctx.rotate(math.radians(angle_deg))

    # Celana jeans
    ctx.move_to(-6.5, 0)
    ctx.curve_to(-6.5, -5, 6.5, -5, 6.5, 0)
    ctx.line_to(6.5, 16)
    ctx.line_to(-6.5, 16)
    ctx.close_path()
    _draw_path(ctx, JEANS, 3.0)

    # Sneakers profil hadap kanan
    ctx.move_to(-7.0, 15)
    ctx.line_to(-7.5, 21)
    ctx.curve_to(-7.5, 23.5, -5.0, 24.0, -2.0, 24.0)
    ctx.line_to(10.5, 24.0)
    ctx.curve_to(14.5, 24.0, 15.5, 19.5, 12.0, 17.5)
    ctx.curve_to(8.5, 15.8, 7.0, 15.2, 6.0, 15.0)
    ctx.close_path()
    _draw_path(ctx, SNEAKERS, 3.0)

    # Sol putih datar
    ctx.move_to(-6.8, 21.2)
    ctx.line_to(13.0, 21.2)
    ctx.set_source_rgb(*SOLE)
    ctx.set_line_width(2.2)
    ctx.stroke()

    ctx.restore()


def _draw_side_arm(ctx, sh_x, sh_y, angle_deg):
    ctx.save()
    ctx.translate(sh_x, sh_y)
    ctx.rotate(math.radians(angle_deg))

    # Lengan kemeja flanel
    ctx.move_to(-5.5, 0)
    ctx.curve_to(-5.5, -5, 5.5, -5, 5.5, 0)
    ctx.line_to(6.0, 11)
    ctx.line_to(-6.0, 11)
    ctx.close_path()
    _draw_path(ctx, OUTER_SHIRT, 3.0)

    # Lipatan ujung lengan putih
    ctx.move_to(-5.8, 10.5)
    ctx.line_to(5.8, 10.5)
    ctx.set_source_rgb(*INNER_TEE)
    ctx.set_line_width(2.4)
    ctx.stroke()

    # Telapak tangan bulat
    _ellipse(ctx, 0, 16, 5.2, 5.2, SKIN, 3.0)

    ctx.restore()


def draw_character_base(ctx, x, y, pose):
    ctx.save()
    ctx.translate(x, y + pose.get("bob_y", 0))
    ctx.rotate(math.radians(pose.get("lean", 0)))

    # 1. Kaki Belakang
    _draw_side_leg(ctx, -1, 99, pose["back_leg"])

    # 2. Kaki Depan
    _draw_side_leg(ctx, 2, 99, pose["front_leg"])

    # Transformasi khusus tubuh bagian atas (pinggang ke atas) saat menunduk
    ctx.save()
    ctx.translate(0, 99)
    ctx.rotate(math.radians(pose.get("upper_lean", 0)))
    ctx.scale(1.0, pose.get("torso_scale_y", 1.0))
    ctx.translate(0, -99)

    # 3. Tangan Belakang
    _draw_side_arm(ctx, 4, 71, pose["back_arm"])

    # 4. Tas Ransel di Punggung
    ctx.save()
    ctx.translate(0, pose.get("bag_lift", 0))
    ctx.move_to(-14, 65)
    ctx.curve_to(-28, 66, -32, 82, -29, 96)
    ctx.curve_to(-27, 102, -16, 101, -13, 94)
    ctx.close_path()
    _draw_path(ctx, BACKPACK, 3.0)

    ctx.move_to(-29, 82)
    ctx.curve_to(-33, 89, -29, 97, -21, 97)
    ctx.curve_to(-17, 97, -15, 91, -18, 84)
    ctx.close_path()
    _draw_path(ctx, BACKPACK_DARK, 2.4)
    ctx.restore()

    # 5. Badan Trapesium Hadap Kanan
    ctx.move_to(-15, 66)
    ctx.line_to(14, 66)
    ctx.line_to(19, 98)
    ctx.curve_to(6, 101, -8, 101, -19, 98)
    ctx.close_path()
    _draw_path(ctx, OUTER_SHIRT, 3.2)

    # Kaos putih daleman di sisi kanan
    ctx.move_to(8, 66)
    ctx.line_to(14, 66)
    ctx.line_to(19, 98)
    ctx.line_to(11, 99)
    ctx.close_path()
    _draw_path(ctx, INNER_TEE, 2.6)

    # Motif flanel
    ctx.set_source_rgb(*OUTER_CHECK)
    ctx.set_line_width(1.6)
    for hy in [76, 86, 94]:
        ctx.move_to(-15, hy)
        ctx.line_to(9, hy)
        ctx.stroke()

    # Tali tas ransel
    ctx.move_to(-8, 66)
    ctx.line_to(-4, 99)
    ctx.line_to(2, 99)
    ctx.line_to(-2, 66)
    ctx.close_path()
    _draw_path(ctx, BACKPACK, 2.4)

    # 6. Kepala & Rambut (dikompensasi skala Y agar kepala tidak gepeng)
    ctx.save()
    scale_y = pose.get("torso_scale_y", 1.0)
    if scale_y != 1.0:
        ctx.translate(0, 65)
        ctx.scale(1.0, 1.0 / scale_y)
        ctx.translate(0, -65)

    _ellipse(ctx, 0, 35, 35, 30, SKIN, 3.2)

    ctx.move_to(-16, 61)
    ctx.curve_to(-32, 56, -39, 43, -38, 28)
    ctx.curve_to(-37, 10, -21, 1, 0, 1)
    ctx.curve_to(19, 1, 33, 10, 34, 26)
    ctx.line_to(27, 20)
    ctx.line_to(20, 27)
    ctx.line_to(12, 19)
    ctx.line_to(4, 27)
    ctx.line_to(-4, 19)
    ctx.line_to(-11, 27)
    ctx.line_to(-13, 35)
    ctx.line_to(-22, 35)
    ctx.line_to(-22, 52)
    ctx.curve_to(-20, 57, -18, 60, -16, 61)
    ctx.close_path()
    _draw_path(ctx, HAIR, 3.2)

    # Telinga
    _ellipse(ctx, -18, 43, 6.0, 8.0, SKIN, 3.2)

    # Highlight rambut
    ctx.set_source_rgb(*HAIR_HIGHLIGHT)
    ctx.set_line_width(2.8)
    ctx.move_to(-18, 12)
    ctx.curve_to(-10, 7, -2, 6, 4, 8)
    ctx.stroke()
    ctx.move_to(10, 9)
    ctx.curve_to(16, 10, 21, 13, 24, 16)
    ctx.stroke()

    # Pipi merona
    ctx.save()
    ctx.set_source_rgba(*BLUSH, 0.55)
    ctx.translate(10, 50)
    ctx.scale(6.0, 3.2)
    ctx.arc(0, 0, 1, 0, 2 * math.pi)
    ctx.fill()
    ctx.restore()

    # Mata Kiri & Kanan
    _ellipse(ctx, 7, 40, 8.8, 10.5, (1, 1, 1), 3.0)
    _ellipse(ctx, 9.5, 40, 5.2, 6.5, OUTLINE, 0)
    _ellipse(ctx, 7.2, 37, 2.0, 2.4, (1, 1, 1), 0)

    _ellipse(ctx, 26, 40, 7.2, 10.2, (1, 1, 1), 3.0)
    _ellipse(ctx, 28.2, 40, 4.4, 6.2, OUTLINE, 0)
    _ellipse(ctx, 26.2, 37, 1.8, 2.3, (1, 1, 1), 0)

    # Mulut
    if pose.get("mouth_open", False):
        _ellipse(ctx, 20, 54.5, 2.4, 2.8, (0.85, 0.35, 0.35), 2.2)
    else:
        ctx.move_to(16, 54)
        ctx.curve_to(18.5, 56.5, 21.5, 56.5, 23.5, 54)
        ctx.set_source_rgb(*OUTLINE)
        ctx.set_line_width(2.6)
        ctx.stroke()

    ctx.restore()

    # 7. Tangan Depan
    _draw_side_arm(ctx, -2, 72, pose["front_arm"])

    ctx.restore()
    ctx.restore()


def draw_run_1(ctx, x, y):
    """Pose Lari 1: Kaki kanan maju, kaki kiri mundur"""
    draw_character_base(ctx, x, y, {
        "bob_y": 0,
        "lean": 10,
        "bag_lift": 0,
        "front_leg": -40,
        "back_leg": 40,
        "front_arm": 42,
        "back_arm": -42,
    })


def draw_run_2(ctx, x, y):
    """Pose Lari 2: Kaki kiri maju, kaki kanan mundur"""
    draw_character_base(ctx, x, y, {
        "bob_y": -3,
        "lean": 10,
        "bag_lift": 0,
        "front_leg": 40,
        "back_leg": -40,
        "front_arm": -42,
        "back_arm": 42,
    })


def draw_jump(ctx, x, y):
    """Pose Lompat Naik: Kedua kaki ke belakang, tangan terangkat ke atas"""
    draw_character_base(ctx, x, y, {
        "bob_y": 0,
        "lean": 8,
        "bag_lift": 2,
        "front_leg": 28,
        "back_leg": 42,
        "front_arm": -145,
        "back_arm": -125,
    })


def draw_fall(ctx, x, y):
    """Pose Jatuh Turun: Kaki siap mendarat ke depan-bawah, tangan melambai ke atas, tas terangkat"""
    draw_character_base(ctx, x, y, {
        "bob_y": 0,
        "lean": -5,
        "bag_lift": -4,
        "front_leg": -22,
        "back_leg": 18,
        "front_arm": -160,
        "back_arm": -140,
        "mouth_open": True,
    })


def draw_crouch_1(ctx, x, y):
    #Pose Nunduk Lari 1
    draw_character_base(ctx, x, y, {
        "bob_y": 2,
        "lean": 0,
        "upper_lean": 38,
        "torso_scale_y": 0.65,
        "bag_lift": 0,
        "front_leg": -28,
        "back_leg": 28,
        "front_arm": 42,
        "back_arm": -42,
    })


def draw_crouch_2(ctx, x, y):
    #Pose Nunduk Lari 2
    draw_character_base(ctx, x, y, {
        "bob_y": 0,
        "lean": 0,
        "upper_lean": 38,
        "torso_scale_y": 0.65,
        "bag_lift": 0,
        "front_leg": 28,
        "back_leg": -28,
        "front_arm": -42,
        "back_arm": 42,
    })
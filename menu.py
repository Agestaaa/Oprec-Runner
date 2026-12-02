import math
import cairo
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BG_COLOR,
    TITLE_COLOR,
    SHADOW_COLOR,
    SUBTITLE_COLOR,
    BUTTON_COLOR,
    BUTTON_HOVER_COLOR,
    PLAY_BUTTON_WIDTH,
    PLAY_BUTTON_HEIGHT,
    PLAY_BUTTON_Y,
)


class Menu:
    def __init__(self):
        self.anim_timer = 0.0
        self.button_x = (SCREEN_WIDTH - PLAY_BUTTON_WIDTH) / 2
        self.button_y = PLAY_BUTTON_Y
        self.button_w = PLAY_BUTTON_WIDTH
        self.button_h = PLAY_BUTTON_HEIGHT
        self.text_items = []
        self.button_items = []

    def update(self, dt):
        self.anim_timer += dt

    def is_hovered(self, mouse_x, mouse_y):
        return (
            self.button_x <= mouse_x <= self.button_x + self.button_w
            and self.button_y <= mouse_y <= self.button_y + self.button_h
        )

    def handle_click(self, mouse_x, mouse_y):
        return self.is_hovered(mouse_x, mouse_y)

    def _rounded_rect(self, ctx, x, y, w, h, r):
        ctx.new_sub_path()
        ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0)
        ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
        ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
        ctx.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
        ctx.close_path()

    def draw(self, ctx, mouse_x=0, mouse_y=0):
        self.text_items = []
        self.button_items = []

        # Latar belakang polos
        ctx.save()
        ctx.set_source_rgb(BG_COLOR[0] / 255.0, BG_COLOR[1] / 255.0, BG_COLOR[2] / 255.0)
        ctx.rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
        ctx.fill()
        ctx.restore()

        # judul
        title_y = 175

        self.text_items.append(
            ("OprecRunner", SCREEN_WIDTH / 2 + 3, title_y + 3, 68, SHADOW_COLOR)
        )
        self.text_items.append(
            ("OprecRunner", SCREEN_WIDTH / 2, title_y, 68, TITLE_COLOR)
        )
        self.text_items.append(
            ("Menu Utama", SCREEN_WIDTH / 2, title_y + 52, 26, SUBTITLE_COLOR)
        )

        # Tombol mulai
        hovered = self.is_hovered(mouse_x, mouse_y)
        btn_color = BUTTON_HOVER_COLOR if hovered else BUTTON_COLOR
        radius = 14

        ctx.save()
        ctx.set_source_rgba(0, 0, 0, 0.22)
        self._rounded_rect(ctx, self.button_x + 3, self.button_y + 4, self.button_w, self.button_h, radius)
        ctx.fill()

        ctx.set_source_rgb(btn_color[0] / 255.0, btn_color[1] / 255.0, btn_color[2] / 255.0)
        self._rounded_rect(ctx, self.button_x, self.button_y, self.button_w, self.button_h, radius)
        ctx.fill()
        ctx.restore()

        self.button_items.append(
            (self.button_x, self.button_y, self.button_w, self.button_h, "MULAI")
        )

import math
import random

from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    BG_COLOR,
    GROUND_Y,
    GROUND_COLOR,
    GROUND_LINE_COLOR,
    PLAYER_START_X,
    PLAYER_WALK_SPEED,
    SCROLL_SPEED,
    JUMP_VELOCITY,
    GRAVITY
)

from runner_sprite import (
    FOOT_OFFSET_Y,
    draw_run_1,
    draw_run_2
)

from assets.model_himasif import draw_model_himasif
from assets.model_ukm_laos import draw_model_ukm_laos


class GamePlay:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = float(PLAYER_START_X)
        self.ground_y = float(GROUND_Y - FOOT_OFFSET_Y)
        self.y = self.ground_y
        self.vy = 0.0
        self.is_grounded = True
        self.is_crouching = False
        self.scroll_x = 0.0
        self.walk_phase = 0.0
        self.text_items = []

        # Obstacle
        self.obstacles = []
        self.obstacle_timer = 2.0
        self.obstacle_speed = SCROLL_SPEED
        self.game_over = False

    # Membuat obstacle baru secara random
    def spawn_obstacle(self):
        scale = 0.3

        obstacle_type = random.choice([
            "himasif",
            "ukm_laos"
        ])

        self.obstacles.append({
            "x": float(SCREEN_WIDTH + 20),
            "scale": scale,
            "type": obstacle_type
        })

    # Menggerakkan obstacle
    def update_obstacles(self, dt):
        self.obstacle_timer -= dt

        if self.obstacle_timer <= 0:
            self.spawn_obstacle()
            self.obstacle_timer = random.uniform(1.8, 2.8)

        for obstacle in self.obstacles:
            obstacle["x"] -= self.obstacle_speed * dt

        # Hapus obstacle yang sudah keluar layar
        self.obstacles = [
            obstacle for obstacle in self.obstacles
            if obstacle["x"] > -250
        ]

    # Mengecek tabrakan
    def check_collision(self):
        # Hitbox pemain
        player_left = self.x - 25
        player_right = self.x + 25
        player_top = self.y + 10
        player_bottom = self.y + FOOT_OFFSET_Y - 5

        for obstacle in self.obstacles:
            scale = obstacle["scale"]

            # Hitbox obstacle
            obstacle_left = obstacle["x"]
            obstacle_right = obstacle["x"] + (194 * scale)

            obstacle_top = GROUND_Y - (326.8 * scale)
            obstacle_bottom = GROUND_Y

            if (
                player_right > obstacle_left + (8 * scale)
                and player_left < obstacle_right - (8 * scale)
                and player_bottom > obstacle_top + (8 * scale)
                and player_top < obstacle_bottom
            ):
                return True

        return False

    def update(self, dt, jump_pressed=False, crouch_held=False):
        # Berhenti memperbarui permainan jika Game Over
        if self.game_over:
            return

        # Background bergerak
        self.scroll_x = (
            self.scroll_x + SCROLL_SPEED * dt
        ) % SCREEN_WIDTH

        self.walk_phase += dt * 10.0

        # Lompat
        if jump_pressed and self.is_grounded:
            self.vy = JUMP_VELOCITY
            self.is_grounded = False
            self.is_crouching = False

        # Gravitasi dan gerakan vertikal
        if not self.is_grounded:
            gravity_mult = 1.6 if crouch_held else 1.0
            self.vy += GRAVITY * gravity_mult * dt
            self.y += self.vy * dt

            if self.y >= self.ground_y:
                self.y = self.ground_y
                self.vy = 0.0
                self.is_grounded = True
        else:
            self.is_crouching = crouch_held

        # Update obstacle
        self.update_obstacles(dt)

        # Periksa tabrakan
        if self.check_collision():
            self.game_over = True

    def draw(self, ctx):
        self.text_items = []

        # Latar belakang
        ctx.save()
        ctx.set_source_rgb(
            BG_COLOR[0] / 255.0,
            BG_COLOR[1] / 255.0,
            BG_COLOR[2] / 255.0
        )
        ctx.rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
        ctx.fill()

        # Elemen latar belakang berulang (awan sederhana)
        cloud_spacing = 260.0
        cloud_offset = (self.scroll_x * 0.35) % cloud_spacing
        ctx.set_source_rgba(1.0, 1.0, 1.0, 0.75)

        cx = -cloud_offset

        while cx < SCREEN_WIDTH + cloud_spacing:
            ctx.arc(cx + 50, 110, 22, 0, 2 * math.pi)
            ctx.arc(cx + 72, 102, 26, 0, 2 * math.pi)
            ctx.arc(cx + 96, 110, 20, 0, 2 * math.pi)
            ctx.fill()
            cx += cloud_spacing

        # Tanah
        ctx.set_source_rgb(
            GROUND_COLOR[0] / 255.0,
            GROUND_COLOR[1] / 255.0,
            GROUND_COLOR[2] / 255.0
        )
        ctx.rectangle(
            0,
            GROUND_Y,
            SCREEN_WIDTH,
            SCREEN_HEIGHT - GROUND_Y
        )
        ctx.fill()

        # Garis pijakan tanah
        ctx.set_source_rgb(
            GROUND_LINE_COLOR[0] / 255.0,
            GROUND_LINE_COLOR[1] / 255.0,
            GROUND_LINE_COLOR[2] / 255.0
        )
        ctx.set_line_width(4)
        ctx.move_to(0, GROUND_Y)
        ctx.line_to(SCREEN_WIDTH, GROUND_Y)
        ctx.stroke()

        # Penanda jarak / tekstur tanah
        mark_spacing = 80.0
        mark_offset = self.scroll_x % mark_spacing
        ctx.set_line_width(3)

        mx = -mark_offset

        while mx < SCREEN_WIDTH + mark_spacing:
            ctx.move_to(mx, GROUND_Y + 22)
            ctx.line_to(mx - 22, GROUND_Y + 46)
            ctx.stroke()
            mx += mark_spacing

        ctx.restore()

        # Menggambar obstacle berdasarkan tipe random
        for obstacle in self.obstacles:
            scale = obstacle["scale"]
            obstacle_type = obstacle["type"]

            obstacle_x = obstacle["x"] - (153 * scale)
            obstacle_y = GROUND_Y - (362.8 * scale)

            if obstacle_type == "himasif":
                draw_model_himasif(
                    ctx,
                    obstacle_x,
                    obstacle_y,
                    scale
                )

            elif obstacle_type == "ukm_laos":
                draw_model_ukm_laos(
                    ctx,
                    obstacle_x,
                    obstacle_y,
                    scale
                )

        # Menggambar pemain
        if math.sin(self.walk_phase) >= 0:
            draw_run_1(ctx, self.x, self.y)
        else:
            draw_run_2(ctx, self.x, self.y)

        # Game Over
        if self.game_over:
            self.text_items.append((
                "GAME OVER",
                SCREEN_WIDTH // 2,
                220,
                64,
                (200, 45, 45)
            ))

            self.text_items.append((
                "Tekan ESC untuk kembali ke menu",
                SCREEN_WIDTH // 2,
                275,
                26,
                (40, 40, 40)
            ))

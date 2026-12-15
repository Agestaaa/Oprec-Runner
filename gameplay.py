import math
import random
import pygame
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
from poster import buat_hitbox_obstacle_poster, gambar_obstacle_poster
from runner_sprite import (
    FOOT_OFFSET_Y,
    draw_run_1,
    draw_run_2,
    draw_jump,
    draw_fall,
    draw_crouch_1,
    draw_crouch_2,
)
from bpn import gambar_obstacle_bpn, buat_hitbox_obstacle_bpn
from hemaijo import gambar_obstacle_hemaijo, buat_hitbox_obstacle_hemaijo
from hemahitam import gambar_model_hemahitam, buat_hitbox_obstacle_hemahitam
from UKMKaos import gambar_model_ukmkaos, buat_hitbox_obstacle_UKMKaos
from matahari import gambar_matahari
from rumput import gambar_rumput
from baliho import gambar_baliho
from hemakrem import gambar_model_hemakrem, buat_hitbox_obstacle_hemakrem
from gedung import gambar_gedung
from Xbanner import (
    KAKI_BOTTOM_Y,
    buat_hitbox_obstacle_xbanner,
    gambar_obstacle_xbanner,
)

OBSTACLE_SCALE = 0.45
OBSTACLE_POSTER_SCALE = 0.45
OBSTACLE_HEMAIJO_SCALE = 1.0
OBSTACLE_HEMAHITAM_SCALE = 0.40
OBSTACLE_UKMKAOS_SCALE = 0.35
OBSTACLE_XBANNER_SCALE = 0.15
OBSTACLE_HEMAKREM_SCALE = 0.35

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

        self.waktu = 0.0
        self.obstacles = []
        self.spawn_timer = 1.5
        self.game_over = False
        self.prev_jump_pressed = False

        self.baliho_x = float(PLAYER_START_X + 1150)
        self.baliho_aktif = True

        self.current_speed = float(SCROLL_SPEED)
        self.score = 0

        self.clouds = [
            {"x": 180.0, "y": 100.0, "scale": 1.0, "speed_mult": 0.30},
            {"x": 520.0, "y": 130.0, "scale": 0.85, "speed_mult": 0.25},
            {"x": 820.0, "y": 90.0, "scale": 1.15, "speed_mult": 0.35},
        ]
        self.cloud_spawn_timer = random.uniform(1.5, 3.0)

        self.gedung_jauh = [
            {"x": 250.0, "scale": 0.36},
        ]

        self.gedung_dekat = [
            {"x": 600.0, "scale": 0.56},
        ]

    def get_player_hitbox(self):
        lebar = 44
        tinggi = 80 if self.is_crouching else 140
        rect = pygame.Rect(0, 0, lebar, tinggi)
        rect.midbottom = (int(self.x), int(self.y + FOOT_OFFSET_Y))
        return rect

    def update(self, dt, jump_pressed=False, crouch_held=False):
        just_pressed_jump = jump_pressed and not self.prev_jump_pressed
        self.prev_jump_pressed = jump_pressed

        max_speed = SCROLL_SPEED * 2.5
        self.current_speed = min(max_speed, SCROLL_SPEED + self.waktu * 15.0)

        if self.game_over:
            if just_pressed_jump:
                self.reset()
            return

        self.waktu += dt
        self.score = int(self.waktu * 10)
        self.scroll_x = (self.scroll_x + self.current_speed * dt) % SCREEN_WIDTH
        if self.baliho_aktif:
            self.baliho_x -= self.current_speed * dt
            if self.baliho_x < -250:
                self.baliho_aktif = False
        self.walk_phase += dt * 10.0

        if jump_pressed and self.is_grounded:
            self.vy = JUMP_VELOCITY
            self.is_grounded = False
            self.is_crouching = False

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

        self.spawn_timer -= dt

        self.cloud_spawn_timer -= dt
        if self.cloud_spawn_timer <= 0:
            self.clouds.append({
                "x": float(SCREEN_WIDTH + 80),
                "y": random.uniform(75.0, 145.0),
                "scale": random.uniform(0.8, 1.25),
                "speed_mult": random.uniform(0.25, 0.40),
            })
            speed_ratio = SCROLL_SPEED / self.current_speed
            self.cloud_spawn_timer = random.uniform(2.0, 4.0) * speed_ratio

        for cloud in self.clouds:
            cloud["x"] -= self.current_speed * cloud["speed_mult"] * dt

        self.clouds = [
            cloud for cloud in self.clouds if cloud["x"] > -120
        ]

        for g in self.gedung_jauh:
            g["x"] -= self.current_speed * 0.20 * dt
        self.gedung_jauh = [g for g in self.gedung_jauh if g["x"] > -200]
        while self.gedung_jauh[-1]["x"] < SCREEN_WIDTH + 150:
            self.gedung_jauh.append({
                "x": self.gedung_jauh[-1]["x"] + random.uniform(1400.0, 2100.0),
                "scale": random.uniform(0.32, 0.44),
            })

        for g in self.gedung_dekat:
            g["x"] -= self.current_speed * 0.40 * dt
        self.gedung_dekat = [g for g in self.gedung_dekat if g["x"] > -220]
        while self.gedung_dekat[-1]["x"] < SCREEN_WIDTH + 180:
            self.gedung_dekat.append({
                "x": self.gedung_dekat[-1]["x"] + random.uniform(700.0, 1500.0),
                "scale": random.uniform(0.46, 0.58),
            })

        if self.spawn_timer <= 0:
            jenis = random.choice([
                "bpn",
                "poster",
                "hemaijo",
                "hemahitam",
                "ukmkaos",
                "xbanner",
                "hemakrem"
            ])

            if jenis == "bpn":
                self.obstacles.append({
                    "type": "bpn",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y),
                    "scale": OBSTACLE_SCALE,
                    "speed_mult": 1.0,
                })

            elif jenis == "hemaijo":
                tinggi_hema = 140.0 * OBSTACLE_HEMAIJO_SCALE
                self.obstacles.append({
                    "type": "hemaijo",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - tinggi_hema),
                    "scale": OBSTACLE_HEMAIJO_SCALE,
                    "speed_mult": 1.0,
                })

            elif jenis == "hemahitam":
                self.obstacles.append({
                    "type": "hemahitam",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - (359.0 * OBSTACLE_HEMAHITAM_SCALE)),
                    "scale": OBSTACLE_HEMAHITAM_SCALE,
                    "speed_mult": 1.0,
                })

            elif jenis == "ukmkaos":
                self.obstacles.append({
                    "type": "ukmkaos",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - (398.0 * OBSTACLE_UKMKAOS_SCALE)),
                    "scale": OBSTACLE_UKMKAOS_SCALE,
                    "speed_mult": 1.0,
                })

            elif jenis == "poster":
                self.obstacles.append({
                    "type": "poster",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - 140),
                    "scale": OBSTACLE_POSTER_SCALE,
                    "speed_mult": 1.15,
                })

            elif jenis == "xbanner":
                self.obstacles.append({
                    "type": "xbanner",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - (KAKI_BOTTOM_Y * OBSTACLE_XBANNER_SCALE)),
                    "scale": OBSTACLE_XBANNER_SCALE,
                    "speed_mult": 1.0,
                })

            elif jenis == "hemakrem":
                self.obstacles.append({
                    "type": "hemakrem",
                    "x": float(SCREEN_WIDTH + 120),
                    "y": float(GROUND_Y - (398.0 * OBSTACLE_HEMAKREM_SCALE)),
                    "scale": OBSTACLE_HEMAKREM_SCALE,
                    "speed_mult": 1.0,
                })

            speed_ratio = SCROLL_SPEED / self.current_speed
            self.spawn_timer = random.uniform(2.2, 3.2) * speed_ratio

        for obs in self.obstacles:
            obs["x"] -= self.current_speed * obs.get("speed_mult", 1.0) * dt

        self.obstacles = [
            obs for obs in self.obstacles if obs["x"] > -150
        ]

        player_hitbox = self.get_player_hitbox()

        for obs in self.obstacles:
            if obs["type"] == "bpn":
                obs_hitbox = buat_hitbox_obstacle_bpn(
                    (int(obs["x"]), int(obs["y"])),
                    scale=obs["scale"],
                )

            elif obs["type"] == "hemaijo":
                obs_hitbox = buat_hitbox_obstacle_hemaijo(
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"],
                )

            elif obs["type"] == "hemahitam":
                obs_hitbox = buat_hitbox_obstacle_hemahitam(
                    obs["x"],
                    obs["y"],                           
                    scale=obs["scale"],
                )

            elif obs["type"] == "ukmkaos":
                obs_hitbox = buat_hitbox_obstacle_UKMKaos(
                    obs["x"],
                    obs["y"],                           
                    scale=obs["scale"],
                )

            elif obs["type"] == "xbanner":
                obs_hitbox = buat_hitbox_obstacle_xbanner(
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"],
                )

            elif obs["type"] == "hemakrem":
                obs_hitbox = buat_hitbox_obstacle_hemakrem(
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"],
                )

            else:
                obs_hitbox = buat_hitbox_obstacle_poster(
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"],
                )

            if player_hitbox.colliderect(obs_hitbox):
                self.game_over = True
                break

    def draw(self, ctx):
        self.text_items = []
        self.text_items.append(
            (f"SKOR: {self.score}", SCREEN_WIDTH - 110, 35, 36, (30, 30, 30))
        )

        ctx.save()
        ctx.set_source_rgb(BG_COLOR[0] / 255.0, BG_COLOR[1] / 255.0, BG_COLOR[2] / 255.0)
        ctx.rectangle(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT)
        ctx.fill()

        gambar_matahari(ctx, 860, 95, self.waktu, scale=0.35)

        ctx.set_source_rgba(1.0, 1.0, 1.0, 0.75)
        for cloud in self.clouds:
            ctx.save()
            ctx.translate(cloud["x"], cloud["y"])
            ctx.scale(cloud["scale"], cloud["scale"])

            ctx.new_sub_path()
            ctx.arc(-22, 0, 22, 0, 2 * math.pi)
            ctx.new_sub_path()
            ctx.arc(0, -8, 26, 0, 2 * math.pi)
            ctx.new_sub_path()
            ctx.arc(24, 0, 20, 0, 2 * math.pi)
            ctx.fill()

            ctx.restore()

            for g in self.gedung_jauh:
                gambar_gedung(ctx, g["x"], GROUND_Y, scale=g["scale"], buram=True)

            for g in self.gedung_dekat:
                gambar_gedung(ctx, g["x"], GROUND_Y, scale=g["scale"], buram=False)

        # Tanah
        ctx.set_source_rgb(
            GROUND_COLOR[0] / 255.0,
            GROUND_COLOR[1] / 255.0,
            GROUND_COLOR[2] / 255.0
        )
        ctx.rectangle(
            0, GROUND_Y,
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

        # Tekstur tanah
        mark_spacing = 200.0
        mark_offset = self.scroll_x % mark_spacing
        mx = -mark_offset

        while mx < SCREEN_WIDTH + mark_spacing:
            gambar_rumput(ctx, mx, GROUND_Y, scale=0.35)
            mx += mark_spacing

        ctx.restore()

        if self.baliho_aktif:
            gambar_baliho(ctx, self.baliho_x, GROUND_Y, scale=0.55)

        for obs in self.obstacles:
            if obs["type"] == "bpn":
                gambar_obstacle_bpn(
                    ctx,
                    obs["x"],
                    obs["y"],
                    self.waktu,
                    scale=obs["scale"]
                )

            elif obs["type"] == "hemaijo":
                gambar_obstacle_hemaijo(
                    ctx,
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"]
                )

            elif obs["type"] == "hemahitam":
                gambar_model_hemahitam(
                    ctx,
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"]
                )

            elif obs["type"] == "ukmkaos":
                gambar_model_ukmkaos(
                    ctx,
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"]
                )

            elif obs["type"] == "xbanner":
                gambar_obstacle_xbanner(
                    ctx,
                    obs["x"],
                    obs["y"],
                    self.waktu,
                    scale=obs["scale"],
                )

            elif obs["type"] == "hemakrem":
                gambar_model_hemakrem(
                    ctx,
                    obs["x"],
                    obs["y"],
                    scale=obs["scale"],
                )

            else:
                gambar_obstacle_poster(
                    ctx,
                    obs["x"],
                    obs["y"],
                    self.waktu,
                    scale=obs["scale"]
                )

        if not self.is_grounded:
            if self.vy < 0:
                draw_jump(ctx, self.x, self.y)
            else:
                draw_fall(ctx, self.x, self.y)
        elif self.is_crouching:
            if math.sin(self.walk_phase) >= 0:
                draw_crouch_1(ctx, self.x, self.y)
            else:
                draw_crouch_2(ctx, self.x, self.y)
        else:
            if math.sin(self.walk_phase) >= 0:
                draw_run_1(ctx, self.x, self.y)
            else:
                draw_run_2(ctx, self.x, self.y)

        if self.game_over:
            self.text_items.append(
                ("GAME OVER", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 - 20, 64, (220, 40, 40))
            )
            self.text_items.append(
                ("Tekan SPASI untuk main lagi", SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2 + 30, 30, (40, 40, 40))
            )
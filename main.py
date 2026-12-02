import pygame
import cairo
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BUTTON_TEXT_COLOR
from menu import Menu
from gameplay import GamePlay


def cairo_surface_to_pygame(cairo_surface):
    buf = cairo_surface.get_data()
    width = cairo_surface.get_width()
    height = cairo_surface.get_height()
    return pygame.image.frombuffer(buf, (width, height), "BGRA")


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("OprecRunner")

    state = "MENU"
    menu = Menu()
    gameplay = GamePlay()

    clock = pygame.time.Clock()
    font_cache = {}

    def get_font(size):
        if size not in font_cache:
            font_cache[size] = pygame.font.Font(None, size)
        return font_cache[size]

    mouse_x, mouse_y = 0, 0
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if state == "PLAYING":
                    state = "MENU"
                else:
                    running = False
            elif event.type == pygame.MOUSEMOTION:
                mouse_x, mouse_y = event.pos
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_x, mouse_y = event.pos
                if state == "MENU" and menu.handle_click(mouse_x, mouse_y):
                    gameplay.reset()
                    state = "PLAYING"

        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, SCREEN_WIDTH, SCREEN_HEIGHT)
        ctx = cairo.Context(surface)

        if state == "MENU":
            menu.update(dt)
            menu.draw(ctx, mouse_x, mouse_y)
            surface.flush()
            screen.blit(cairo_surface_to_pygame(surface), (0, 0))

            for text, x, y, size, color in menu.text_items:
                text_surf = get_font(size).render(text, True, color)
                text_rect = text_surf.get_rect(center=(x, y))
                screen.blit(text_surf, text_rect)

            for bx, by, bw, bh, label in menu.button_items:
                btn_surf = get_font(30).render(label, True, BUTTON_TEXT_COLOR)
                btn_rect = btn_surf.get_rect(center=(bx + bw / 2, by + bh / 2))
                screen.blit(btn_surf, btn_rect)
        else:
            keys = pygame.key.get_pressed()
            jump_pressed = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
            crouch_held = keys[pygame.K_DOWN] or keys[pygame.K_s]

            gameplay.update(dt, jump_pressed, crouch_held)
            gameplay.draw(ctx)
            surface.flush()
            screen.blit(cairo_surface_to_pygame(surface), (0, 0))

            for text, x, y, size, color in gameplay.text_items:
                text_surf = get_font(size).render(text, True, color)
                text_rect = text_surf.get_rect(center=(x, y))
                screen.blit(text_surf, text_rect)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
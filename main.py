import pygame
import sys

from settings import *
from player import Player
from world import World
from animals import Animal
from camera import Camera
from missions import Missions
from ui import UI
from assets import load_animals

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(GAME_TITLE)
clock = pygame.time.Clock()

font_title = pygame.font.SysFont("Arial", 60, bold=True)
font_btn = pygame.font.SysFont("Arial", 28, bold=True)
font_small_btn = pygame.font.SysFont("Arial", 20, bold=True)
font_message = pygame.font.SysFont("Arial", 28, bold=True)

overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
overlay.fill((0, 0, 0, 180))

def draw_button(surface, text, center_x, center_y, width, height, mouse_pos, font=font_btn, base_color=(50, 130, 70), hover_color=(70, 170, 95)):
    rect = pygame.Rect(0, 0, width, height)
    rect.center = (center_x, center_y)
    is_hovered = rect.collidepoint(mouse_pos)
    color = hover_color if is_hovered else base_color

    pygame.draw.rect(surface, color, rect, border_radius=12)
    pygame.draw.rect(surface, WHITE, rect, 2, border_radius=12)

    txt_surf = font.render(text, True, WHITE)
    surface.blit(txt_surf, txt_surf.get_rect(center=rect.center))
    return rect

def reset_game():
    world = World()
    player = Player()
    camera = Camera()
    missions = Missions()
    missions.total = 4
    ui = UI()
    animal_images = load_animals()

    animals = [
        Animal("Lion", animal_images["lion"], 650, 455),
        Animal("Zebra", animal_images["zebra"], 1200, 460),
        Animal("Giraffe", animal_images["giraffe"], 1950, 390),
        Animal("Elephant", animal_images["elephant"], 2550, 450)
    ]
    return world, player, camera, missions, ui, animals

world, player, camera, missions, ui, animals = reset_game()

state = "MENU"  # MENU, PLAYING, PAUSED, VICTORY
message = ""
message_timer = 0

#кнопки инициализируем заранее, чтобы избежать ошибок при первом кадре
btn_start = pygame.Rect(0, 0, 0, 0)
btn_exit = pygame.Rect(0, 0, 0, 0)
btn_pause_hud = pygame.Rect(0, 0, 0, 0)
btn_resume = pygame.Rect(0, 0, 0, 0)
btn_restart = pygame.Rect(0, 0, 0, 0)
btn_menu = pygame.Rect(0, 0, 0, 0)

while True:
    dt = clock.tick(FPS)
    mouse_pos = pygame.mouse.get_pos()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        #управление с клавиатуры
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if state == "PLAYING":
                    state = "PAUSED"
                elif state == "PAUSED":
                    state = "PLAYING"

            if event.key == pygame.K_e and state == "PLAYING":
                nearby = [a for a in animals if a.can_discover(player)]
                if nearby:
                    animal = nearby[0]
                    missions.discover(animal)
                    message = f"{animal.name} discovered! (+100)"
                    message_timer = FPS * 2
                    if missions.completed:
                        state = "VICTORY"

        #управление мышкой по кнопкам
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if state == "MENU":
                if btn_start.collidepoint(mouse_pos):
                    world, player, camera, missions, ui, animals = reset_game()
                    state = "PLAYING"
                elif btn_exit.collidepoint(mouse_pos):
                    pygame.quit()
                    sys.exit()

            elif state == "PLAYING":
                if btn_pause_hud.collidepoint(mouse_pos):
                    state = "PAUSED"

            elif state == "PAUSED":
                if btn_resume.collidepoint(mouse_pos):
                    state = "PLAYING"
                elif btn_restart.collidepoint(mouse_pos):
                    world, player, camera, missions, ui, animals = reset_game()
                    state = "PLAYING"
                elif btn_menu.collidepoint(mouse_pos):
                    state = "MENU"

            elif state == "VICTORY":
                if btn_restart.collidepoint(mouse_pos):
                    world, player, camera, missions, ui, animals = reset_game()
                    state = "PLAYING"
                elif btn_menu.collidepoint(mouse_pos):
                    state = "MENU"

    #обновление логики только во время активной игры
    if state == "PLAYING":
        keys = pygame.key.get_pressed()
        player.update(keys, dt)
        for animal in animals:
            animal.update()
        camera.update(player)

    #отрисовка мира
    screen.fill(BLACK)
    world.draw(screen, camera.x)
    for animal in animals:
        animal.draw(screen, camera.x, player)
    player.draw(screen, camera.x)

    if state == "PLAYING":
        ui.draw(screen, missions)
        #кнопка паузы в правом верхнем углу экрана
        btn_pause_hud = draw_button(
            screen, "|| ПАУЗА (ESC)", WIDTH - 115, 35, 190, 42,
            mouse_pos, font=font_small_btn, base_color=(40, 40, 40), hover_color=(80, 80, 80)
        )

        if message_timer > 0:
            text = font_message.render(message, True, YELLOW)
            screen.blit(text, (WIDTH // 2 - text.get_width() // 2, 30))
            message_timer -= 1

    elif state == "MENU":
        screen.blit(overlay, (0, 0))
        title = font_title.render("WILD WORLD: SAFARI RESCUE", True, YELLOW)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 130)))

        btn_start = draw_button(screen, "ИГРАТЬ", WIDTH // 2, HEIGHT // 2, 260, 60, mouse_pos)
        btn_exit = draw_button(screen, "ВЫХОД", WIDTH // 2, HEIGHT // 2 + 85, 260, 60, mouse_pos, base_color=(160, 50, 50), hover_color=(200, 70, 70))

    elif state == "PAUSED":
        screen.blit(overlay, (0, 0))
        title = font_title.render("ПАУЗА", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 150)))

        btn_resume = draw_button(screen, "ПРОДОЛЖИТЬ", WIDTH // 2, HEIGHT // 2 - 30, 280, 55, mouse_pos)
        btn_restart = draw_button(screen, "ЗАНОВО", WIDTH // 2, HEIGHT // 2 + 45, 280, 55, mouse_pos, base_color=(180, 120, 40), hover_color=(210, 145, 55))
        btn_menu = draw_button(screen, "В ГЛАВНОЕ МЕНЮ", WIDTH // 2, HEIGHT // 2 + 120, 280, 55, mouse_pos, base_color=(160, 50, 50), hover_color=(200, 70, 70))

    elif state == "VICTORY":
        screen.blit(overlay, (0, 0))
        title = font_title.render("МИССИЯ ВЫПОЛНЕНА!", True, YELLOW)
        sub = font_message.render(f"Все животные изучены! Счёт: {missions.score}", True, WHITE)
        screen.blit(title, title.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 140)))
        screen.blit(sub, sub.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 75)))

        btn_restart = draw_button(screen, "ИГРАТЬ СНОВА", WIDTH // 2, HEIGHT // 2 + 15, 280, 55, mouse_pos)
        btn_menu = draw_button(screen, "В ГЛАВНОЕ МЕНЮ", WIDTH // 2, HEIGHT // 2 + 90, 280, 55, mouse_pos, base_color=(160, 50, 50), hover_color=(200, 70, 70))

    pygame.display.flip()

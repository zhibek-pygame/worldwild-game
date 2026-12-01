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
pygame.display.set_caption("WILD WORLD")

clock = pygame.time.Clock()

# 1. Выносим создание шрифтов и поверхностей ДО игрового цикла (для высокого FPS)
font_message = pygame.font.SysFont("Arial", 28, bold=True)
font_banner = pygame.font.SysFont("Arial", 55, bold=True)

overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
overlay.fill((0, 0, 0, 170))

world = World()
player = Player()
camera = Camera()
missions = Missions()
ui = UI()

animal_images = load_animals()

animals = [
    Animal("Lion", animal_images["lion"], 650, 455),
    Animal("Zebra", animal_images["zebra"], 1200, 460),
    Animal("Giraffe", animal_images["giraffe"], 2000, 390)
]

running = True
paused = False
message = ""
message_timer = 0  # Таймер показа сообщения (в кадрах)

while running:
    dt = clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                paused = not paused

            if event.key == pygame.K_e and not paused and not missions.completed:
                nearby = [
                    animal for animal in animals
                    if animal.can_discover(player)
                ]
                if nearby:
                    animal = nearby[0]
                    missions.discover(animal)
                    message = animal.name + " discovered!"
                    message_timer = FPS * 2  # Показывать сообщение 2 секунды

    # Логика обновления (только если нет паузы и миссия не завершена)
    if not paused and not missions.completed:
        keys = pygame.key.get_pressed()
        player.update(keys, dt)


        for animal in animals:
            animal.update()

        camera.update(player)

    # 2. Очистка экрана перед отрисовкой нового кадра
    screen.fill((0, 0, 0))

    world.draw(screen, camera.x)

    for animal in animals:
        animal.draw(screen, camera.x)

    player.draw(screen, camera.x)
    ui.draw(screen, missions)

    # Отрисовка уведомления с учётом таймера
    if message_timer > 0:
        text = font_message.render(message, True, WHITE)
        screen.blit(text, (WIDTH - 350, 35))
        if not paused:
            message_timer -= 1

    # Экран паузы
    if paused:
        screen.blit(overlay, (0, 0))
        text = font_banner.render("PAUSED", True, WHITE)
        screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    # Экран победы
    if missions.completed:
        text = font_banner.render("MISSION COMPLETED!", True, YELLOW)
        screen.blit(text, text.get_rect(center=(WIDTH // 2, HEIGHT // 2)))

    pygame.display.flip()

pygame.quit()
sys.exit()
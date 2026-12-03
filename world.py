import pygame
from settings import *
from assets import load_image, load_background

class World:
    def __init__(self):
        #делим мир на 3 бесшовные секции по 1000px, чтобы картинка не мылилась
        section_width = WORLD_WIDTH // 3
        bg_part = load_background("backgrounds/savanna.png", (section_width, HEIGHT))
        bg_flipped = pygame.transform.flip(bg_part, True, False)

        self.background = pygame.Surface((WORLD_WIDTH, HEIGHT))
        self.background.blit(bg_part, (0, 0))
        self.background.blit(bg_flipped, (section_width, 0))
        self.background.blit(bg_part, (section_width * 2, 0))

        self.objects = []

        self.add_object(
            "objects/acacia.png",
            [(250, 410, 180, 160),
             (850, 410, 180, 160),
             (1800, 410, 180, 160)]
        )

        self.add_object(
            "objects/rock.png",
            [(1200, 490, 110, 80),
             (2150, 470, 140, 100)]
        )

        self.add_object(
            "objects/grass.png",
            [(500, 510, 70, 60),
             (1450, 510, 70, 60),
             (2600, 510, 70, 60)]
        )

        self.add_object(
            "objects/bridge.png",
            [(1500, 470, 350, 100)]
        )

        self.add_object(
            "objects/tent.png",
            [(2700, 390, 180, 180)]
        )

        self.add_object(
            "objects/sign.png",
            [(400, 470, 70, 100),
             (2450, 470, 70, 100)]
        )

    def add_object(self, path, positions):
        for x, y, width, height in positions:
            image = load_image(path, (width, height))
            self.objects.append({
                "image": image,
                "x": x,
                "y": y
            })

    def draw(self, screen, camera_x):
        screen.blit(self.background, (-camera_x, 0))
        for obj in self.objects:
            screen.blit(obj["image"], (obj["x"] - camera_x, obj["y"]))

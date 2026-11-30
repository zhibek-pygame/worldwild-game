import pygame
from settings import *

class World:
    def __init__(self):
        self.background = pygame.image.load(
            "assets/savanna.png"
        ).convert()

        self.background = pygame.transform.scale(
            self.background,
            (WORLD_WIDTH, HEIGHT)
        )

    def draw(self, screen, camera_x):
        screen.blit(
            self.background,
            (-camera_x, 0)
        )
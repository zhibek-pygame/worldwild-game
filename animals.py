import pygame
import math

class Animal:
    def __init__(self, name, image_path, x, y, size):
        self.name = name
        self.image = pygame.image.load(
            image_path
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image, size
        )

        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.discovered = False
        self.start_x = x
        self.direction = 1
        self.timer = 0

    def update(self):
        self.timer += 1

        if self.name != "Lion":
            self.rect.x += self.direction * 0.5

            if abs(self.rect.x - self.start_x) > 50:
                self.direction *= -1

    def draw(self, screen, camera_x):
        screen.blit(
            self.image,
            (self.rect.x - camera_x, self.rect.y)
        )

    def can_discover(self, player):
        return (
            not self.discovered
            and player.rect.inflate(100, 60).colliderect(self.rect)
        )
import pygame
from settings import *


class Player:
    def __init__(self):
        self.image = pygame.image.load(
            "assets/player.png"
        ).convert_alpha()

        self.image = pygame.transform.scale(
            self.image, (75, 110)
        )

        self.rect = self.image.get_rect()
        self.rect.x = 150
        self.rect.bottom = GROUND_Y

        self.speed = PLAYER_SPEED
        self.velocity_y = 0
        self.on_ground = True
        self.facing_right = True

    def update(self, keys):
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
            self.facing_right = False

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            self.facing_right = True

        if (keys[pygame.K_SPACE] or keys[pygame.K_w]) and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False

        self.velocity_y += GRAVITY
        self.rect.y += self.velocity_y

        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.velocity_y = 0
            self.on_ground = True

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WORLD_WIDTH, self.rect.right)

    def draw(self, screen, camera_x):
        image = self.image

        if not self.facing_right:
            image = pygame.transform.flip(image, True, False)

        screen.blit(
            image,
            (self.rect.x - camera_x, self.rect.y)
        )
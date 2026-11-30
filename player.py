import pygame
from settings import *

class Player:
    def __init__(self):
        self.width = 75
        self.height = 110

        self.walk_frames = []

        sheet = pygame.image.load(
            "assets/player/player_walk.png"
        ).convert_alpha()

        frame_width = 64
        frame_height = 96

        for i in range(4):
            frame = sheet.subsurface(
                (i * frame_width, 0, frame_width, frame_height)
            ).copy()

            frame = pygame.transform.scale(
                frame, (self.width, self.height)
            )

            self.walk_frames.append(frame)

        self.idle_image = pygame.transform.scale(
            pygame.image.load(
                "assets/player/player_idle.png"
            ).convert_alpha(),
            (self.width, self.height)
        )

        self.jump_image = pygame.transform.scale(
            pygame.image.load(
                "assets/player/player_jump.png"
            ).convert_alpha(),
            (self.width, self.height)
        )

        self.rect = pygame.Rect(
            150, 0, self.width, self.height
        )

        self.rect.bottom = GROUND_Y

        self.speed = PLAYER_SPEED
        self.velocity_y = 0
        self.on_ground = True

        self.facing_right = True

        self.animation_index = 0
        self.animation_timer = 0
        self.animation_speed = 120

        self.image = self.idle_image

    def update(self, keys, dt):
        moving = False

        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.rect.x -= self.speed
            self.facing_right = False
            moving = True

        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.rect.x += self.speed
            self.facing_right = True
            moving = True

        if (
            keys[pygame.K_SPACE] or keys[pygame.K_w]
        ) and self.on_ground:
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

        self.animate(moving, dt)

    def animate(self, moving, dt):
        if not self.on_ground:
            self.image = self.jump_image

        elif moving:
            self.animation_timer += dt

            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0

                self.animation_index = (
                    self.animation_index + 1
                ) % len(self.walk_frames)

            self.image = self.walk_frames[
                self.animation_index
            ]

        else:
            self.animation_index = 0
            self.animation_timer = 0
            self.image = self.idle_image

    def draw(self, screen, camera_x):
        image = self.image

        if not self.facing_right:
            image = pygame.transform.flip(
                image, True, False
            )

        screen.blit(
            image,
            (self.rect.x - camera_x, self.rect.y)
        )

import pygame
from settings import *

class Player:
    def __init__(self):
        self.width = 75
        self.height = 110

        self.walk_frames = []
        sheet = pygame.image.load("assets/player/player_walk.png").convert_alpha()
        frame_width, frame_height = 64, 96

        for i in range(4):
            frame = sheet.subsurface((i * frame_width, 0, frame_width, frame_height)).copy()
            frame = pygame.transform.scale(frame, (self.width, self.height))
            self.walk_frames.append(frame)

        self.idle_image = pygame.transform.scale(
            pygame.image.load("assets/player/player_idle.png").convert_alpha(),
            (self.width, self.height)
        )
        self.jump_image = pygame.transform.scale(
            pygame.image.load("assets/player/player_jump.png").convert_alpha(),
            (self.width, self.height)
        )

        self.rect = pygame.Rect(150, 0, self.width, self.height)
        self.rect.bottom = GROUND_Y

        #физика с инерцией
        self.velocity_x = 0.0
        self.velocity_y = 0.0
        self.acceleration = 0.8
        self.friction = 0.82
        self.max_speed = 6.5
        self.on_ground = True

        self.facing_right = True
        self.animation_index = 0
        self.animation_timer = 0
        self.animation_speed = 100
        self.image = self.idle_image

    def update(self, keys, dt):
        #горизонтальное ускорение
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            self.velocity_x -= self.acceleration
            self.facing_right = False
        elif keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            self.velocity_x += self.acceleration
            self.facing_right = True
        else:
            self.velocity_x *= self.friction
            if abs(self.velocity_x) < 0.2:
                self.velocity_x = 0

        #огпаничение максимальной скорости
        self.velocity_x = max(-self.max_speed, min(self.velocity_x, self.max_speed))
        self.rect.x += int(self.velocity_x)

        #прыжок
        if (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.on_ground:
            self.velocity_y = JUMP_POWER
            self.on_ground = False

        #регулировка высоты прыжка при раннем отпускании клавиши
        if not (keys[pygame.K_SPACE] or keys[pygame.K_w] or keys[pygame.K_UP]) and self.velocity_y < -4:
            self.velocity_y *= 0.85

        #гравитация
        self.velocity_y += GRAVITY
        self.rect.y += int(self.velocity_y)

        if self.rect.bottom >= GROUND_Y:
            self.rect.bottom = GROUND_Y
            self.velocity_y = 0
            self.on_ground = True

        self.rect.left = max(0, self.rect.left)
        self.rect.right = min(WORLD_WIDTH, self.rect.right)

        moving = abs(self.velocity_x) > 0.5
        self.animate(moving, dt)

    def animate(self, moving, dt):
        if not self.on_ground:
            self.image = self.jump_image
        elif moving:
            self.animation_timer += dt
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                self.animation_index = (self.animation_index + 1) % len(self.walk_frames)
            self.image = self.walk_frames[self.animation_index]
        else:
            self.animation_index = 0
            self.animation_timer = 0
            self.image = self.idle_image

    def draw(self, screen, camera_x):
        image = self.image
        if not self.facing_right:
            image = pygame.transform.flip(image, True, False)

        #лёгкий наклон корпуса при беге
        if self.on_ground and abs(self.velocity_x) > 2:
            angle = -3 if self.facing_right else 3
            image = pygame.transform.rotate(image, angle)

        #тень под игроком
        shadow = pygame.Surface((self.width - 20, 14), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 90), shadow.get_rect())
        screen.blit(shadow, (self.rect.x - camera_x + 10, GROUND_Y - 7))

        screen.blit(image, (self.rect.x - camera_x, self.rect.y))

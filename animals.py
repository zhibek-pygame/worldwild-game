import pygame
import math

class Animal:
    def __init__(self, name, image, x, y):
        self.name = name
        self.original_image = image
        self.image = image
        self.rect = self.image.get_rect(topleft=(x, y))

        self.discovered = False
        self.start_x = float(x)
        self.exact_x = float(x)
        self.direction = 1
        self.timer = 0
        self.font = pygame.font.SysFont("Arial", 20, bold=True)

    def update(self):
        self.timer += 1
        self.exact_x += self.direction * 0.7
        self.rect.x = int(self.exact_x)

        if abs(self.exact_x - self.start_x) > 70:
            self.direction *= -1

    def can_discover(self, player):
        return not self.discovered and player.rect.inflate(110, 60).colliderect(self.rect)

    def draw(self, screen, camera_x, player):
        img = self.original_image
        if self.direction < 0:
            img = pygame.transform.flip(img, True, False)

        # плввное покачивание при шаге для всех животных
        bob_y = math.sin(self.timer * 0.12) * 3

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y + bob_y

        #тень под животным
        shadow = pygame.Surface((self.rect.width - 20, 16), pygame.SRCALPHA)
        pygame.draw.ellipse(shadow, (0, 0, 0, 80), shadow.get_rect())
        screen.blit(shadow, (draw_x + 10, self.rect.bottom - 8))

        screen.blit(img, (draw_x, draw_y))

        #подсказка при пртближении
        if self.can_discover(player):
            prompt = self.font.render(f"[E] Изучить: {self.name}", True, (255, 230, 80))
            bg = pygame.Surface((prompt.get_width() + 16, prompt.get_height() + 8), pygame.SRCALPHA)
            bg.fill((0, 0, 0, 180))
            bg_x = draw_x + self.rect.width // 2 - bg.get_width() // 2
            bg_y = draw_y - 38 + math.sin(self.timer * 0.15) * 4
            screen.blit(bg, (bg_x, bg_y))
            screen.blit(prompt, (bg_x + 8, bg_y + 4))
        elif self.discovered:
            check = self.font.render("✓ Изучено", True, (120, 255, 120))
            screen.blit(check, (draw_x + self.rect.width // 2 - check.get_width() // 2, draw_y - 28))

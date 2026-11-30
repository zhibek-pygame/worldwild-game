import pygame

class UI:
    def __init__(self):
        self.font = pygame.font.SysFont("Arial", 28, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 20)

    def draw(self, screen, missions):
        panel = pygame.Surface((390, 110), pygame.SRCALPHA)
        panel.fill((0, 0, 0, 150))

        screen.blit(panel, (10, 10))

        missions.draw(screen, self.font)

        controls = self.small_font.render(
            "A/D - Move    SPACE - Jump    E - Discover",
            True,
            (255, 255, 255)
        )

        screen.blit(controls, (25, 105))
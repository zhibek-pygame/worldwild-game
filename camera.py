from settings import *

class Camera:
    def __init__(self):
        self.x = 0

    def update(self, player):
        target = player.rect.centerx - WIDTH // 2

        self.x = max(
            0,
            min(target, WORLD_WIDTH - WIDTH)
        )
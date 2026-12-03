import pygame
import os

# Автоматически находим папку, в которой лежит сам файл assets.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSET_PATH = os.path.join(BASE_DIR, "assets")

def load_image(path, size=None):
    full_path = os.path.join(ASSET_PATH, *path.split("/"))
    image = pygame.image.load(full_path).convert_alpha()
    if size:
        image = pygame.transform.scale(image, size)
    return image

def load_background(path, size):
    full_path = os.path.join(ASSET_PATH, *path.split("/"))
    image = pygame.image.load(full_path).convert()
    return pygame.transform.scale(image, size)

def load_player_sprites():
    return {
        "idle": load_image("player/idle.png", (75, 110)),
        "walk1": load_image("player/walk1.png", (75, 110)),
        "walk2": load_image("player/walk2.png", (75, 110)),
        "jump": load_image("player/jump.png", (75, 110))
    }

def load_animals():
    return {
        "lion": load_image("animals/lion.png", (150, 115)),
        "zebra": load_image("animals/zebra.png", (140, 110)),
        "giraffe": load_image("animals/giraffe.png", (110, 180)),
        "elephant": load_image("animals/elephant.png", (160, 120))
    }

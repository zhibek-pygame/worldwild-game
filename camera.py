import pygame
from settings import *

class Camera: #создаем класс камеры, который отвечает за сдвиг экрана
    def __init__(self): #настройка камеры при запуске
        self.x = 0 #запоминаем начальный сдвиг камеры по горизонтали

    def update(self, target): #функция слежки за игроком (target - объект, за которым следует камера)
        self.x = target.rect.centerx - WIDTH // 2 #считаем сдвиг, чтобы игрок был по центру экрана
        self.x = max(0, min(self.x, WORLD_WIDTH - WIDTH)) #не даем камере выходить за левый и правый край карты

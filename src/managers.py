import pygame
from random import choice

from foods import GoodFood, DeathFood
from enemy import Enemy

class Manager:
    def __init__(self, groups, timer):
        self.groups = groups

        self.time_duration = timer
        self.timer_start_time = pygame.time.get_ticks()
        self.timeout = False

    def spawn(self):
        if pygame.time.get_ticks() - self.timer_start_time >= self.time_duration:
            self.timeout = True
        else:
            self.timeout = False

class EnemiesManager(Manager):
    def __init__(self, groups, timer, image):
        super().__init__(groups, timer)
        
        self.image = image
    
    def spawn(self):
        super().spawn()

        if self.timeout:
            Enemy((0, 0), self.image, self.groups)

            self.timer_start_time = pygame.time.get_ticks()
            self.timeout = False


class GoodFoodManager(Manager):
    def __init__(self, groups, timer, images):
        super().__init__(groups, timer)

        self.images = images
    
    def spawn(self):
        super().spawn()

        if self.timeout:
            GoodFood((0, 0), choice(self.images), self.groups)

            self.timer_start_time = pygame.time.get_ticks()
            self.timeout = False

class DeathFoodManager(Manager):
    def __init__(self, groups, timer, image):
        super().__init__(groups, timer)

        self.image = image
    
    def spawn(self):
        super().spawn()

        if self.timeout:
            DeathFood((0, 0), self.image, self.groups)

            self.timer_start_time = pygame.time.get_ticks()
            self.timeout = False

import pygame
from random import choice, randint

from defs import *

class Entity(pygame.sprite.Sprite):
    def __init__(self, pos, imagem, groups):
        super().__init__(groups)

        self.image = imagem
        self.rect = self.image.get_frect(topleft=pos)

        self.speed = 400
        orientation = choice(["horizontal", "vertical"])
        if orientation == "horizontal":
            self.rect.x = choice([-self.rect.width, SCREEN_WIDTH + self.rect.width])
            self.rect.y = randint(0, SCREEN_HEIGHT)

            if self.rect.x < 0 :
                self.direction = pygame.math.Vector2(1, 0)
            else:
                self.direction = pygame.math.Vector2(-1, 0)
        else:
            self.rect.x = randint(int(self.rect.width), SCREEN_WIDTH)
            self.rect.y = choice([-self.rect.height, SCREEN_HEIGHT + self.rect.height])

            if self.rect.y < 0:
                self.direction = pygame.math.Vector2(0, 1)
            else:
                self.direction = pygame.math.Vector2(0, -1)

    def __move(self, deltaTime):
        self.rect.x += self.direction.x * self.speed * deltaTime
        self.rect.y += self.direction.y * self.speed * deltaTime

        if self.rect.x >= SCREEN_WIDTH + self.rect.width or self.rect.x <= -self.rect.width:
            self.kill()
        elif self.rect.y >= SCREEN_HEIGHT + self.rect.height or self.rect.y <= -self.rect.height:
            self.kill()
    
    def update(self, deltaTime):
        self.__move(deltaTime)
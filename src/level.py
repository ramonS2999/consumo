import pygame
import sys

from managers import EnemiesManager, GoodFoodManager, DeathFoodManager
from player import Player
from defs import *

class Level:
    def __init__(self):
        self.display_surface = pygame.display.get_surface()
        self.font = pygame.font.Font(None, 40)

        self.death_food_sprites = pygame.sprite.Group()
        self.good_food_sprites = pygame.sprite.Group()
        self.obstacle_sprites = pygame.sprite.Group()
        self.visible_sprites = pygame.sprite.Group()

        self.images = {
            "good_foods": []
        }
        self.__import_assets()

        self.enemies_manager = EnemiesManager([self.visible_sprites, self.obstacle_sprites], 300, self.images['enemy'])
        self.good_food_manager = GoodFoodManager([self.visible_sprites, self.good_food_sprites], 800, self.images["good_foods"])
        self.death_food_manager = DeathFoodManager([self.visible_sprites, self.death_food_sprites], 1200, self.images["death_food"])

        self.__create_map()
    
    def __import_assets(self):
        self.images["enemy"] = pygame.image.load(r'assets\enemy.png').convert_alpha()

        self.images["good_foods"].append(pygame.image.load(r"assets\foods\good1.png").convert_alpha())
        self.images["good_foods"].append(pygame.image.load(r"assets\foods\good2.png").convert_alpha())
        self.images["good_foods"].append(pygame.image.load(r"assets\foods\good3.png").convert_alpha())

        self.images["death_food"] = pygame.image.load(r'assets\foods\death.png').convert_alpha()

    def __create_map(self):
        self.background = pygame.image.load("assets/map.png").convert()
        self.player = Player((50, 50), [self.visible_sprites], self.obstacle_sprites, self.good_food_sprites, self.death_food_sprites)

    def __check_restart(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_r]:
            self.death_food_sprites.empty()
            self.good_food_sprites.empty()
            self.obstacle_sprites.empty()
            self.visible_sprites.empty()

            self.player = Player((50, 50), [self.visible_sprites], self.obstacle_sprites, self.good_food_sprites, self.death_food_sprites)
        elif keys[pygame.K_s]:
            pygame.quit()
            sys.exit()

    def run(self, deltaTime):
        self.display_surface.blit(self.background)

        self.visible_sprites.draw(self.display_surface)

        if not self.player.isDead:
            self.enemies_manager.spawn()
            self.good_food_manager.spawn()
            self.death_food_manager.spawn()

            self.visible_sprites.update(deltaTime)
        else:
            text = self.font.render(GAME_OVER_TEXT, False, 'white')
            text_rect = text.get_frect(center=(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2))
            self.display_surface.blit(text, text_rect)
            self.__check_restart()
        
        text = self.font.render(f"Health {self.player.health}", False, 'white')
        text_rect = text.get_frect(topleft=(0, 0))
        self.display_surface.blit(text, text_rect)

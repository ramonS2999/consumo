import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, groups, obstacle_sprites, good_food_sprites, death_food_sprites):
        super().__init__(groups)

        self.image = pygame.image.load("assets/player.png").convert_alpha()
        self.rect = self.image.get_frect(center=pos)

        self.obstacle_sprites = obstacle_sprites
        self.good_food_sprites = good_food_sprites
        self.death_food_sprites = death_food_sprites

        self.health = 10
        self.speed = 400
        self.isDead = False

        self.direction = pygame.math.Vector2()
        self.knockback = pygame.math.Vector2()
        self.knockback_force = 30
    
    def __enemy_collision(self):
        for obstacle in self.obstacle_sprites:
            if obstacle.rect.colliderect(self.rect):
                direction_to_enemy = pygame.math.Vector2(self.rect.centerx - obstacle.rect.centerx, self.rect.centery - obstacle.rect.centery)

                if direction_to_enemy.magnitude() != 0:
                    direction_to_enemy = direction_to_enemy.normalize()
                
                self.knockback = direction_to_enemy * self.knockback_force

    def __foods_collition(self):
        for good_food in self.good_food_sprites:
            if good_food.rect.colliderect(self.rect):
                self.health += good_food.health
                good_food.kill()
        
        for death_food in self.death_food_sprites:
            if death_food.rect.colliderect(self.rect):
                self.isDead = True

    def __input(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_d]:
            self.direction.x = 1
        elif keys[pygame.K_a]:
            self.direction.x = -1
        else:
            self.direction.x = 0
        
        if keys[pygame.K_s]:
            self.direction.y = 1
        elif keys[pygame.K_w]:
            self.direction.y = -1
        else:
            self.direction.y = 0

    def __move(self, deltaTime):
        if self.direction.magnitude() != 0:
            self.direction = self.direction.normalize()

        self.rect.x += self.direction.x * self.speed * deltaTime + self.knockback.x
        self.rect.y += self.direction.y * self.speed * deltaTime + self.knockback.y

        self.knockback.x = pygame.math.lerp(self.knockback.x, 0, 0.1)
        self.knockback.y = pygame.math.lerp(self.knockback.y, 0, 0.1)
    
    def update(self, deltaTime):
        self.__input()
        self.__move(deltaTime)

        self.__enemy_collision()
        self.__foods_collition()

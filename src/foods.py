from entity import Entity

class GoodFood(Entity):
    def __init__(self, pos, imagem, groups):
        super().__init__(pos, imagem, groups)

        self.health = 15

class DeathFood(Entity):
    def __init__(self, pos, imagem, groups):
        super().__init__(pos, imagem, groups)
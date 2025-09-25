from entity import Entity

class Enemy(Entity):
    def __init__(self, pos, imagem, groups):
        super().__init__(pos, imagem, groups)
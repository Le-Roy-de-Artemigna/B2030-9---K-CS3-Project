import pygame

sprites = []
loaded_sprites = {}

class Sprite:
    def __init__(self, image, x, y):
        if image in loaded_sprites:
            self.image = loaded_sprites[image]
        else:
            self.image = pygame.image.load(image)
            loaded_sprites[image] = self.image
        self.x = x
        self.y = y
        sprites.append(self)

    def delete_sprite(self):
        sprites.remove(self)

    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
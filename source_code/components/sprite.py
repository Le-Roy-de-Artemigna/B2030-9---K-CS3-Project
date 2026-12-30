import pygame
from core.camera import camera

sprites = []
loaded_sprites = {}

class Sprite:
    def __init__(self, image):
        if image in loaded_sprites:
            self.image = loaded_sprites[image]

        else:
            self.image = pygame.image.load(image).convert_alpha()
            loaded_sprites[image] = self.image

        self.image = pygame.transform.scale(self.image, (80, 80))
        
        sprites.append(self)

    def delete_sprite(self):
        sprites.remove(self)

    def draw(self, screen):
        screen.blit(self.image, (self.entity.x - camera.x , self.entity.y - camera.y))
        
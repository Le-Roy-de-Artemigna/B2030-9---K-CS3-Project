import pygame
from camera import camera

sprites = []
loaded_sprites = {}

class Sprite:
    def __init__(self, image):
        if image in loaded_sprites:
            self.image = loaded_sprites[image]

        else:
            self.image = image
            loaded_sprites[image] = self.image
        
        sprites.append(self)

    def delete_sprite(self):
        sprites.remove(self)

    def draw(self, screen):
        screen.blit(self.image, (self.entity.x - camera.x , self.entity.y - camera.y))
        
import pygame
import sprite
import camera from camera

class Entity(Sprite):
    def __init__(self,x,y,image):
        self.components = []
        self.x = x
        self.y = y
        

     def delete_component(self,component):
        self.components.remove(component)

    def draw(self, screen):
        screen.blit(self.image, (x-camera.x,y-camera.y))
import pygame
from camera import camera
from input import is_key_pressed
from sprite import Sprite
from entity import active_objects

class Player:
    def __init__(self):
        active_objects.append(self)
        # super().__init__(image, x, y)
        # self.original_image = image
        # self.movement_speed = 5*armor.debuff
        # self.armor = armor #armor class that inherits from item class but has its own attribute called debuff
        # self.left = True

    def update(self):
        sprite = self.entity.get(Sprite)

        if is_key_pressed(pygame.K_w):
            self.entity.y -= self.movement_speed

        if is_key_pressed(pygame.K_a):
            self.entity.x -= self.movement_speed
            #self.left = True

        if is_key_pressed(pygame.K_s):
            self.entity.y += self.movement_speed

        if is_key_pressed(pygame.K_d):
            self.entity.x += self.movement_speed
            #self.left = False
        
        #self.image = pygame.transform.flip(self.original_image,self.left, False)
            
        camera.x = self.x - camera.width/2 + sprite.image.get_width()/2
        camera.y = self.y - camera.height/2 + sprite.image.get_height()/2
        
    # def collision(self):
    #     if is_key_pressed(pygame.K_w):
    #         self.y += 5

    #     if is_key_pressed(pygame.K_a):
    #         self.x += 5

    #     if is_key_pressed(pygame.K_s):
    #         self.y -= 5
            
    #     if is_key_pressed(pygame.K_d):
    #         self.x -= 5

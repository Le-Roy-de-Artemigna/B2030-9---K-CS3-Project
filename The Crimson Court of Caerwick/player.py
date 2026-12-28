import pygame
from camera import camera
from input import is_key_pressed
from sprite import Sprite
from entity import active_objects

movement_speed = 5
facing_left = True

class Player:
    def __init__(self):
        active_objects.append(self)
        #*armor.debuff
        # self.armor = armor armor class that inherits from item class but has its own attribute called debuff

    def update(self):
        sprite = self.entity.get(Sprite)

        if is_key_pressed(pygame.K_w):
            self.entity.y -= movement_speed

        if is_key_pressed(pygame.K_a):
            self.entity.x -= movement_speed
            facing_left = True

        if is_key_pressed(pygame.K_s):
            self.entity.y += movement_speed

        if is_key_pressed(pygame.K_d):
            self.entity.x += movement_speed
            facing_left = False
        
        spriteimage = pygame.transform.flip(sprite.image,facing_left, False)
            
        camera.x = self.entity.x - camera.width/2 + spriteimage.get_width()/2
        camera.y = self.entity.y - camera.height/2 + spriteimage.get_height()/2
        
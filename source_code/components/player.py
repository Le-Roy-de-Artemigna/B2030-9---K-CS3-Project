import pygame
from core.camera import camera
from components.entity import active_objects
from core.input import is_key_pressed
from components.physics import Body, triggers, Teleporter
from components.sprite import Sprite

movement_speed = 5

class Player:
    def __init__(self):
        # active_objects.append(self)
        self.facing_left = True
        #other attributes, armor, weapon, shield (probably just an armament for the player)
        #quests given
        #inventory
        self.inventory = []
        self.armaments = []
        
    def update(self):
        previous_x = self.entity.x
        previous_y = self.entity.y
        body = self.entity.get(Body)
        sprite = self.entity.get(Sprite)

        if is_key_pressed(pygame.K_w):
            self.entity.y -= movement_speed

        if is_key_pressed(pygame.K_s):
            self.entity.y += movement_speed

        if not body.is_position_valid():
            self.entity.y = previous_y

        if is_key_pressed(pygame.K_a):
            self.entity.x -= movement_speed
            if self.facing_left:
                sprite.image = pygame.transform.flip(sprite.image, True, False)
                self.facing_left = False

        if is_key_pressed(pygame.K_d):
            self.entity.x += movement_speed
            if not self.facing_left:
                sprite.image = pygame.transform.flip(sprite.image, True, False)
                self.facing_left = True

        if not body.is_position_valid():
            self.entity.x = previous_x
            
        camera.x = self.entity.x - camera.width / 2 + sprite.image.get_width() / 2
        camera.y = self.entity.y - camera.height / 2 + sprite.image.get_height() / 2
        for trigger in triggers:
            if body.is_colliding_with(trigger):
                trigger.colliding()

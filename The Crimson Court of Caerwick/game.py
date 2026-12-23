import pygame
import input
from camera import createscreen
from map import Tile
from map import Map
from player import Player
from sprite import sprites

#Pygame initialization
pygame.init()

#Pygame setup
# screen = pygame.display.set_mode((960, 540))
# pygame.display.set_caption("The Crimson Court of Caerwick")
clear_color = (63, 155, 11)
screen = createscreen(960,540,"The Crimson Court of Caerwick")

#Player object and sprite
player_img = pygame.image.load("graphics/Test.png").convert_alpha()
player_img = pygame.transform.scale_by(player_img, (4, 4))
player = Player(player_img, 480, 270)

#Map
tile_types = [Tile("stone","graphics/tiles/test stone.png",False,True),
              Tile("wood","graphics/tiles/test wood.png",False,False)]
gamemap = Map("graphics/maps/map.map")

#Camera
camera = pygame.Rect(player.x-480,player.y-240,960,540)

running = True

#Game Loop
while running: 
    #Required Event Pygame Loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN: 
            input.keys_down.add(event.key)
        elif event.type == pygame.KEYUP:
            input.keys_down.remove(event.key) 

    #Update code
    tile = 
    if player.colliderect(tile) and tile.solid = True:
        if is_key_pressed(pygame.K_w):
            self.y =
        if is_key_pressed(pygame.K_a):
            self.x = self.movement_speed
            
        if is_key_pressed(pygame.K_s):
            self.y = self.movement_speed
        if is_key_pressed(pygame.K_d):
            self.x = self.movement_speed
            self.left = False

    #Draw code
    screen.fill(clear_color)
    gamemap.draw(screen,tile_types)
    for s in sprites:
        s.draw(screen)
    pygame.display.flip()

    pygame.time.delay(17)
    
pygame.quit()
import pygame
from input import is_key_pressed, keys_down
from camera import createscreen
from map import Tile, Map
from player import Player
from sprite import Sprite, sprites
from entity import Entity, active_objects

#Pygame initialization
pygame.init()
font = pygame.font.Font(None, 36)
#Pygame setup

clear_color = (63, 155, 11)
screen = createscreen(960, 540, "The Crimson Court of Caerwick")

#Player object and sprite
player_img = pygame.image.load("graphics/Test.png").convert_alpha()
player_img = pygame.transform.scale_by(player_img, (4, 4))
player = Entity(Player(), Sprite(player_img), x = 480, y = 270)

#Map
tile_types = [Tile("stone","graphics/tiles/test stone.png",False,False),
              Tile("wood","graphics/tiles/test wood.png",False,True)]

gamemap = Map("graphics/maps/map.map")

#Camera
camera = pygame.Rect(player.x-480,player.y-240, 960, 540)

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
    for object in active_objects:
        object.update()

    # if gamemap.identify_tile(player).solid:
    #     if is_key_pressed(pygame.K_w):
    #         player.y += 5

    #     if is_key_pressed(pygame.K_a):
    #         player.x += 5

    #     if is_key_pressed(pygame.K_s):
    #         player.y -= 5

    #     if is_key_pressed(pygame.K_d):
    #         player.x -= 5

    #     player.update()
                    
    #Draw code
    screen.fill(clear_color)
    gamemap.draw(screen,tile_types)
    
    for s in sprites:
        s.draw(screen)
        
    pygame.display.flip()

    pygame.time.delay(17)
    
pygame.quit()

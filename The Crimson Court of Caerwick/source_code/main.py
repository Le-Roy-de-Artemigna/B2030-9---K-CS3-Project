import pygame
from core.area import Area, area
from core.camera import create_screen
from components.entity import Entity, active_objects
from core.map import Tile, Map
from components.physics import Body
from components.player import Player
from components.sprite import Sprite, sprites
from data.tile_types import tile_types

#Pygame initialization
pygame.init()
font = pygame.font.Font(None, 36)

#Pygame setup
clear_color = (63, 155, 11)
screen = create_screen(960, 540, "The Crimson Court of Caerwick")

#Area
area = Area("graphics/maps/test.map", tile_types)

#Running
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
    for active_object in active_objects:
        active_object.update()
                    
    #Draw code
    screen.fill(clear_color)
    area.map.draw(screen, tile_types)
    
    for s in sprites:
        s.draw(screen)
    pygame.display.flip()

    #Frame control
    pygame.time.delay(17)
    
pygame.quit()

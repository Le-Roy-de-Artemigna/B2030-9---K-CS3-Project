import pygame
import input
from camera import createscreen
from map import Tile, Map
from player import Player
from sprite import Sprite, sprites
from entity import Entity, active_objects
from physics import Body

#Pygame initialization
pygame.init()
font = pygame.font.Font(None, 36)

#Pygame setup
clear_color = (63, 155, 11)
screen = createscreen(960, 540, "The Crimson Court of Caerwick")

#Player
player_img = pygame.image.load("graphics/Test.png").convert_alpha()
player_img = pygame.transform.scale_by(player_img, (4, 4))
player = Entity(Player(), Sprite(player_img), Body(1, 16, 64, 64), x = 480, y = 270)

#Map
tile_types = [Tile("stone", "graphics/tiles/test stone.png", False, False),
              Tile("wood", "graphics/tiles/test wood.png", False, False),
              Tile("water","graphics/tiles/test water.png", False, True)]
gamemap = Map("graphics/maps/map.map", tile_types, 64)

#Camera
camera = pygame.Rect(player.x-480,player.y-240, 960, 540)
running = True

#Creating characters
def create_character(image, x, y):
    image = pygame.image.load(image).convert_alpha()
    image = pygame.transform.scale_by(image, (4, 4))
    Entity(Sprite(image), Body(1, 16, 64, 64), x = x, y = y)

create_character("graphics/characters/City Watch with Iron Plate Armor, Arming Sword, and Heater Shield.png", x = 608, y = 398)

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
                    
    #Draw code
    screen.fill(clear_color)
    gamemap.draw(screen,tile_types)
    
    for s in sprites:
        s.draw(screen)
    pygame.display.flip()

    #Frame control
    pygame.time.delay(17)
    
pygame.quit()

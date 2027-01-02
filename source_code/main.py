import pygame
from core.area import Area, area
from core.camera import create_screen
from core.input import keys_down,Button,is_button_pressed
from core.menu import MainMenu, Menu
from core.inventory import Inventory
from components.entity import active_objects
from components.sprite import sprites

#Pygame initialization
pygame.init()
font = pygame.font.Font(None, 36)

#Pygame setup
clear_color = (63, 155, 11)
screen = create_screen(960, 540, "The Crimson Court of Caerwick")
main_menu = MainMenu(screen,font,"graphics/characters/Blacksmith.png")
inventory = Inventory(True)
buttons = [Button(100,100,50,50,lambda: inventory.draw_inventory(screen),"Inventory")]
menu = Menu(screen,font,buttons)

from data.tile_types import tile_types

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
            keys_down.add(event.key)

        elif event.type == pygame.KEYUP:
            keys_down.discard(event.key)

        # elif event.type == pygame.KEYDOWN: 
        #     input.keys_down.add(event.key)

        # elif event.type == pygame.KEYUP:
        #     input.keys_down.remove(event.key) 

    #Update code
    for active_object in active_objects:
        active_object.update()
                    
    #Draw code
    screen.fill(clear_color)
    if main_menu.running:
        main_menu.create_menu()
        if main_menu.click_button() == False:
            running=False
    else:
        area.map.draw(screen)
        for s in sprites:
            s.draw(screen)
        menu.draw_menu()
        for button in buttons:
            if is_button_pressed(button.rect):
                menu.hidden_stuff.append(button.function)

            
    pygame.display.flip()

    #Frame control
    pygame.time.delay(17)


    
pygame.quit()

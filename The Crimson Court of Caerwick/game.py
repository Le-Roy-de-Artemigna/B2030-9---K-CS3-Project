import pygame
import input
from player import Player
from sprite import sprites


pygame.init()

#Pygame Setup
screen = pygame.display.set_mode((960, 540))
pygame.display.set_caption("The Crimson Court of Caerwick")
clear_color = (63, 155, 11) #This is a test color. The color is grass green. Colors use RGB code.

running = True

player = Player("pixil-frame-0.png",0, 0)

#Game Loop
while running: 
    #Required Event Pygame Loop
    for event in pygame.event.get():
        if event.type == pygame.QUIT: #Let's us close the program by hitting the X button at the top of the screen
            running = False
        elif event.type == pygame.KEYDOWN: 
            input.keys_down.add(event.key)
        elif event.type == pygame.KEYUP:
            input.keys_down.remove(event.key) 

    #Update code
    player.update()

    #Draw code
    screen.fill(clear_color)
    for s in sprites:
        s.draw(screen)
    pygame.display.flip()
    

pygame.quit()
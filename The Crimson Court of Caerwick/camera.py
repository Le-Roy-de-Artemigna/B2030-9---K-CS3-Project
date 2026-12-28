import pygame

camera = pygame.Rect(0, 0, 0, 0)

def createscreen(width, height, title):
    creen = pygame.display.set_mode((960, 540))
    pygame.display.set_caption(title)
    camera.width = width
    camera.height = height
    return creen

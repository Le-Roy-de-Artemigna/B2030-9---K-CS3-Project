import pygame

class Tile:
    def __init__(self,name,image,solidity):
        self.name = name
        self.image = pygame.image.load(image)
        self.solid = solidity #can u walk through or no

class Map:
    def __init__(self,textdata):
        self.map = []
        data = open(textdata)
        for i in 
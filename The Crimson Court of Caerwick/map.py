import pygame

class Tile:
    def __init__(self,name,image,solidity):
        self.name = name
        self.image = pygame.image.load(image)
        self.solid = solidity #can u walk through or no

class Map:
    def __init__(self,textdata):
        self.map = []
        data = open(textdata,"r")
        actualdata = data.read().splitlines()
        data.close()
        for line in actualdata:
            row = []
            for tile in line:
                row.append(int(tile,16))
            self.map.append(row)
    def draw(self,screen,tiletypes):
        for y, row in enumerate(self.map):
            for x, point in enumerate(row):
                dimx, dimy = tiletypes[point].size
                location = (dimx*x,dimy*y)
                image = tiletypes[point]
                screen.blit(image,location)
    
            

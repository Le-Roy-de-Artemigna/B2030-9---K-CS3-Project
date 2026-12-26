import pygame
from camera import camera

class Tile:
    def __init__(self, name, image, interactible, solidity):
        self.name = name
        self.image = pygame.image.load(image)
        self.interactible = interactible
        self.solid = solidity

class Map:
    def __init__(self, textdata):
        self.map = []
        data = open(textdata, "r")
        actualdata = data.read().splitlines()
        data.close()

        for line in actualdata:
            row = []

            for tile in line:
                row.append(int(tile,16))

            self.map.append(row)

    def identify_tile(self, player):
        for row in self.map:
            for tile in row:
                if player.colliderect(tile):
                    return tile
                
    def draw(self, screen, tiletypes):
        for y, row in enumerate(self.map):
            for x, point in enumerate(row):
                img = tiletypes[point].image
                picture = pygame.transform.scale_by(img, (4, 4))
                dimx, dimy = picture.get_size()
                location = (dimx*x-camera.x, dimy*y-camera.y)
                screen.blit(picture, location)
      
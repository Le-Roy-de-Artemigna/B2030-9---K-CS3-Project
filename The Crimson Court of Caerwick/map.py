import pygame
from camera import camera
from math import ceil

map = None

class Tile:
    def __init__(self, name, image, interactible, is_solid):
        self.name = name
        self.image = pygame.image.load(image)
        self.interactible = interactible
        self.is_solid = is_solid

class Map:
    def __init__(self, map_file, tile_kinds, tile_size):
        global map
        self.tile_kinds = tile_kinds
        map = self

        file = open(map_file, "r")
        data = file.read()
        file.close()

        self.tiles = []
        for line in data.split('\n'):
            row = []
            for tile_number in line:
                row.append(int(tile_number))

            self.tiles.append(row)

        self.tile_size = tile_size

    def is_point_solid(self, x, y):
        x_tile = int(x / self.tile_size)
        y_tile = int(y / self.tile_size)

        if x_tile < 0 or \
            y_tile < 0 or \
            y_tile >= len(self.tiles) or \
            x_tile >= len(self.tiles[y_tile]):
            return False
        
        tile = self.tiles[y_tile][x_tile]
        return self.tile_kinds[tile].is_solid


    def is_rect_solid(self, x, y, width, height):
        x_checks = int(ceil(width / self.tile_size))
        y_checks = int(ceil(height / self.tile_size))

        for yi in range(y_checks):
            for xi in range(x_checks):
                x = xi * self.tile_size + x
                y = yi * self.tile_size + y

                if self.is_point_solid(x, y):
                    return True
                
        if self.is_point_solid(x + width, y):
            return True
        
        if self.is_point_solid(x, y + height):
            return True
        
        if self.is_point_solid(x + width, y + height):
            return True
        
        return False

    def draw(self, screen, tile_kinds):
        for y, row in enumerate(self.tiles):
            for x, point in enumerate(row):
                img = tile_kinds[point].image
                picture = pygame.transform.scale_by(img, (4, 4))
                dimx, dimy = picture.get_size()
                location = (dimx*x-camera.x, dimy*y-camera.y)
                screen.blit(picture, location)

import pygame
from math import ceil

map = None
tile_size = 64

class Tile:
    def __init__(self, name, image, interactible, is_solid):
        self.name = name
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.scale(self.image, (64, 64))
        self.interactible = interactible
        self.is_solid = is_solid

        print(name, self.image.get_size()) #Checks if tile size is correct

class Map:
    def __init__(self, data, tile_kinds):
        global map

        #Keeping a list of tile kinds
        self.tile_kinds = tile_kinds
        
        map = self

        #Setting up tiles from loaded data
        self.tiles = []
        for line in data.split('\n'):
            row = []
            for tile_number in line:
                row.append(int(tile_number))

            self.tiles.append(row)

        #Pixel size of tiles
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

    def draw(self, screen):
        #Going row by row
        from core.camera import camera

        for y, row in enumerate(self.tiles):
            # Within the current row, go through each tile
            for x, tile in enumerate(row):
                location = (x * self.tile_size - camera.x, y * self.tile_size - camera.y)
                image = self.tile_kinds[tile].image
                screen.blit(image, location)

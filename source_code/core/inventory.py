import pygame
from core.input import is_button_pressed

class Inventory:
    def __init__(self):
        self.item_list = []#list contains item classes
        self.itemrects = []#list contains item rectangles/images
        
    def draw_inventory(self, screen, open):
        self.itemrects.clear()
        while open:
            inventorybox = pygame.Rect(275, 480, 410, 50)
            pygame.draw.rect(screen, (128, 128, 128), inventorybox)

            for i in range(10):
                pygame.draw.rect(screen, (80, 80, 80), pygame.Rect(i*42+285, 410, 30, 30))

            for num, item in enumerate(self.item_list):
                itemimage = pygame.transform.scale_by(item.image, (1.875,1.875))
                itemrect = itemimage.get_rect(num*42+285,410)
                self.itemrects.append(itemrect)
                screen.blit(itemimage, itemrect)
            
            close_button = pygame.Rect(585, 430, 100, 50)
            pygame.draw.rect(screen, (80, 80, 80), close_button)
            if is_button_pressed(close_button):
                open = False

    def add_item(self, item):
        self.item_list.append(item)

    def remove_item(self, item):
        for listitem in self.item_list:
            if listitem == item:
                self.item_list.remove(item)

    def click(self):
        for rectangle,item in self.itemrects:
            if is_button_pressed(rectangle):
                return item
                    
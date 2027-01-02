import pygame
from core.input import is_button_pressed

class Inventory:
    def __init__(self,open):
        self.item_list = []#list contains item classes
        self.itemrects = []#list contains item rectangles/images
        self.open = open
        
    def draw_inventory(self, screen):
        self.itemrects.clear()
        self.open = True
        if self.open:
            inventorybox = pygame.Rect(275, 480, 430, 50)
            pygame.draw.rect(screen, (128, 128, 128), inventorybox)

            for i in range(10):
                pygame.draw.rect(screen, (80, 80, 80), pygame.Rect(i*42+285, 490, 30, 30))

            for num, item in enumerate(self.item_list):
                itemimage = pygame.transform.scale_by(item.image, (1.875,1.875))
                itemrect = itemimage.get_rect(num*42+285,410)
                self.itemrects.append(itemrect)
                screen.blit(itemimage, itemrect)
            
            close_button = pygame.Rect(535, 455, 50, 25)
            pygame.draw.rect(screen, (80, 80, 80), close_button)
            if is_button_pressed(close_button):
                self.open = False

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
                    
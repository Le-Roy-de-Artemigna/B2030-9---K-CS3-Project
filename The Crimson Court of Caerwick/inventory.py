import pygame
import input

class Inventory:
    def __init__(self, itemlist):
        self.itemlist = itemlist
        self.itemrects = []#list contains item
        
    def draw(self,screen,open):
        self.itemrects.clear()
        if open:
            inventorybox = pygame.Rect(80,400,800,100)
            pygame.draw.rect(screen,(128,128,128),inventorybox)
            for i in range(10):
                pygame.draw.rect(screen,(80,80,80),pygame.Rect(i*76+100,410,80,80))
            for item in self.itemlist
                itemimage = pygame.transform.scale_by(item.image,(5,5))
                self.itemrects.append((itemimage.get_rect(self.itemlist.index(item)*76+100,40,item))
                screen.blit(itemimage,(self.itemlist.index(item)*76+100,40))
    def click(self,item):
        for rectangle,item in self.itemrects:
            if is_button_pressed(rectangle):
                return item
                    
                    
                
             
                
            
        
        
                


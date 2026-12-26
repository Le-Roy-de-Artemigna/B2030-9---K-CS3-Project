import pygame
import input

class Inventory:
    def __init__(self, itemlist):
        self.itemlist = itemlist #list contains item
        
    def draw(self,screen,open):
        if open:
            inventorybox = pygame.Rect(80,400,800,100)
            pygame.draw.rect(screen,(128,128,128),inventorybox)
            for i in range(10):
                pygame.draw.rect(screen,(80,80,80),pygame.Rect(i*76+100,410,80,80))
            for item in self.itemlist
                itemimage = pygame.transform.scale_by(item.image,(5,5))
                screen.blit(itemimage,(self.itemlist.index(item)*76+100,40))
            if is_button_pressed(self.itemlist):
                #do item action
                
             
                
            
        
        
                


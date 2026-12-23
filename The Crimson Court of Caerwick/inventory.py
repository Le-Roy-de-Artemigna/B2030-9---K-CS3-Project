import pygame

class Inventory:
    def __init__(self, itemlist):
        self.itemlist = itemlist #list contains item
        
    def draw(self,screen,open):
        if open:
            inventorybox = pygame.Rect(80,400,800,100)
            pygame.draw.rect(screen,(128,128,128),inventorybox)
            for i in range(1,11):
                pygame.draw.rect(inventorybox,(80,80,80),pygame.Rect(80,80,i*76+20,10))
                inventorybox.blit(self.itemlist[i].image,(40,40))
            
        
        
                


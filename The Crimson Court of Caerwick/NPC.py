import pygame
from player import Player,collision
from game import font
from sprite import Sprite
from camera import camera


class NPC(Sprite):
    def __init__(self,x,y,image):
        super().__init__(x,y,image)

    def draw(self,screen):
        screen.blit(self.image, (self.x-camera.x,self.y-camera.y))

    def interact(self):
        pass


class City_Folk(NPC):
    def __init__(self,x,y,image):
        super().__init__(x,y,image)

    def message(self,text,screen):
        textbox = pygame.Rect(200,600,200,200)
        text = font.render(text,True,(255,255,255))
        pygame.draw.rect(screen,(0,0,0),textbox)
        textbox.blit(text,(0,0))

    def interact(self,player: Player,text):
        if player.colliderect(self):
            player.collision()
            self.message(text)
        
class Enemies(NPC):
    def __init__(self,hp,dp,weapon,x,y):
        super().__init__(x,y)
        self.hp = hp
        self.dp = dp
        self.weapon = weapon 
        
    def interact(self):
        pass
    def drop(self):
        pass
        
class QuestGiver(NPC):
    def __init__(self,quest,questdone,x,y):
        super().__init__(quest,questdone,x,y)
                         
    def name(self):
        pass

    def name(self):
        pass
    
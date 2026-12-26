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

    def message(self,text,screen):
        textbox = pygame.Rect(200,600,200,200)
        text = font.render(text,True,(255,255,255))
        pygame.draw.rect(screen,(0,0,0),textbox)
        textbox.blit(text,(0,0))



class City_Folk(NPC):
    def __init__(self,x,y,image):
        super().__init__(x,y,image)

    def interact(self,player: Player,text):
        if player.colliderect(self):
            player.collision()
            self.message(text)
        
class Enemies(NPC):
    def __init__(self,hp,dp,weapon,x,y):
        super().__init__(x,y,image)
        self.hp = hp
        self.dp = dp
        self.weapon = weapon 
        self.drop = False
        if hp = 0:
            self.drop = True
        
    def interact(self,player: Player):
        if player.colliderect(self):
            player.collision()
            self.attack(player)
    

class QuestGiver(NPC):
    def __init__(self,*quests,questdone,x,y,image):
        super().__init__(x,y,image)
        self.quest = []
        self.questdone = False
        for quest in quests:
            self.quest.append(quest)

     def message(self,text,screen):
        textbox = pygame.Rect(200,600,200,200)
        yesbox = pygame.Rect(300,650,50,25)
        nobox = pygame.Rect (300,550,50,25)
        text = font.render(text,True,(255,255,255))
        pygame.draw.rect(screen,(0,0,0),textbox)
        pygame.draw.rect(screen,(0,255,0),yesbox)
        pygame.draw.rect(screen,(255,0,0),nobox)
        screen.blit(text,(200,0))
                         
    def interact(self,player,text):
        if player.colliderect(self):
            player.collision()
            self.message(text)
            
        pass

    def name(self):
        pass
    

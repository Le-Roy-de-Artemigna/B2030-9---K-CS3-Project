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
        self.talking = False

    def interact(self,player: Player,text):
        if player.colliderect(self):
            player.collision()
            self.talking = True
        if self.talking == True:
            self.message(text)
            if is_button_pressed(screen):
                self.talking=False
        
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

class Quest:
    def __init__(self,giver,title,condition,progress):
        #how in the WORLD do i make a VARIABLE condition, something called lambda !!!
        #remember this
        self.giver = givre
        self.title = title
        self.condition = condition
        self.progress = progress

class QuestGiver(NPC):
    def __init__(self,*quests,questdone,x,y,image):
        super().__init__(x,y,image)
        self.quest = []
        self.questdone = False
        self.talking = False
        self.yesbox = pygame.Rect(300,650,50,25)
        self.nobox = pygame.Rect(300,550,50,25)
        for quest in quests:
            self.quest.append(quest)

     def message(self,text,screen):
        textbox = pygame.Rect(200,600,200,200)
        text = font.render(text,True,(255,255,255))
        pygame.draw.rect(screen,(0,0,0),textbox)
        pygame.draw.rect(screen,(0,255,0),self.yesbox)
        pygame.draw.rect(screen,(255,0,0),self.nobox)
        screen.blit(text,(200,0))
                         
    def interact(self,player,text,screen):
        if player.colliderect(self):
            player.collision()
            self.talking = True
        if self.talking = True:
            self.message(text,screen)
            if is_button_pressed(self.yesbox) and len(self.quest)!=0:
                givequest(player,self.quest[0])
                self.talking = False:
            elif is_button_pressed(self.yesbox):
                self.talking = False

    def givequest(self,player,quest):
        #player also has quests attribute probably
        player.quest.append(quest)
        self.quest.pop(0)
        
    

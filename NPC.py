# import pygame
# from input import is_button_pressed
# from entity import active_objects
# from player import Player
# from physics import collision
# from source_code.main import font
# from sprite import Sprite
# from camera import camera

# class NPC:
#     def __init__(self):
#         active_objects.append(self)
#         self.sprite = self.entity.get(Sprite), #NPC = Entity(NPC(),Sprite(img),x,y)
        
#     def draw(self,screen):
#         screen.blit(self.entity.get(Sprite).image, (self.entity.x-camera.x, self.entity-camera.y))

#     def message(self, text, screen):
#         textbox = pygame.Rect(200, 600, 200, 200)
#         text = font.render(text, True, (255, 255, 255))
#         pygame.draw.rect(screen, (0, 0, 0), textbox)
#         textbox.blit(text, (0, 0))

# class City_Folk(NPC):
#     def __init__(self):
#         self.talking = False

#     def interact(self, player: Player, text,screen):
#         if player.colliderect(self):
#             player.collision()
#             self.talking = True

#         if self.talking == True:
#             self.message(text)
#             if is_button_pressed(screen):
#                 self.talking = False
        
# class Enemies(NPC):
#     def __init__(self, health_points, damage_points, weapon):
#         self.health_points = health_points
#         self.damage_points = damage_points
#         self.weapon = weapon 
#         self.drop = False

#         if health_points == 0:
#             self.drop = True
        
#     def interact(self, player: Player):
#         if player.colliderect(self):
#             player.collision()
#             self.attack(player)

# class Quest:
#     def __init__(self, giver, title, condition, progress):
#         #how in the WORLD do i make a VARIABLE condition, something called lambda !!!
#         #remember this
#         self.giver = giver
#         self.title = title
#         self.condition = condition
#         self.progress = progress

# class Quest_Giver(NPC):
#     def __init__(self, *quests, quest_done):
#         self.quest = []
#         self.quest_done = False
#         self.talking = False
#         self.yes_box = pygame.Rect(300, 650, 50, 25)
#         self.no_box = pygame.Rect(300, 550, 50, 25)

#         for quest in quests:
#             self.quest.append(quest)

#     def message(self, text, screen):
#         textbox = pygame.Rect(200, 600, 200, 200)
#         text = font.render(text, True, (255, 255, 255))
#         pygame.draw.rect(screen, (0, 0, 0), textbox)
#         pygame.draw.rect(screen, (0, 255, 0), self.yes_box)
#         pygame.draw.rect(screen, (255, 0, 0), self.no_box)
#         screen.blit(text, (200, 0))
                         
#     def interact(self, player, text, screen):
#         if player.colliderect(self):
#             player.collision()
#             self.talking = True

#         if self.talking == True:
#             self.message(text,screen)
            
#             if is_button_pressed(self.yesbox) and len(self.quest) != 0:
#                 self.give_quest(player)
#                 self.talking = False

#             elif is_button_pressed(self.yesbox):
#                 self.talking = False

#     def give_quest(self, player):
#         #player also has quests attribute probably
#         player.quest.append(self.quest[0])
#         self.quest.pop(0)
        
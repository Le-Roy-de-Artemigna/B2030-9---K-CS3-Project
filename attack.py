# import pygame
# from source_code.main import font
# from map import Tile, Map

# class Attack_Area:
#     def __init__(self, player,mouse_position, *allies, **enemies, ):
#         self.player = player
#         self.allies = []
#         self.enemies = []
#         self.mouse_pos = mouse_position

#         for ally in allies:
#             self.allies.append(ally)
            
#         for enemy in enemies:
#             self.enemies
            
#         self.turn_rects = []

#     def prep_battlefield(self, field, screen, tile_types): #field is a map file that is only used during battles
#         field.draw(screen, tile_types)
#         pygame.draw.rect(screen, (150, 75, 0), pygame.Rect(0, 540, 960, 80))

#         for button in range(1,5):
#             if button % 2 == 0:
#                 turn_rect = pygame.draw(screen, (180, 100, 0), pygame.Rect(640+70*(button/2), 360, 50, 60))
#                 turn_text = font.render(self.player.turn.name[button-1], True, (255, 255, 255))
#                 self.turn_rects.append(turn_rect)
#                 screen.blit(turn_text, (640+70*(button/2)+25, 390))
                
#             else:
#                 turn_text = font.render(self.player.turn.name[button-1], True, (255, 255, 255))
#                 turn_rect = pygame.draw(screen, (180, 100, 0), pygame.Rect(640+70*((button+1)/2), 430, 50, 60))
#                 self.turn_rects.append(turn_rect)
#                 screen.blit(turn_text, (640+70*((button+1)/2)+25, 460))
                
#         for ally in self.allies:
#             if ally == 2:
#                 pass

# #ok i need to sleep i can work on this tomorrow

        
# #---ENEMYSTATS------
# #---ENEMYSPRITES----
# #----BATTLEFIELD---- (map)
# #---PLAYERSPRITE---- (image)
# #----PLAYERSTATS---- (inventory,health,attackpoints)
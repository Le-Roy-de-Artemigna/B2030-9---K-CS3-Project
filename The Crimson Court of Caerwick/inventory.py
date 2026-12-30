# import pygame
# from input import is_button_pressed

# class Inventory:
#     def __init__(self):
#         self.item_list = []#list contains item classes
#         self.itemrects = []#list contains item rectangles/images
        
#     def draw(self, screen, open):
#         self.itemrects.clear()
#         if open:
#             inventorybox = pygame.Rect(80, 400, 800, 100)
#             pygame.draw.rect(screen, (128, 128, 128), inventorybox)

#             for i in range(10):
#                 pygame.draw.rect(screen, (80, 80, 80), pygame.Rect(i*76+100, 410, 80, 80))

#             for num, item in enumerate(self.item_list):
#                 itemimage = pygame.transform.scale_by(item.image, (5, 5))
#                 itemrect = itemimage.get_rect(num*76+100, 410, item)
#                 self.itemrects.append(itemrect)
#                 screen.blit(itemimage, itemrect)

#     def add_item(self, item):
#         self.item_list.append(item)

#     def remove_item(self, item):
#         for listitem in items:
#             if listitem == item:
#                 self.item_list.discard(item)

#     def click(self):
#         for rectangle,item in self.itemrects:
#             if is_button_pressed(rectangle):
#                 return item
                    
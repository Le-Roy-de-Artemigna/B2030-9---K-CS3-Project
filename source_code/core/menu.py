import pygame
from core.input import Button,is_button_pressed

class MainMenu:
    def __init__(self, screen,font,titleimage):
        self.title=pygame.image.load(titleimage)
        self.screen = screen
        self.font = font
        self.buttons = ["Play Game", "Credits", "Quit"]
        self.running = True
        self.text =[]

    def create_menu(self):
        self.screen.fill((67,6,7))
        self.screen.blit(self.title, (100, 20))
        for i, button in enumerate(self.buttons):
            pygame.draw.rect(self.screen,(67,67,67),pygame.Rect(100, 100 + i * 50, 200, 40))
            text = self.font.render(button, True, (255, 255, 255))
            text_box = text.get_rect(center=(200,120+i*50))
            self.text.append(text_box)
            self.screen.blit(text, text_box)
        

    def click_button(self):
        for button in self.text:
            if is_button_pressed(self.text[0]):
                self.running = False
                return True
            #elif button == self.text[1]:
            # this is for the credits
            if is_button_pressed(self.text[2]):
                self.running = False
                return False

class Menu:
    def __init__(self,screen,font,buttons):
        self.screen = screen
        self.font = font
        self.buttons = buttons
        self.hidden_stuff = []

    def draw_menu(self):
        for button in self.buttons:
           button.draw_button(self.screen, self.font)
           self.execute()
    
    def execute(self):
        for button in self.hidden_stuff:
            button()


           
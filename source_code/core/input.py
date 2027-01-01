import pygame
keys_down = set()

def is_key_pressed(key):
    return key in keys_down

def is_button_pressed(rectangle):
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            if rectangle.collidepoint(event.pos):
                return True 
buttons = []

class Button:
    def __init__(self, x, y, width, height, function,button_text):
        self.rect = pygame.Rect(x,y,width,height)
        self.function = function
        self.button_text = button_text
        buttons.append(self)

    def draw_button(self, screen, font):
        pygame.draw.rect(screen,(67,67,67),self.rect)
        text = font.render(self.button_text, True, (255, 255, 255), self.rect)
        text_box = text.get_rect(center=(self.rect.center))
        screen.blit(text, text_box)

    def execute(self):
        if is_button_pressed(self.rect):
            self.function()
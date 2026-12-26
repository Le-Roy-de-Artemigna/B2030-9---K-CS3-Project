keys_down = set()

def is_key_pressed(key):
    return key in keys_down

def is_button_clicked(rectangle):
    for event in pygmae.event.get():
        if event.type = pygame.MOUSEBUTTONDOWN():
            if rectangle.collidepoint(event.pos):
                return True 

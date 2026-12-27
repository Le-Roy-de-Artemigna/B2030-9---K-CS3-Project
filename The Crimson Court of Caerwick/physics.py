def collision(self):
    if is_key_pressed(pygame.K_w):
      self.y += 5

    if is_key_pressed(pygame.K_a):
      self.x += 5

    if is_key_pressed(pygame.K_s):
      self.y -= 5
            
    if is_key_pressed(pygame.K_d):
      self.x -= 5

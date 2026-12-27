def collision(player):
    if is_key_pressed(pygame.K_w):
      player.y += player.movement_speed
    if is_key_pressed(pygame.K_a):
      player.x += player.movement_speed
    if is_key_pressed(pygame.K_s):
      player.y -= player.movement_speed
    if is_key_pressed(pygame.K_d):
      player.x -= player.movement_speed

from pygame import Rect
from components.entity import active_objects

bodies = []
triggers= []

class Object:
  def __init__(self, x = 0, y = 0, width = 32, height = 32):
    self.hitbox = Rect(x, y, width, height)

  def is_colliding_with(self, other):
    x = self.entity.x + self.hitbox.x
    y =  self.entity.y + self.hitbox.y
    other_x = other.entity.x + other.hitbox.x
    other_y = other.entity.y + other.hitbox.y

    if x < other_x + other.hitbox.width and \
      x + self.hitbox.width > other_x and \
      y < other_y + other.hitbox.height and \
      y + self.hitbox.height > other_y:
      return True
    else:
      return False

class Trigger(Object):
   def __init__(self, colliding, x = 0, y = 0, width =64, height = 64):
    super().__init__(x, y, width, height)
    triggers.append(self)
    self.colliding = colliding
     
def teleport(area_file,player_x,player_y):
  from components.player import Player
  from core.area import area
  area.load_file(area_file)
  for object in active_objects:
    if isinstance(object,Player):
      object.x=player_x*64
      object.y=player_y*64

class Teleporter(Trigger):
  def __init__(self, area_file, player_x=None, player_y=None, x = 0, y = 0, width = 64, height = 64):
    super().__init__(lambda: teleport(area_file,int(player_x),int(player_y)),x, y, width, height)
    
  


class Body(Object):
  def __init__(self, x = 0, y = 0, width = 32, height = 32):
    super().__init__(x, y, width, height)
    bodies.append(self)

  def is_position_valid(self):
    from core.map import map
    x = self.entity.x + self.hitbox.x
    y = self.entity.y + self.hitbox.y

    if map.is_rect_solid(x, y, self.hitbox.width, self.hitbox.height):
      return False

    for body in bodies:
      if body != self and body.is_colliding_with(self):
        return False
    return True

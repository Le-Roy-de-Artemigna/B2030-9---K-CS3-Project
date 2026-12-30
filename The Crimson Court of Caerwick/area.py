import pygame

class Area:
  def __init__(self,tile_types,tile_size):
    self.tile_types = tile_size
    self.tile_size = tile_types

  def reset_everything(self):
    from physics import triggers,bodies
    from sprite import sprites
    from entity import active_objects
    triggers.clear()
    bodies.clear()
    sprites.clear()
    active_objects.clear()
    self.entities=[]

  def load_area(self,file)
    file = open(map_file, "r")
    filedata = file.read().split("-")
    file.close()
    
    map_data=filedata[0]
    entity_data=filedata[1]
    self.map = Map(mapdata,self.tile_types,self.tile_size)
    self.entities=[]
    entities = entity_data.split("\n")
    for entity in entities:
      attributes = entity.split(",")
      id = attributes[0]
      x = attributes[1]
      y = attributes[2]
      for i in range(0,3):
        attributes.pop(i)
      self.entities.append(create_entity(id,x,y,attributes))
    
      

    

from core.map import Map
from data.objects import create_entity

area = "graphics/maps/map.map"

class Area:
  def __init__(self, area_file, tile_types):
    global area
    area = self
    self.tile_types = tile_types
    self.load_file(area_file)
  
  def reset_everything(self):
    from components.physics import triggers,bodies
    from components.sprite import sprites
    from components.entity import active_objects
    triggers.clear()
    bodies.clear()
    sprites.clear()
    active_objects.clear()
    self.entities=[]

  def load_file(self, area_file):
    self.reset_everything()
    #Reading all the file data
    file = open(area_file, "r")
    data = file.read()
    file.close()

    #Spliting the data using '-'
    chunks = data.split('-')
    tile_map_data = chunks[0]
    entity_data = chunks[1]

    #Loading the map
    self.map = Map(tile_map_data, self.tile_types)

    #Loading the entities
    self.entities = []
    entity_lines = entity_data.split("\n")[1:]

    for line in entity_lines:
      try:
        items = line.split(',')
        id = int(items[0])
        x = int(items[1])
        y = int(items[2])
        self.entities.append(create_entity(id, x, y, items))
      # except:
      #   print(f"Error parsing line: {line}")

      except Exception as e:
        print(f"Error parsing line: {line}")
        print(f"Reason: {e}")
    for entity in area.entities:
      print(entity.components)

    
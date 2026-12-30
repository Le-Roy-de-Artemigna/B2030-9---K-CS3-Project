from components.entity import Entity
from components.sprite import Sprite
from components.physics import Body
from components.player import Player

entity_factories = [
    #0 - Makes a player
    lambda args: Entity(Player(), Sprite("Test.png"), Body(1, 16, 64, 64)),

    #1 - Makes a Aberwyn Levy with Chainmail Armor and Crossbow
    lambda args: Entity(Sprite("Aberwyn Levy with Chainmail Armor and Crossbow.png"), Body(1, 16, 64, 64))
]

def create_entity(id, x, y, data = None):
    factory = entity_factories[id]
    entity = factory(data)
    entity.x = x * 64
    entity.y = y * 64
    return entity

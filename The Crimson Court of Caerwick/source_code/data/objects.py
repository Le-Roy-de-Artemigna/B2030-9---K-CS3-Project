from components.entity import Entity
from components.sprite import Sprite
from components.physics import Body
from components.player import Player

entity_factories = [
    #0 - Makes a player
    lambda args: Entity(Player(), Sprite("Test.png"), Body(1, 16, 64, 64)),


    #1 - Makes an Aberwyn Levy with Chainmail Armor and Crossbow
    lambda args: Entity(Sprite("Aberwyn Levy with Chainmail Armor and Crossbow.png"), Body(1, 16, 64, 64))

    #2 - Makes the Weapon for the player
    lambda args: Entity(Weapon(), Sprite(weapon), Body(1, 16, 10, 10)),

    #3 - Makes the Shield for the player
    lambda args: Entity(Weapon(), Sprite(shield), Body(1, 16, 10, 10)),
]

def create_entity(id, x, y, data = None):
    factory = entity_factories[id]
    entity = factory(data)
    entity.x = x * 64
    entity.y = y * 64
    return entity

def create_entity(id, x, y, data = None):
    factory = entity_factories[id]
    item=factory(data)
    item.x = x * 64
    item.y = y * 64
    return item

from components.entity import Entity
from components.sprite import Sprite
from components.physics import Body
from components.player import Player

entity_factories = [
    #0 - Makes a player
    lambda args: Entity(Player(), Sprite("graphics/test_graphics/Test Player.png"), Body(24, 36, 32, 40)),

    #1 - Makes the Weapon for the player
    lambda args: Entity(Weapon(), Sprite(weapon), Body(1, 16, 10, 10)),

    #2 - Makes the Shield for the player
    lambda args: Entity(Weapon(), Sprite(shield), Body(1, 16, 10, 10)),

    #3 - Makes a Aberwyn Levy with Chainmail Armor and Crossbow
    lambda args: Entity(Sprite("graphics/characters/Aberwyn Levy with Chainmail Armor and Crossbow.png"), Body(24, 36, 32, 40))
    
]

def create_entity(id, x, y, data = None):
    factory = entity_factories[id]
    entity = factory(data)
    entity.x = x * 64
    entity.y = y * 64
    return entity
    
def create_item(id, x, y, player, data = None):
    factory = entity_factories[id]
    item = factory(data)
    item.x = x
    item.y = y
    sprite = item.entity.get(Sprite)
    playersprite = player.entity.get(Sprite)
    sprites.remove(oldsprite)
    if item.has(Weapon):
        sprites.insert(max(0,sprites.index(playersprite)-1),oldsprite)
    else:
        sprites.insert(sprites.index(playersprite)+1,oldsprite)
    return item

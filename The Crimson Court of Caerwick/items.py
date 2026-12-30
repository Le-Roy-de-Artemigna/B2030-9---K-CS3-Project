#Work in progress
#so far:
#item attributes: name, sprite, main_function
#all inherit from 
#food (include potions perchance)
#armor ()
#weapons

# The following code is super tentative but its just to give a framework of how the player holds the weapons

class Item:
  def __init__(self,equipt=False):
    

class Weapon(Item):
  def __init__(self,equipt,damage,special_attack):
    super().__init__(equipt)

  def do_special_attack(self,other):
    pass

class Shield(Item):
  def __init__(self,defense_buff):
    super().__init__(equipt)
    self.df_buff = defense_buff
    
class Armor(Item):
  def __init__(self,equipt,defense_buff, speed_debuff):
    super().__init__(equipt)
    self.df_buff = defense_buff
    self.sp_debuff = speed_debuff
  

# then theres def create item in the objects.py file

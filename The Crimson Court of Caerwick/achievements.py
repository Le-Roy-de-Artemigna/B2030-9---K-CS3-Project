import pygame

class Achievement:
  def __init__(self, title, condition, symbol):
    self.title = title
    self.condition = condition
    self.symbol = pygame.image.load(symbol)

#25 Achievements
#A Lannister Always Pays His Debts – Gain 2000 gold 
#And Now My Watch Begins – Join the City Watch
#Assassin's Creed – Join the Blue underground
#Balestrieri genovesi – Gain a crossbow
#By Dragon’s Fire – Gain a Flaming Broadsword/Claymore
#'Cam Ye by Atholl – Convince all northern allied houses to send reinforcements before the Siege of Caerwick
#Dragonsbane – Kill the dragon
#First Blood – Kill your first enemy
#Good Samaritan – Help a beggar in need without anything in return
#How Brave! – Assassinate Ser Hugh “the Brave” Sterling
#Humble Beginnings – Complete your first quest
#It's Dangerous to Go Alone! – Gain an Arming Sword
#Kingslayer – Backstab King Godfrey Caerwick 
#Men of Harlech – Win the fight at the Wolf’s Gate
#Object Oriented Paladin – Equip Chainmail Armor, an Arming Sword, and a Heater Shield
#Peasant's Revolt – Defeat an armored knight with a pitchfork
#Sworn by Oath – Become a King’s Guard
#Sugar Rush – Drink an Elixir of Swiftness
#Tavern Regular – Buy a drink at the tavern
#The End – Complete the game
#Tin Can – Gain a full suit of Steel Plate Armor 
#‘Tis But A Scratch – Survive a battle with less than 10 HP left
#Traitor’s Death – Kill Ser Richard Catesby
#The North Remembers – Recruit two soldiers to your faction 
#Winter – Pet a dog 

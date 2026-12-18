from utilities.utilities import clear

class Player:
    def __init__(self, name: str):
        self.name = name
        self.inventory = []
        self.is_alive = True

    def take_item(self, room):        
        clear()
        items_to_remove = []       
        for i in room.items:
            item = i
            
            if i == "torch":
                print("The torch slides free of the sconce, its flame cold against your palm, but the light is yours now. The dark at the edges of the room seems to lean back. You feel taller already.")
                room.lit_room()
                items_to_remove.append(i)
            elif i == "chest":
                if "key" not in self.inventory:
                    print("You run your hand over the chest's iron lock — bright, stubborn, sealed tight. Whatever is inside, you'll need a key. The dust around it says no one has tried in a very long time.")
                    continue
                else:
                    item = 'sword'
                    print("You slide the brass key into the lock and turn — a heavy CLACK echoes through the room. Inside, resting on rotted velvet, is a sword. You take it, lifting the hilt high; the blade is lighter than it looks, and holding it, you feel safe. Proud, even.")
                    items_to_remove.append(i)
            elif i == "key":
                print("You hold the torch flame to the thorny vines — they shrivel and curl away with a hiss, and the skeleton's grip crumbles to dust. You take the brass key, glinting dull gold in the firelight. Clever to bring fire. Lucky to find it still holding on.")
                items_to_remove.append(i)
            elif i == "lever":
                print("You take the iron lever, cold and strangely balanced in your grip. You seat it in the socket in the wall and heave; deep in the stone, something massive turns, and a door grinds open somewhere below. Whatever that was built for, you intend to be there when it matters. You feel determined.")
                items_to_remove.append(i)
            elif i == "shield":
                if "torch" not in self.inventory:
                    print("You reach for the glinting shape in the dark — and your hand closes on nothing. Whatever is holding that shield in place, you can't see it, and you're not grabbing at shadows. You'll need light first.")
                    continue
                else:
                    print("You take the shield, claw-scarred and still bright, its worn sigil drinking the torchlight. You slide it onto your arm and it fits as if it were forged for you. Strong. Valiant. The dungeon just got a lot smaller.")
                    items_to_remove.append(i)
            self.inventory.append(item)
        for i in items_to_remove:
            room.items.remove(i)
             

    def use_item(self, item: str):
        pass

    def show_inventory(self):
        clear()
        print("*"*20)
        print("Items in Inventory: ")
        for item in self.inventory:
            print(f"{item} ", end=' ')
        print('\n')        
        print("*"*20)

    def can_enter(self, needs):    
        items_needed = []
        for k, v in needs.items():
            if v == True and k not in self.inventory:
                items_needed.append(k)

        if items_needed == []:
            return True
        else:
            clear()
            print("You need: ", end='')
            for i in items_needed:
                print(f"{i} ", end='')
            print()
            return False

    def light_room(self, room):
        if room.is_lit == True:
              return True
        elif "torch" in self.inventory and room.is_lit == False:                                                                                                                  
                                            room.is_lit = True
                                            room.lit_room()
                                            return True



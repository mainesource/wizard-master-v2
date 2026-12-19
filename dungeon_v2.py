from myDungeon import Dungeon, Room
import player
from utilities.utilities import clear
import sys, time

def game_end(is_alive):
    if is_alive:        
        print('You Win')
        sys.exit()
    else:        
        print('You Died, Game Over!')
        sys.exit()
def main():
    clear()
    dungeon = Dungeon()
    name = input("Enter Your hero's name: ")
    hero = player.Player(name)
    current_room = dungeon.dungeon_room['ENTRANCE']

    while hero.is_alive:        
        print(current_room.name)
        print(current_room.description)
        
        command = input("Enter a command (walk/take/inv/q):")
        command = command.split()        

        if not command:
            clear()
            print("Command was empty.")
        elif command[0] == 'inv':
            clear()
            hero.show_inventory()
        elif command[0] == 'q' or command[0] == 'quit':
            sys.exit()
        elif command[0] == 'walk':
                if len(command) < 2:
                    clear()
                    print("Enter direction")
                    continue
                
                direction = command[1].lower().strip()                
                    
                if direction not in Room.directions:
                    clear()
                    print("Invalid direction.")
                    continue
                elif direction not in current_room.exits:
                    clear()
                    print("You cant go in that direction")                        
                    continue                
                
                room_to_enter = dungeon.dungeon_room[current_room.exits[direction]]
                if not hero.can_enter(room_to_enter.needs):
                    continue                    
                current_room = dungeon.dungeon_room[current_room.exits[direction]]
                hero.light_room(current_room)                   
                clear()

                if current_room.name == 'room_5':
                    clear()
                    print("The patched floor was never meant to hold your weight. With a crack like a gunshot the seams split open and the room drops away beneath you. You fall — longer than any room should allow — and the click... click... below stops. The dungeon keeps its secrets. Now, so do you.")
                    hero.is_alive = False
                    game_end(hero.is_alive)
                    
                if current_room.name == 'BOSS':
                    if current_room.dragon_defeated:
                        continue
                    elif "shield" not in hero.inventory and "sword" not in hero.inventory:
                        clear()
                        print("The dragon regards you — and you have nothing to offer it but yourself. Unarmed, unshielded, you stand your ground as the cavern temperature spikes. The first breath of fire is hotter than anything you have ever known. There is no pain after the first moment. There is only light, and then nothing.")
                        hero.is_alive = False
                        game_end(hero.is_alive)
                    elif "shield" not in hero.inventory and "sword" in hero.inventory:
                        clear()
                        print("You raise the sword and charge — the blade arcs true — and the dragon flows aside like smoke around a stone. Your strike bites empty air. The dragon answers with a wall of fire, and the sword grows suddenly too heavy to hold. As the heat takes you, one thought cuts through: the blade was lighter than it looked. It should have been heavier.")
                        hero.is_alive = False
                        game_end(hero.is_alive)
                    elif "shield" in hero.inventory and "sword" not in hero.inventory:
                        clear()
                        print("The dragon's fire comes — you raise the shield and it HOLDS! Flame slides off scarred metal and the worn sigil drinks it down, and for one blazing heartbeat you stand unburned. Then something massive strikes the shield from behind. Your arm goes numb; the shield spins away into the dark. Before you can turn, jaws the size of a door close around you.")
                        hero.is_alive = False
                        game_end(hero.is_alive)
                    elif "shield" in hero.inventory and "sword" in hero.inventory:
                        clear()                        
                        print("You meet the dragon's fire behind the shield and walk through it — then you are inside its reach, before those vast wings can fold around you. The sword finds the soft place beneath the jaw, and the dragon recoils from a wound no blade has ever dealt. It stares at you, ember eyes dimming, and then the colossal shape collapses in an avalanche of scale and gold. The cavern falls silent. Mountains of treasure shift around you as one truth settles: the dungeon has met its match.")
                        current_room.solved_room()
                        current_room.dragon_defeated = True
                        
                if current_room.name == 'EXIT':
                    print(current_room.description)
                    time.sleep(2)
                    game_end(hero.is_alive)
                    
        elif command[0] == 'take':            
            if current_room.items == []:
                clear()
                print("Theres nothing to take.")
            elif current_room.items:                
                hero.take_item(current_room)                
        else:
            clear()
            print(f"\"{command[0]}\" is not valid command.")                             

if __name__ == '__main__':
    main()     


    
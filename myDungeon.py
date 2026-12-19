import rooms_data

class Dungeon:
    def __init__(self): 
        self.dungeon_room = {}      
        for k, v in rooms_data.ROOM.items():    
            self.dungeon_room[k] = Room(v['name'], v['description'], v['lit_description'], v['solved_description'], v['needs'], v['items'], v['exits'], v['is_lit'])
        self.dungeon_room['BOSS'].dragon_defeated = False

class Room:
    directions = ['n','s','e','w']
    def __init__(self, name:str, des: str, lit_des: str, solved_des, needs:dict[str,bool], items:list[str], exits:dict[str,str], lit:bool):
        self.name = name
        self.description = des
        self.lit_description = lit_des
        self.solved_description = solved_des
        self.needs = dict(needs)
        self.items = list(items)
        self.exits = dict(exits)
        self.is_lit = lit

    def lit_room(self):
        self.description = self.lit_description

    def solved_room(self):
        self.description = self.solved_description

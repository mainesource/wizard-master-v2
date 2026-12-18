import rooms_data

class Dungeon:
    def __init__(self): 
        self.dungeon_room = {}      
        for k, v in rooms_data.ROOM.items():    
            self.dungeon_room[k] = Room(v['name'], v['description'], v['lit_description'], v['needs'], v['items'], v['exits'], v['is_lit'])


class Room:
    directions = ['n','s','e','w']
    def __init__(self, name:str, des: str, lit_des: str, needs:dict[str,bool], items:list[str], exits:dict[str,str], lit:bool):
        self.name = name
        self.description = des
        self.lit_description = lit_des
        self.needs = dict(needs)
        self.items = list(items)
        self.exits = dict(exits)
        self.is_lit = lit

    def lit_room(self):
        self.description = self.lit_description

ROOM = {
    'ENTRANCE': {
        "name": "ENTRANCE",
        "description": "The mouth of the dungeon yawns open before you, cold air rising from the dark. Faded carvings above the threshold warn: 'Only the well-equipped may pass.' Stairs lead down into the black.",
        "lit_description": "The mouth of the dungeon yawns open before you, cold air rising from the dark. Faded carvings above the threshold warn: 'Only the well-equipped may pass.' Stairs lead down into the black.",
        "solved_description": "The mouth of the dungeon yawns open before you, cold air rising from the dark. Faded carvings above the threshold warn: 'Only the well-equipped may pass.' Stairs lead down into the black.",
        "exits": {
            "n": "room_8"
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False,
        },
        "items": [],
        "is_lit": True,
    },
    'room_1': {
        "name": "room_1",
        "description": "A narrow corridor stretches north and south. Something long and low has scored deep gouges into the stone walls, but you can't make them out in the dark. A door opens to the east.",
        "lit_description": "Torchlight crawls along the walls of the narrow corridor, and the gouges snap into focus: claw marks, four parallel rakes scored deep by something with far too many fingers. Beneath them, faded warnings in an old language have been scratched over and over, as if the last adventurer hoped someone would read them. A door opens to the east.",
        "solved_description": "Torchlight crawls along the walls of the narrow corridor, and the gouges snap into focus: claw marks, four parallel rakes scored deep by something with far too many fingers. Beneath them, faded warnings in an old language have been scratched over and over, as if the last adventurer hoped someone would read them. A door opens to the east.",
        "exits": {
            "e": "room_2",
            "s": "room_4",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": [],
        "is_lit": False,
    },
    'room_2': {
        "name": "room_2",
        "description": "The air grows hot here. A massive door looms in the darkness to the north, radiating heat from beyond. Scorch marks ring the floor in front of it. Doors open to the east, west, and south.",
        "lit_description": "The air shimmers with heat. A massive iron-bound door looms to the north, studded with runes that glow faint orange along their edges — cold to the touch, yet humming with fire from beyond. The scorch marks on the floor form a nearly perfect circle, as if something was kept in here. Or kept out. Doors open to the east, west, and south.",
        "solved_description": "The air shimmers with heat. A massive iron-bound door looms to the north, studded with runes that glow faint orange along their edges — cold to the touch, yet humming with fire from beyond. The scorch marks on the floor form a nearly perfect circle, as if something was kept in here. Or kept out. Doors open to the east, west, and south.",
        "exits": {
            "n": "BOSS",
            "e": "room_3",
            "s": "room_5",
            "w": "room_1",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": [],
        "is_lit": False,
    },
    'room_3': {
        "name": "room_3",
        "description": "Dust coats every surface here, thick and undisturbed — except one smooth patch near the north wall, where a shape sits that your eyes can't quite resolve. Doors lead west and south.",
        "lit_description": "Dust coats every surface here except one: a wooden chest sits against the north wall, its iron bands and lock bright and untouched by rot, gleaming where the torchlight catches them. Someone went to great trouble to keep whatever is inside sealed.",
        "solved_description": "Dust coats every surface here except one: the wooden chest sits against the north wall with its lid flung open, iron bands splayed, the rotted velvet lining empty at last. Someone went to great trouble to keep whatever was inside sealed. Whatever it was, it is gone now — and so are you, if you're smart.",
        "exits": {
            "w": "room_2",
            "s": "room_6",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": ['chest'],
        "is_lit": False,
    },
    'room_4': {
        "name": "room_4",
        "description": "The room is dim — you can barely make out the doors to the north, east, and south. Shapes loom in the shadows, too large to be furniture, and one of them catches a glint of metal that has no business shining in a place like this.",
        "lit_description": "Torchlight floods the room and the shadows retreat — the looming shapes are just rubble and a broken statue. But against the west wall, propped as if set down in haste, is a shield: its face scarred by claws, yet the metal still bright, and a worn sigil at its center seems to drink the light.",
        "solved_description": "Torchlight floods the room and the shadows retreat — the looming shapes are just rubble and a broken statue. Against the west wall, where the shield was propped as if set down in haste, there is only a clean arc in the dust: an outline of where it stood, and nothing else.",
        "exits": {
            "n": "room_1",
            "e": "room_5",
            "s": "room_7",
        },
        "needs": {
            "torch": False,
            "lever": True,
            "key": False
        },
        "items": ['shield'],
        "is_lit": False,
    },
    'room_5': {
        "name": "room_5",
        "description": "Something is wrong with this room, though you can't say what. The floor feels different underfoot — patched, uneven. A faint click... click... echoes from beneath your feet. Doors lead north, east, west, and south.",
        "lit_description": "Torchlight shows why the floor feels wrong: it has been replaced, plank by plank, with newer stone that doesn't quite match. Thin seams criss-cross the entire floor in a pattern too regular to be natural, and at the center, that faint click... click... echoes from beneath your feet — something down there is still winding. Doors lead north, east, west, and south.",
        "solved_description": "Torchlight shows why the floor feels wrong: it has been replaced, plank by plank, with newer stone that doesn't quite match. Thin seams criss-cross the entire floor in a pattern too regular to be natural, and at the center, that faint click... click... echoes from beneath your feet — something down there is still winding. Doors lead north, east, west, and south.",
        "exits": {
            "n": "room_2",
            "e": "room_6",
            "w": "room_4",
            "s": "room_8",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": [],
        "is_lit": False,
    },
    'room_6': {
        "name": "room_6",
        "description": "The smell hits you before your eyes adjust — something has been dead here a long time. A pale shape lies against the east wall, wrapped in something that looks like thorny vines. Doors lead north, west, and south.",
        "lit_description": "Torchlight falls on the east wall and the details snap into focus: a skeleton slumps there, its bony hand wrapped tight in thorny vines — and clutched within them, glinting dull gold, a brass key.",
        "solved_description": "Torchlight falls on the east wall: a skeleton slumps there, its bony hand wrapped in withered, burned vines that crumble at a touch. The fingers are curled around nothing now — where the brass key once glinted dull gold, there is only old dust.",
        "exits": {
            "n": "room_3",
            "w": "room_5",
            "s": "room_9",
        },
        "needs": {
            "torch": True,
            "lever": False,
            "key": False
        },
        "items": ['key'],
        "is_lit": False,
    },
    'room_7': {
        "name": "room_7",
        "description": "Cobwebs hang thick in this forgotten corner, undisturbed for years. Something metallic rests against the south-west wall, catching what little light there is — but you can't tell what. Doors lead north and east.",
        "lit_description": "Torchlight cuts through the cobwebs and settles on the south-west wall: an iron lever rests there, its metal strangely free of rust — as if it were placed here on purpose, not dropped. Whatever it controls, someone wanted it findable.",
        "solved_description": "Torchlight cuts through the cobwebs and settles on the south-west wall: where the iron lever rested, only a bare socket remains, its edges bright where the metal was wrenched free. Whatever it controlled, its work is done. Someone wanted this findable — and now it has been found, and carried away.",
        "exits": {
            "n": "room_4",
            "e": "room_8",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": ['lever'],
        "is_lit": False,
    },
    'room_8': {
        "name": "room_8",
        "description": "A cold draft moves through this chamber, carrying the smell of smoke. Two sconces are mounted on the wall; one of them gives off a faint, cold gleam. Four doors open from this chamber: north, east, west, and south.",
        "lit_description": "Torchlight answers torchlight. Two sconces are mounted on the wall; one still burns, though its flame is cold and gives no warmth — and it looks easy enough to pull free. Four doors open from this chamber: north, east, west, and south.",
        "solved_description": "A cold draft moves through this chamber, carrying the smell of smoke. Two sconces are mounted on the wall; both are dark now, the one that once burned standing cold and empty. Four doors open from this chamber: north, east, west, and south.",
        "exits": {
            "n": "room_5",
            "e": "room_9",
            "w": "room_7",
            "s": "ENTRANCE",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False
        },
        "items": ['torch'],
        "is_lit": False,
    },
    'room_9': {
        "name": "room_9",
        "description": "Four damp walls and the sound of dripping water somewhere in the dark. The floor is uneven beneath your feet, and the air tastes of rust. Doors lead north and west.",
        "lit_description": "Torchlight shows the room for what it is: four damp walls, a shallow pool collecting in the corner, and the sound of dripping water somewhere in the dark. Something heavy was dragged across the floor toward the north door — the marks are old, but they haven't been scrubbed away. Doors lead north and west.",
        "solved_description": "Torchlight shows the room for what it is: four damp walls, a shallow pool collecting in the corner, and the sound of dripping water somewhere in the dark. Something heavy was dragged across the floor toward the north door — the marks are old, but they haven't been scrubbed away. Doors lead north and west.",
        "exits": {
            "n": "room_6",
            "w": "room_8",
        },
        "needs": {
            "torch": True,
            "lever": False,
            "key": False,
        },
        "items": [],
        "is_lit": False,
    },
    'BOSS': {
        "name": "BOSS",
        "description": "A vast cavern opens before you, its ceiling lost in smoke. Mountains of gold and broken armor fill one corner, and the bones of braver adventurers than you litter the rest. A colossal shape stirs in the darkness, two embers of fire opening where eyes should be. The dragon regards you.",
        "lit_description": "A vast cavern opens before you, its ceiling lost in smoke. Mountains of gold and broken armor fill one corner, and the bones of braver adventurers than you litter the rest. A colossal shape stirs in the darkness, two embers of fire opening where eyes should be. The dragon regards you.",
        "solved_description": "The cavern is silent. The colossal shape lies still among the mountains of gold and broken armor, ember eyes dark, great wings folded as if sleeping through the end of the world. The bones of braver adventurers than you litter the rest. You have taken all you can carry; the gold that remains belongs to the dragon's memory now.",
        "exits": {
            "e": "EXIT",
            "s": "room_2",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": True,
        },
        "items": ["treasure"],
        "is_lit": True,
    },
    'EXIT': {
        "name": "EXIT",
        "description": "Cool night air washes over you. Behind you, the dragon's cavern lies silent; ahead, a worn path leads up out of the mountain and toward home.",
        "lit_description": "Cool night air washes over you. Behind you, the dragon's cavern lies silent; ahead, a worn path leads up out of the mountain and toward home.",
        "solved_description": "Cool night air washes over you. Behind you, the dragon's cavern lies silent; ahead, a worn path leads up out of the mountain and toward home.",
        "exits": {
            "w": "BOSS",
        },
        "needs": {
            "torch": False,
            "lever": False,
            "key": False,
        },
        "items": [],
        "is_lit": True,
    },
}
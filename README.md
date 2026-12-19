# Wizard Master v2

A Zork-style text dungeon crawler in Python. Explore a 3x3 grid of rooms
plus an entrance hall, a dragon's lair, and an escape route — gather
gear, solve chained puzzles, and try to survive the dungeon.

The dungeon is data-driven: every room, exit, item, lighting state, and
even the post-puzzle descriptions live in a plain dictionary in
`rooms_data.py`, and the game logic builds the world from that data.
Rooms react to being looted — descriptions change once you've taken what
was there. `rooms.json` is a generated copy of the same data (see
[SPEC.md](SPEC.md) for the plan to load from swappable sources).

## Requirements

Python 3.10+ (no third-party dependencies).

## Running

```bash
python3 dungeon_v2.py
```

## Commands

- `walk n|s|e|w` — move through an exit. Some doors are locked; some rooms are pitch dark.
- `take` — pick up an item in the current room. Some items need other items first.
- `inv` — show your inventory.
- `q` — quit.

## Hints (mild spoilers)

- A light source opens dark rooms — and dark rooms hide items.
- The escape route is guarded. Bring the right gear to face what waits there.
- Trust no floor beneath your feet.

## Project structure

- `dungeon_v2.py` — game loop: room descriptions, traps, boss encounter
- `myDungeon.py` — `Dungeon` and `Room` classes that build the map from data
- `player.py` — `Player`: inventory, item-taking rules, entry and lighting checks
- `rooms_data.py` — the dungeon itself as data (12 rooms, items, exits, lighting, solved descriptions)
- `rooms.json` — generated JSON copy of the room data (regenerate after editing `rooms_data.py`)
- `utilities/utilities.py` — console helpers (screen clear)
- `src/wizard_master_v2/` — uv scaffold package stub
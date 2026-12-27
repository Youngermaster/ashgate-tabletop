# Ashgate: a ruined gothic city for tabletop figures

Printable scenery and figures at 28 to 32 mm scale: broken cathedral walls, a black gate that came up through the paving, small cover, three small armies with their vehicles, and three monsters.
The first board fills 60 x 40 cm.
By [Youngermaster](https://github.com/Youngermaster) (Juan Manuel Young Hoyos).

![The first board](pictures/board.jpg)

**Status: designed and sliced. Nobody has printed it yet.** The pictures are renders.

- **Made to print without supports**, the figures too. The upper floors print flat and lie on ledges, held by magnets.
- **Every piece fits a 220 x 220 mm bed** (made for a Creality Ender-3 V3 KE).
- **About 19 hours and 590 g** for all the scenery with a 0.6 mm nozzle, or 34 hours with 0.4 mm.
- **An original world.** It fits grim science fiction and fantasy figures alike, and copies nobody's setting.

## The world

Ashgate was a cathedral city. One night the paving of its great square lifted, and something black and older than the city came up through it. The gate opened. Now
everyone who is left fights over the ruins: those who built the city, those who came to loot it, and those who were buried under it.

So there are two materials on the table, and that is the whole style: **pale, broken stone** for the city, and **smooth black shapes with one glowing colour** for what is underneath.

## The figures

![All fifteen figures](pictures/figures.jpg)

Fifteen original figures, each one a single piece with its own base and magnet pocket. The vehicles need no base.

| Side | Figures |
| --- | --- |
| **The Buried**, who came up with the gate | Sleeper with a key, Sleeper with a lantern (32 mm), the Doorward (40 mm), the Locksmith (60 mm) |
| **The Oathbound**, the last watch of the cathedral | Watchman, Lamplighter (32 mm), the Bellringer (40 mm), the Pilgrim Engine (39 x 90 mm) |
| **The Scrapkin**, mushrooms from the cellars | Sack carrier, Pot head (32 mm), the Kettle (40 mm), the Scrap hauler (42 x 79 mm) |
| **What belongs to nobody** | Gargoyle (40 mm), Cellar worm, Wallwalker (60 mm) |

[The armies](docs/armies.md) tells who they are, and lists figures by other makers that fit beside them.

## The pieces

![The gate](pictures/gate.jpg)
![Corner ruins with removable floors](pictures/ruins.jpg)
![The cathedral front](pictures/cathedral.jpg)
![Small cover](pictures/cover.jpg)
![Bases](pictures/bases.jpg)

| Piece | Size (mm) | On the table |
| --- | --- | --- |
| The Gate, and its veil | 182 x 94 x 134 | The centrepiece. A 32 mm base fits in its doorway |
| Corner ruin A and floor | 142 x 120 x 127 | Two levels, a doorway, and room inside for 40 mm bases |
| Corner ruin B and floor | 112 x 99 x 102 | The smaller, opposite hand |
| Cathedral front | 183 x 52 x 135 | Blocks the view across the middle |
| Barricades A and B, fallen column | about 95 to 105 long, up to 38 high | Cover for three or four figures |
| Rubble, crater, supplies, fallen bell | 57 to 83 wide | Small cover and objectives |
| Shards, shrine lamps | up to 61 high | Markers, and good things to paint |
| Bases: 32 mm (4 kinds), 40 mm (2), 60 mm (2) | 4.6 high | For other figures: city paving, or paving broken open over the machine |

Single pieces are in [`pieces/`](pieces/) as 3MF files. For an STL, open one in OrcaSlicer, right-click it and choose Export.

## Print

Ready plates are in [`plates/`](plates/), for each nozzle. They set walls, infill and layer height, so you only choose printer and filament.

**Scenery**

| Plate | 0.6 mm nozzle | 0.4 mm nozzle | Filament |
| --- | --- | --- | --- |
| `01_corner_ruin_a` | 4 h 17 | 7 h 57 | 131 g |
| `02_corner_ruin_b`, with 2 lamps and the shards | 4 h 06 | 7 h 28 | 121 g |
| `03_cathedral_front`, with barricades and supplies | 4 h 48 | 8 h 49 | 147 g |
| `04_the_gate` | 3 h 20 | 5 h 54 | 119 g |
| `05_veil`, in a clear or bright filament | 10 min | 16 min | 6 g |
| `06_small_cover` | 2 h 13 | 4 h 09 | 67 g |
| **All scenery** | **18 h 54** | **34 h 33** | **591 g** |

**Figures**

| Plate | 0.4 mm nozzle | 0.2 mm nozzle | Filament |
| --- | --- | --- | --- |
| `10_the_buried`: 4 Sleepers, Doorward, Locksmith | 8 h 09 | 25 h 15 | 63 g |
| `11_the_oathbound`: 2 Watchmen, 2 Lamplighters, Bellringer | 5 h 04 | 14 h 46 | 40 g |
| `12_the_scrapkin`: 4 small ones and the Kettle | 4 h 10 | 12 h 19 | 35 g |
| `13_monsters` | 7 h 36 | 22 h 37 | 68 g |
| `14_pilgrim_engine` | 3 h 31 | | 36 g |
| `15_scrap_hauler` | 1 h 49 | | 22 g |
| **All figures** | **30 h 19** | | **264 g** |

One Watchman alone takes 1 h 12 with 0.4 mm, or 2 h 50 with 0.2 mm.

**Magnet test, bases for other figures**

| Plate | 0.4 mm nozzle | Filament |
| --- | --- | --- |
| `00_magnet_gauge` | 9 min | 3 g |
| `07_bases_32mm_x12` | 2 h 53 | 31 g |
| `08_bases_40mm_x6_60mm_x2` | 3 h 37 | 41 g |
| `09_magnet_feet_32_x8_40_x8` | 2 h 25 | 41 g |

- **Scenery:** 0.6 mm nozzle, 0.3 mm layers, 2 walls, 10 % infill. Use 0.4 mm with 0.2 mm layers for a finer finish.
- **Figures:** start with the 0.4 mm nozzle and 0.12 mm layers. Use 0.2 mm with 0.08 mm layers for the ones you care about most, one at a time: a full plate runs for a day, and one that comes loose can spoil the rest.
- **Supports:** leave them off. The undersides slope or rest on something, but small ones, such as a bell rim or a chin, may look a little rough. If something sags on your printer, slow down and add fan before you add supports.
- **Filament:** PLA for the figures: it holds small details better and strings less. PLA or PETG for scenery. Prime both.
- **Start with `00_magnet_gauge`, then one small figure from [`pieces/`](pieces/), then plate 06.**

Times are estimates from PrusaSlicer with speeds close to OrcaSlicer's. The window bars, lamps, staffs and the Locksmith's legs are the thinnest parts: take the plates off a cold bed, and hold the pieces by their base.

## Magnets

Everything uses **5 x 2.8 mm round magnets**. A pack of 60 is enough:

| Where | Magnets |
| --- | --- |
| Two floors: 3 points each, one magnet in the floor and one in the ruin | 12 |
| The figures on plates 10 to 13: one each, two in the 60 mm ones | 22 |
| **Scenery and figures** | **34** |
| Plates 07 and 08, bases for other figures: one each, two in the 60 mm ones | 22 |
| **With those** | **56** |

Each magnet foot takes one more. The floors also have two printed pegs each, which put them in the right place.

1. **Print `00_magnet_gauge` first.** Its five holes are 5.1 to 5.5 mm wide, marked with one to five notches. A magnet should drop into the third with no force, and sit just below the surface. If it doesn't, change `MAG_D` or `MAG_H` in `source/stone.py`, or clean the holes with a 5 mm drill bit turned by hand.
2. **Mark one side of the whole stack with a pen**, so that every marked side points the same way.
3. Glue the magnets into the ruin's ledges and column with the mark up. Then glue the ones in the floor with the mark **into the hole**, so the two sides attract.
4. In figures and bases, all marks point down. Then they hold on a steel tray for storage and transport.

A **magnet foot** is for a figure by another maker that already has its own base: glue it underneath.

> **Keep loose magnets away from small children and pets.** Swallowing more than one is an emergency: call a doctor at once.

## Set it up

![Layout](pictures/layout.jpg)

This is one layout. All the pieces are loose, so move them around: keep 60 mm lanes free for the big figures, and leave no straight view from one short side to the other.

## The armies

[The armies](docs/armies.md) has the story of each side, a first battle, and a list of figures by other makers that fit this world, with links and licences. Their files are not in this repository.
[The painting guide](docs/painting.md) has one simple recipe for everything, so that it all looks like one place.

## Folders

| Folder | What is in it |
| --- | --- |
| [`plates/`](plates/) | Ready to slice, for 0.2, 0.4 and 0.6 mm nozzles |
| [`pieces/`](pieces/) | Every piece on its own |
| [`docs/`](docs/) | The armies and the painting guide |
| [`source/`](source/) | The scripts that sculpt the pieces |

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for everything in this repository. Designed with AI help (Claude). The figures it links to belong to their makers and have their own licences.

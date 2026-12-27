# Ashgate: a ruined gothic city for tabletop figures

Printable scenery for 28 to 32 mm figures: broken cathedral walls, a black gate that came up through the paving, small cover, and matching bases with magnet pockets.
The first board fills 60 x 40 cm.
By [Youngermaster](https://github.com/Youngermaster) (Juan Manuel Young Hoyos).

![The first board](pictures/board.jpg)

**Status: designed and sliced. Nobody has printed it yet.** The pictures are renders, and the plain pawns only show the size of 32, 40 and 60 mm bases.

- **No supports.** The upper floors print flat and lie on ledges, held by magnets.
- **Every piece fits a 220 x 220 mm bed** (made for a Creality Ender-3 V3 KE).
- **About 19 hours and 590 g** for all the scenery with a 0.6 mm nozzle, or 34 hours with 0.4 mm.
- **An original world.** It fits grim science fiction and fantasy figures alike, and copies nobody's setting.

## The world

Ashgate was a cathedral city. One night the paving of its great square lifted, and something black and older than the city came up through it. The gate opened. Now
everyone who is left fights over the ruins: those who built the city, those who came to loot it, and those who were buried under it.

So there are two materials on the table, and that is the whole style: **pale, broken stone** for the city, and **smooth black shapes with one glowing colour** for what is underneath.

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
| Bases: 32 mm (4 kinds), 40 mm (2), 60 mm (2) | | City paving, or paving broken open over the machine |

Single pieces are in [`pieces/`](pieces/) as 3MF files. For an STL, open one in OrcaSlicer, right-click it and choose Export.

## Print

Ready plates are in [`plates/`](plates/), for each nozzle. They set walls, infill and layer height, so you only choose printer and filament.

| Plate | 0.6 mm nozzle | 0.4 mm nozzle | Filament |
| --- | --- | --- | --- |
| `01_corner_ruin_a` | 4 h 13 | 7 h 48 | 129 g |
| `02_corner_ruin_b`, with 2 lamps and the shards | 4 h 03 | 7 h 22 | 119 g |
| `03_cathedral_front`, with barricades and supplies | 4 h 48 | 8 h 49 | 147 g |
| `04_the_gate` | 3 h 20 | 5 h 54 | 119 g |
| `05_veil`, in a clear or bright filament | 10 min | 16 min | 6 g |
| `06_small_cover` | 2 h 13 | 4 h 09 | 67 g |
| **All scenery** | **18 h 47** | **34 h 18** | **590 g** |
| `07_bases_32mm_x12` | | 2 h 34 | 27 g |
| `08_bases_40mm_x6_60mm_x2` | | 3 h 15 | 37 g |
| `09_magnet_feet_32_x8_40_x8` | | 1 h 58 | 35 g |

- **Scenery:** 0.6 mm nozzle, 0.3 mm layers, 2 walls, 10 % infill. Use 0.4 mm with 0.2 mm layers for a finer finish.
- **Bases:** 0.4 mm nozzle, 0.12 mm layers, so the magnets fit.
- **Figures:** 0.2 mm nozzle, 0.06 to 0.1 mm layers. See [the armies](docs/armies.md).
- **Filament:** PLA or PETG. PLA is easier to paint and to sand. Prime both.
- **Start with plate 06.** It is short and shows how your printer does the stone.

Times are estimates from PrusaSlicer at 12 mm³/s, with speeds close to OrcaSlicer's. The window bars and the lamps are the thinnest parts: take the plates off a cold bed, and hold the ruins by their base.

## Magnets

Everything uses **4 x 2 mm round magnets**. A pack of 100 is enough for this set:

| Where | Magnets |
| --- | --- |
| Two floors, 5 points each, one magnet in the floor and one in the ruin | 20 |
| 12 bases of 32 mm, 1 each | 12 |
| 6 bases of 40 mm, 2 each | 12 |
| 2 bases of 60 mm, 3 each | 6 |
| Magnet feet: 8 of 32 mm with 1, 8 of 40 mm with 2 | 24 |
| **Total** | **74** |

1. Try a magnet in one pocket first. It should drop in with no force; if it doesn't, clean the hole with a 4 mm drill bit turned by hand.
2. **Mark one side of the whole stack with a pen**, so that every marked side points the same way.
3. Glue the magnets into the ruin's ledges and column with the mark up. Then glue the ones in the floor with the mark **into the hole**, so the two sides attract.
4. In bases, all marks point down. Then the figures hold on a steel tray for storage and transport.

A **magnet foot** is for a figure that already has its own base: glue it underneath.

> **Keep loose magnets away from small children and pets.** Swallowing more than one is an emergency: call a doctor at once.

## Set it up

![Layout](pictures/layout.jpg)

This is one layout. All the pieces are loose, so move them around: keep 60 mm lanes free for the big figures, and leave no straight view from one short side to the other.

## The armies

This repository has scenery and bases only. [The armies](docs/armies.md) lists figures by other makers that fit this world, with links, licences and what to print them with.
[The painting guide](docs/painting.md) has one simple recipe for everything, so that it all looks like one place.

## Folders

| Folder | What is in it |
| --- | --- |
| [`plates/`](plates/) | Ready to slice, for 0.4 and 0.6 mm nozzles |
| [`pieces/`](pieces/) | Every piece on its own |
| [`docs/`](docs/) | The armies and the painting guide |
| [`source/`](source/) | The scripts that sculpt the pieces |

## Licence

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for everything in this repository. Designed with AI help (Claude). The figures it links to belong to their makers and have their own licences.

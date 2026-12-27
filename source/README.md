# How the pieces are made

Every piece is sculpted by a short Python script as a distance field and turned into one watertight mesh.

```sh
pip install numpy scipy scikit-image trimesh manifold3d shapely fast-simplification pyvista pillow
mkdir -p gen out pic && cp *.py gen/ && cp slicer/*.ini .
python3 gen/muster.py                                            # all fifteen figures; add names to build only some
python3 gen/build.py ruins.ruin_a ruins.floor_a relics.gate      # module.piece, writes out/*.stl
python3 gen/plates.py pieces                                     # writes pieces/
python3 gen/plates.py 0.6 01 02                                  # writes plates for a nozzle and slices them (needs prusa-slicer)
python3 gen/board.py                                             # checks fits and the layout of the board
python3 gen/pictures.py                                          # draws the pictures
```

| File | What it has |
| --- | --- |
| `stone.py` | The kit: broken masonry, pointed windows, paving, rubble, columns, crates, magnet pockets, and a check for overhangs |
| `ruins.py` | Corner ruins, their floors, the cathedral front |
| `relics.py` | The gate, its veil, the shards |
| `cover.py` | Barricades, column, rubble, supplies, crater, bell, lamp |
| `body.py` | The figure kit: limbs, plates, cloth, engraving, poses, and a check for anything that starts in mid-air |
| `buried.py`, `oath.py`, `scrap.py`, `wild.py` | The figures of each side, and the monsters |
| `bases.py` | Bases, magnet feet and the magnet gauge. `mk(diameter, seed, "pave" or "tomb", magnets, triangles)` makes a new one |

Change a `seed` to get a new piece in the same style. `MAG_D` and `MAG_H` in `stone.py` set the magnet pockets.

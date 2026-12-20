# pixel-programming

Software rasterization from scratch in plain Python: pixels live in a 2D list
and are written out as a binary PPM (P6) image.

## Layout

```
main.py           Voronoi renderer (random seeds, nearest-seed coloring)
output/           Rendered images (.ppm source + .png copies)
requirements.txt  Python deps for the venv
env/              Local virtualenv (not tracked)
```

## Run

```bash
source env/bin/activate
python main.py      # writes output/seed.ppm
```

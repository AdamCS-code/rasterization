import os
import random

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")

WIDTH = 800
HEIGHT = 600

SEED_RADIUS = 5
SEED_COUNT = 10
SEED_POINT = []

BACKGROUND_COLOR = 0xFFFFFF
COLOR_RED = 0xFF0000
COLOR_GREEN = 0x00FF00
COLOR_BLUE = 0x0000FF
COLOR_BLACK = 0x000000

SEED_COLOR = [
    0xFF0000, # Red
    0x00FF00, # Green
    0x0000FF, # Blue
    0xFFFF00, # Yellow
    0x00FFFF, # Cyan
    0xFF00FF, # Magenta
    0xFFA500, # Orange
    0x800080, # Purple
    0x008080, # Teal
    0x32CD32  # Lime Green
]

IMAGE = [[0 for _ in range(WIDTH)] for _ in range(HEIGHT)]

def fill(color: int):
  for row in range(HEIGHT):
    for col in range(WIDTH):
      IMAGE[row][col] = color 


def save(image_path):
  if not image_path:
    raise ValueError("image_path cannot be empty")

  with open(image_path, "wb") as f:
    f.write(bytearray(f"P6\n{WIDTH} {HEIGHT}\n255\n", 'ascii'))
    for y in range(HEIGHT):
      for x in range(WIDTH):
        pixel = IMAGE[y][x]
        # pixel = 0xAARRGGBB; AA=00 RR=00 GG=00 BB=FF
        pixel_bytes = [
          (pixel >> 16) & 0xFF,
          (pixel >> 8)  & 0xFF,
          (pixel)       & 0xFF
        ]
        f.write(bytes(pixel_bytes))

def draw_seed(x0, y0, radius, color):
  x1 = x0 - radius
  y1 = y0 - radius
  x2 = x0 + radius
  y2 = y0 + radius

  r_squared = radius * radius

  for y in range(y1, y2):
    for x in range(x1, x2):
      if dist_sq(x,y,x0,y0) <= r_squared:
        IMAGE[y][x] = color

def generate_random_seed_point():
  x = random.randint(0,WIDTH-1)
  y = random.randint(0,HEIGHT-1)

  if x + SEED_RADIUS >= WIDTH:
    x = x - (x + SEED_RADIUS - WIDTH)
  elif x - SEED_RADIUS  < 0:
    x = x + (SEED_RADIUS - x)

  if y + SEED_RADIUS >= HEIGHT:
    y = y - (y + SEED_RADIUS - HEIGHT)
  elif y - SEED_RADIUS < 0:
    y = y +  (SEED_RADIUS - y)

  SEED_POINT.append((x,y))

def generate_seed():
  for _ in range(SEED_COUNT):
    generate_random_seed_point()

def fill_seed(color):
  for point in SEED_POINT:
    draw_seed(point[0], point[1], SEED_RADIUS, color)

def dist_sq(x0,y0,x1,y1):
  dx = x0 - x1
  dy = y0 - y1
  return dx * dx + dy * dy

def render_voronoi():
  for y in range(HEIGHT):
    for x in range(WIDTH):
      p = 0
      for i in range(1, SEED_COUNT):
        if dist_sq(x, y, SEED_POINT[i][0], SEED_POINT[i][1]) < dist_sq(x,y,SEED_POINT[p][0], SEED_POINT[p][1]):
          p = i
      IMAGE[y][x] = SEED_COLOR[p]

if __name__ == "__main__":
  fill(BACKGROUND_COLOR)
  generate_seed()
  render_voronoi()
  fill_seed(COLOR_BLACK)
  os.makedirs(OUTPUT_DIR, exist_ok=True)
  save(os.path.join(OUTPUT_DIR, 'seed.ppm'))

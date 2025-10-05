import pygame, os
# board and visual settings for Caça ao Tesouro (4x4)
TILESIZE = 96
ROWS = 4
COLS = 4
WIDTH = TILESIZE * COLS
HEIGHT = TILESIZE * ROWS + 80  # extra space for scores
FPS = 60
TITLE = "Caça ao Tesouro"
BGCOLOUR = (40, 40, 40)

base_folder = os.path.dirname(__file__)
assets_folder = os.path.join(base_folder, "assets")

# load images (scaled to TILESIZE)
def load(name):
    return pygame.transform.scale(pygame.image.load(os.path.join(assets_folder, name)), (TILESIZE, TILESIZE))

TileHidden = "TileHidden.png"
TileTreasure = "TileTreasure.png"
TileHole = "TileHole.png"
TileEmpty = "TileEmpty.png"
tile_numbers = [f"Tile{i}.png" for i in range(1,5)]

# Preload surfaces when pygame is initialized in main
tile_hidden = None
tile_treasure = None
tile_hole = None
tile_empty = None
tile_number_surfaces = []

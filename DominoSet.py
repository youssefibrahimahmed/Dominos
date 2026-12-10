import random
from tile_class import Tile
class DominoSet:
    def __init__(self):
        self.tiles = []
    def generate_tiles(self):
        self.tiles = []
        for i in range(7):
            for j in range(i, 7):
                tile = Tile(i, j)
                self.tiles.append(tile)


    def shuffle_tiles(self):
        random.shuffle(self.tiles)


    def deal_tiles(self):
        human_hand = self.tiles[:7]
        computer_hand = self.tiles[7:14]

        self.tiles = self.tiles[14:]
        return human_hand , computer_hand



    
    def get_remaining_tiles(self):
        return self.tiles
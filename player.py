from tile import Tile
class Player:

    def __init__(self, name):
        self.name = name
        self.hand = []

    def add_tile(self, tile):
        self.hand.append(tile)

    def remove_tile(self, tile):
        if tile in self.hand:
            self.hand.remove(tile)

    def has_tiles(self):
        return len(self.hand) > 0

    def get_hand(self):
        return self.hand

    def has_valid_move(self, left, right):
        for tile in self.hand:
            if (tile.left == left or
                tile.right == left or
                tile.left == right or
                tile.right == right):
                return True

        return False
player = Player("Ahmed")

tile = Tile(3, 6)
player.add_tile(tile)

print(player.has_tiles())          # True
print(player.has_valid_move(3, 5)) # True
print(player.has_valid_move(1, 2)) # False
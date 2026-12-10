
from player import Player
class HumanPlayer(Player):

    def __init__(self, name):
        super().__init__(name)

    def select_tile(self, index):
        if index < 0 or index >= len(self.hand):
            return None

        return self.hand[index]

class ComputerPlayer(Player):

    def __init__(self, name):
        super().__init__(name)

    def choose_tile(self, left, right):
        for tile in self.hand:

            if left is None and right is None:
                return tile

            if (tile.left == left or
                tile.right == left or
                tile.left == right or
                tile.right == right):

                return tile

        return None

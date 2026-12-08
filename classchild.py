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
            if left is None and right is None:
                return True
            if tile.matches(left) or tile.matches(right):
                return True
        return False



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
            if tile.matches(left) or tile.matches(right):
                return tile
        return None

    
if __name__ == "__main__":
    p = HumanPlayer("Maryam")
    print("name:", p.name)
    print("has tiles:", p.has_tiles())
    p.add_tile((3, 4))
    print("hand:", p.get_hand())


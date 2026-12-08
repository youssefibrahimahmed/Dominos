"""class Player:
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
    p.add_tile((3, 4))
    print("hand:", p.get_hand())
#from classchild import Player, HumanPlayer, ComputerPlayer

#p = HumanPlayer("Maryam")
#print("الاسم:", p.name)
#print("عنده تايلز؟", p.has_tiles())

#p.add_tile((3, 4))
#p.add_tile((4, 5))
#print("الإيد:", p.get_hand())
#print("عنده تايلز؟", p.has_tiles())

#print("select_tile(0):", p.select_tile(0))
#print("select_tile(9):", p.select_tile(9))

#p.remove_tile((3, 4))
#print("بعد الحذف:", p.get_hand())

#c = ComputerPlayer("PC")
#print("الكمبيوتر عنده تايلز؟", c.has_tiles())
#c.add_tile((1, 2))
#print("أول دور (None, None):", c.choose_tile(None, None))"""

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

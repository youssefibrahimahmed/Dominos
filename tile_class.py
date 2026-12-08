class Tile:
    def __init__(self, left, right):
        if not (0 <= left <= 6 and 0 <= right <= 6):
         raise ValueError("Invalid tile values")
        self.left = left
        self.right = right

    def get_values(self):
        return self.left,self.right
    
    def is_double(self):
        if self.left == self.right:
          return True
        else:
          return False
        
    def matches(self,value) :
        if self.left == value or self.right == value :
          return True
        else :
           return False

    def flip(self):
         self.left, self.right = self.right, self.left

    def __str__(self):
       return f"[{self.left} | {self.right}]"

#test1
tile1 = Tile(5, 3)
#print(tile1.left,tile1.right)

#test2
#print(tile1.get_values())

#test3
#tile2=Tile(5,5)
#print(tile1.is_double())
#print(tile2.is_double())

#test4
#print(tile1.matches(7))

#test5
#print(tile1)
#tile1.flip()
#print(tile1)
#test6
#print(str(tile1))
####################################################



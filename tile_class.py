class Tile:
    def __init__(self, left, right):
        if not (0 <= left <= 6 and 0 <= right <= 6):
            raise ValueError("Invalid tile values")
        self.left = left
        self.right = right

    def get_values(self):
        return self.left, self.right

    def is_double(self):
        if self.left == self.right:
            return True
        else:
            return False

    def matches(self, value):
        if self.left == value or self.right == value:
            return True
        else:
            return False

    def flip(self):
        self.left, self.right = self.right, self.left

    def __str__(self):
        return f"[{self.left} | {self.right}]"



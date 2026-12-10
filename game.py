
# ============================================================
#                     DOMINO - GAME CLASS
# ============================================================

# ======================== Attributes ========================
# 1. human_player    : اللاعب الحقيقي.
# 2. computer_player : لاعب الكمبيوتر.
# 3. domino_set      : مجموعة قطع الدومينو.
# 4. board           : الليست اللي فيها القطع اللي اتلعبت.
# 5. current_player  : اللاعب اللي عليه الدور.
# 6. game_over       : اللعبة خلصت ولا لسه.
# 7. winner          : اللاعب اللي كسب.
#
# ========================= Methods ==========================
# 01. __init__()                    : بنجهز متغيرات اللعبة.
# 02. start_game()                  : بنجهز ونخلط ونوزع القطع.
# 03. switch_turn()                 : بنبدل الدور بين اللاعبين.
# 04. is_valid_move(tile, side)     : بنتأكد إن الحركة صح.
# 05. play_tile(player, tile, side) : بننفذ حركة اللاعب.
# 06. draw_tile(player)             : بنسحب قطعة للاعب.
# 07. check_winner()                : بنشوف مين اللي كسب.
# 08. check_draw()                  : بنشوف هل اللعبة اتقفلت.
# 09. calculate_score(player)       : بنحسب نقط القطع المتبقية.
# 10. end_game()                    : بننهي اللعبة ونحدد النتيجة.
# ============================================================

# ========================== Imports =========================
from classchild import HumanPlayer, ComputerPlayer
from DominoSet import DominoSet


class Game:

    # ==================== 01. Constructor ====================
    def __init__(self):
        self.human_player = HumanPlayer("abdelrahman")
        self.computer_player = ComputerPlayer("Computer")
        self.domino_set = DominoSet()
        self.board = []
        self.current_player = None
        self.game_over = False
        self.winner = None

    # ==================== 02. Start Game =====================
    def start_game(self):
        self.domino_set.generate_tiles()
        self.domino_set.shuffle_tiles()
        human_hand, computer_hand = self.domino_set.deal_tiles()
        self.human_player.hand = human_hand
        self.computer_player.hand = computer_hand
        self.board = []
        self.current_player = self.human_player
        self.game_over = False
        self.winner = None

    # ==================== 03. Switch Turn ====================
    def switch_turn(self):
        if self.current_player is None:
            return
        if self.current_player == self.human_player:
            self.current_player = self.computer_player
        elif self.current_player == self.computer_player:
            self.current_player = self.human_player

    # ==================== 04. Validate Move ==================
    def is_valid_move(self, tile, side):
        if side not in ("left", "right"):
            return False
        if len(self.board) == 0:
            return True
        if side == "left":
            value = self.board[0].left
        else:
            value = self.board[-1].right
        return tile.matches(value)

    # ==================== 05. Play Tile ======================
    def play_tile(self, player, tile, side):
        if self.game_over:
            return False
        if player is None or player != self.current_player:
            return False
        if tile not in player.hand:
            return False
        if self.is_valid_move(tile, side) == False:
            return False
        if len(self.board) == 0:
            self.board.append(tile)
        elif side == "left":
            if tile.right != self.board[0].left:
                tile.left, tile.right = tile.right, tile.left
            self.board.insert(0, tile)
        else:
            if tile.left != self.board[-1].right:
                tile.left, tile.right = tile.right, tile.left
            self.board.append(tile)
        player.remove_tile(tile)
        if self.check_winner() or self.check_draw():
            self.end_game()
        else:
            self.switch_turn()
        return True

    # ==================== 06. Draw Tile ======================
    def draw_tile(self, player):
        if self.game_over:
            return None
        if player is None or player != self.current_player:
            return None
        if len(self.board) == 0:
            return None
        if player.has_valid_move(self.board[0].left, self.board[-1].right):
            return None
        remaining = self.domino_set.get_remaining_tiles()
        if len(remaining) == 0:
            if self.check_draw():
                self.end_game()
            else:
                self.switch_turn()
            return None
        tile = remaining.pop()
        player.add_tile(tile)
        if self.check_draw():
            self.end_game()
        return tile

    # ==================== 07. Check Winner ===================
    def check_winner(self):
        if self.human_player.has_tiles() == False:
            return self.human_player
        if self.computer_player.has_tiles() == False:
            return self.computer_player
        return None

    # ==================== 08. Check Draw =====================
    def check_draw(self):
        if len(self.board) == 0:
            return False
        remaining = self.domino_set.get_remaining_tiles()
        if len(remaining) > 0:
            return False
        left = self.board[0].left
        right = self.board[-1].right
        human_can_play = self.human_player.has_valid_move(left, right)
        computer_can_play = self.computer_player.has_valid_move(left, right)
        if human_can_play == False and computer_can_play == False:
            return True
        return False

    # ==================== 09. Calculate Score ====================
    def calculate_score(self, player):
        score = 0
        for tile in player.hand:
            score += tile.left + tile.right
        return score

    # ==================== 10. End Game ====================
    def end_game(self):
        winner = self.check_winner()
        if winner is not None:
            self.winner = winner
        elif self.check_draw():
            human_score = self.calculate_score(self.human_player)
            computer_score = self.calculate_score(self.computer_player)
            if human_score < computer_score:
                self.winner = self.human_player
            elif computer_score < human_score:
                self.winner = self.computer_player
            else:
                self.winner = None
        else:
            return
        self.game_over = True
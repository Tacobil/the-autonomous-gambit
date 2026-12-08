class Move:
    def __init__(self, start_sq, end_sq, board):
        self.start_square = start_sq
        self.end_square = end_sq
        self.moving_piece = board[start_sq]
        self.captured_piece = board[end_sq]

    def __eq__(self, other):
        if isinstance(other, Move):
            return self.start_square == other.start_square and self.end_square == other.end_square
        return False


class GameState:
    NONE = 0
    KING = 1
    PAWN = 2
    KNIGHT = 3
    BISHOP = 4
    ROOK = 5
    QUEEN = 6

    WHITE = 8
    BLACK = 16

    # 1D square offsets for sliding directions: N, S, E, W, NE, NW, SE, SW
    SLIDING_OFFSETS = (-8, 8, 1, -1, -7, -9, 9, 7)

    def __init__(self, fen="rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"):
        self.load_fen(fen)
        self.move_log = []

    def load_fen(self, fen: str):
        self.fen = fen

        reference = {
            'k' : self.KING,
            'p' : self.PAWN,
            'n' : self.KNIGHT,
            'b' : self.BISHOP,
            'r' : self.ROOK,
            'q' : self.QUEEN
        }
    
        self.board = [self.NONE] * 64
    
        file = 0
        rank = 7
    
        fen_board, turn, castling_rights, en_passant, _, _ = fen.split(' ')

        self.white_to_move = (turn == "w")
    
        for symbol in fen_board:
            if symbol == "/":
                if file != 8:
                    print("File mismatch")
    
                file = 0
                rank -= 1
            elif symbol.isdigit():  
                file += int(symbol)
            elif symbol.isalpha():
                piece_color = self.WHITE if symbol.islower() else self.BLACK
                piece_type = reference[symbol.lower()]
                piece = piece_type | piece_color # Join piece color (C) and type (T): CCTTT
    
                self.board[rank*8 + file] = piece
                file += 1
            else:
                print("terrible code")

    def make_move(self, move: Move):
        self.board[move.end_square] = self.board[move.start_square]
        self.board[move.start_square] = 0

        self.move_log.append(move)
        self.white_to_move = not self.white_to_move

    def undo_move(self):
        if len(self.move_log) != 0:
            last_move = self.move_log.pop()

            self.board[last_move.start_square] = last_move.moving_piece
            self.board[last_move.end_square] = last_move.captured_piece

            self.white_to_move = not self.white_to_move
            return last_move

    def generate_move(self):
        return self.get_legal_moves()[0]

    def get_legal_moves(self):
        moves = []
        for move in self.get_all_possible_moves():
            valid = True
            self.make_move(move)

            enemy_moves = self.get_all_possible_moves()
            for enemy_move in enemy_moves:
                if (enemy_move.captured_piece & 7) == self.KING:
                    valid = False
                    break

            self.undo_move()

            if valid:
                moves.append(move)

        return moves

    def get_all_possible_moves(self):
        moves = []
        move_functions = {
            self.PAWN: self.get_pawn_moves,
            self.KNIGHT: self.get_knight_moves,
            self.BISHOP: self.get_bishop_moves,
            self.ROOK: self.get_rook_moves,
            self.QUEEN: self.get_queen_moves,
            self.KING: self.get_king_moves,
        }

        for sq, piece in enumerate(self.board):
            if piece == 0:
                continue

            if self.is_enemy(piece) == False:
                move_functions[piece & 7](sq, moves)

        return moves

    def is_enemy(self, piece):
        if piece == 0:
            return False
        piece_is_white = (piece >> 3) == 1
        return piece_is_white != self.white_to_move

    def get_moves_in_direction(self, sq, offset, moves):
        curr_sq = sq + offset
        prev_col = sq % 8

        while 0 <= curr_sq < 64:
            curr_col = curr_sq % 8
            # Stop if the step wrapped across the left/right edge of the board
            if abs(curr_col - prev_col) > 1:
                break

            target_piece = self.board[curr_sq]
            if target_piece == 0:
                moves.append(Move(sq, curr_sq, self.board))
            elif self.is_enemy(target_piece):
                moves.append(Move(sq, curr_sq, self.board))
                break
            else:
                break

            prev_col = curr_col
            curr_sq += offset

    def get_pawn_moves(self, sq, moves):
        row, col = divmod(sq, 8)

        forward = -8 if self.white_to_move else 8
        start_row = 6 if self.white_to_move else 1

        # 1-square forward move
        one_step = sq + forward
        if 0 <= one_step < 64 and self.board[one_step] == 0:
            moves.append(Move(sq, one_step, self.board))

            # 2-square initial advance
            two_steps = sq + 2 * forward
            if row == start_row and self.board[two_steps] == 0:
                moves.append(Move(sq, two_steps, self.board))

        # Diagonal captures (prevent wrapping off file A or file H)
        if col > 0:
            cap_left = sq + forward - 1
            if 0 <= cap_left < 64 and self.is_enemy(self.board[cap_left]):
                moves.append(Move(sq, cap_left, self.board))

        if col < 7:
            cap_right = sq + forward + 1
            if 0 <= cap_right < 64 and self.is_enemy(self.board[cap_right]):
                moves.append(Move(sq, cap_right, self.board))

    def get_rook_moves(self, sq, moves):
        for offset in (-8, 8, 1, -1):
            self.get_moves_in_direction(sq, offset, moves)

    def get_knight_moves(self, sq, moves):
        start_col = sq % 8
        offsets = (-17, -15, -10, -6, 6, 10, 15, 17)

        for offset in offsets:
            target_sq = sq + offset
            if 0 <= target_sq < 64:
                # A valid knight jump always changes column by 1 or 2
                if abs((target_sq % 8) - start_col) <= 2:
                    target_piece = self.board[target_sq]
                    if target_piece == 0 or self.is_enemy(target_piece):
                        moves.append(Move(sq, target_sq, self.board))

    def get_bishop_moves(self, sq, moves):
        for offset in (-9, -7, 7, 9):
            self.get_moves_in_direction(sq, offset, moves)

    def get_queen_moves(self, sq, moves):
        self.get_rook_moves(sq, moves)
        self.get_bishop_moves(sq, moves)

    def get_king_moves(self, sq, moves):
        start_col = sq % 8
        offsets = (-9, -8, -7, -1, 1, 7, 8, 9)

        for offset in offsets:
            target_sq = sq + offset
            if 0 <= target_sq < 64:
                # A valid king step changes column by at most 1
                if abs((target_sq % 8) - start_col) <= 1:
                    target_piece = self.board[target_sq]
                    if target_piece == 0 or self.is_enemy(target_piece):
                        moves.append(Move(sq, target_sq, self.board))
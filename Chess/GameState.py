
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

'''
Class responsible for:
    * Chess state
    * Valid moves
    * Move log
'''
class GameState:
    def __init__(self, white_to_move):
        self.white_to_move = white_to_move
        self.move_log = []
        
    def make_move(self, move: Move, board):
        board[move.end_square] = board[move.start_square]
        board[move.start_square] = 0
        
        self.move_log.append(move)
        self.white_to_move = not self.white_to_move        
    
    def undo_move(self, board):
        if len(self.move_log) != 0:
            last_move = self.move_log.pop()

            board[last_move.start_square] = board[last_move.end_square]
            board[last_move.end_square] = last_move.captured_piece
            
            self.white_to_move = not self.white_to_move

    def generate_move(self, board):
        ...

    def get_legal_moves(self):
        moves = []
        for move in self.get_all_possible_moves():
            valid = True
            self.make_move(move)

            enemy_moves = self.get_all_possible_moves()
            for enemy_move in enemy_moves:
                if enemy_move.captured_piece[1] == "K":
                    valid = False
                    break
                    
            self.undo_move()

            if valid:
                moves.append(move)
            # else:
                # print("king is endangered, ", move.get_chess_notation())
        
        return moves

    def get_all_possible_moves(self, board):
        moves = []

        # Iterate the board, find all possible moves
        for piece in board:
            piece_is_white = (piece >> 3 == 1)

            if (piece_is_white == self.white_to_move):
                ...
        return moves


    def get_moves_in_direction(self, r, c, dir, moves):
        enemy_color = "b" if self.white_to_move else "w"
        i = 1
        location = (r + dir[0]*i, c + dir[1]*i)
        p = self.get_piece(location[0], location[1])

        while p == "--":
            moves.append(Move((r, c), location, self.board))
            i += 1
            location = (r + dir[0]*i, c + dir[1]*i)

            p = self.get_piece(location[0], location[1])
        
        if p[0] == enemy_color:
            moves.append(Move((r, c), location, self.board))

    def get_pawn_moves(self, r, c, moves):
        if self.white_to_move:
            # white pawn patrol forward
            if self.get_piece(r-1, c) == "--":
                moves.append(Move((r,c), (r-1,c), self.board))
                if r == 6 and self.get_piece(r-2, c) == "--":
                    moves.append(Move((r,c), (r-2,c), self.board))

            # white pawn capture
            if self.get_piece(r-1, c-1)[0] == "b":
                moves.append(Move((r, c), (r-1, c-1), self.board))
            if self.get_piece(r-1, c+1)[0] == "b":
                moves.append(Move((r, c), (r-1, c+1), self.board))
        else:
            # black pawn patrol forward
            if self.get_piece(r+1, c) == "--":
                moves.append(Move((r,c), (r+1,c), self.board))
                if r == 1 and self.get_piece(r+2, c) == "--":
                    moves.append(Move((r,c), (r+2,c), self.board))
                    
            # black pawn capture
            if self.get_piece(r+1, c-1)[0] == "w":
                moves.append(Move((r, c), (r+1, c-1), self.board))
            if self.get_piece(r+1, c+1)[0] == "w":
                moves.append(Move((r, c), (r+1, c+1), self.board))

    def get_rook_moves(self, r, c, moves):
        self.get_moves_in_direction(r, c, (1, 0), moves)
        self.get_moves_in_direction(r, c, (-1,0), moves)
        self.get_moves_in_direction(r, c, (0, 1), moves)
        self.get_moves_in_direction(r, c, (0,-1), moves)

    def get_knight_moves(self, r, c, moves):
        directions = ((2, -1), (2, 1), (1, -2), (-1, -2), (-2, -1), (-2, 1), (-1, 2), (1, 2))
        enemy_color = "b" if self.white_to_move else "w"

        for d in directions:
            p = self.get_piece(r + d[0], c + d[1])
            if p == "--" or p[0] == enemy_color:
                moves.append(Move((r, c), (r + d[0], c + d[1]), self.board))

    def get_bishop_moves(self, r, c, moves):
        self.get_moves_in_direction(r, c, (1,  1), moves)
        self.get_moves_in_direction(r, c, (-1, 1), moves)
        self.get_moves_in_direction(r, c, (-1,-1), moves)
        self.get_moves_in_direction(r, c, (1, -1), moves)

    def get_queen_moves(self, r, c, moves):
        self.get_rook_moves(r, c, moves)
        self.get_bishop_moves(r, c, moves)

    def get_king_moves(self, r, c, moves):
        for i in range(r-1, r+1+1):
            for j in range(c-1, c+1+1):
                if i == 0 and j == 0: continue

                p = self.get_piece(i, j)
                if p == "--" or (p[0] == "b" and self.white_to_move) or (p[0] == "w" and not self.white_to_move):
                    moves.append(Move((r, c), (i, j), self.board))

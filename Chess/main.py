# Fish stamp of approval 
# >< *>

# how to push code
# git add -A  
# git commit -m "test"
# git push

# how to get code
# git fetch
# git pull

# how to revert code
# git reset --hard

# if error: call aNormalIdiot
########################## NEVER USE FORCE OR HARD ############################### 

from GameState import GameState, Move

PIECE = {
    "None" : 0,
    "King" : 1,
    "Pawn" : 2,
    "Knight" : 3,
    "Bishop" : 4,
    "Rook" : 5,
    "Queen" : 6,

    "White" : 8,
    "Black" : 16
}

# print(bin((PIECE["Pawn"] | PIECE["Black"]) >> 3)[2:])

#           pieces turn castling-rights en-passant 
START_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"

def load_position_from_fen(fen: str):
    reference = {
        'k' : PIECE["King"],
        'p' : PIECE["Pawn"],
        'n' : PIECE["Knight"],
        'b' : PIECE["Bishop"],
        'r' : PIECE["Rook"],
        'q' : PIECE["Queen"]
    }

    board = [PIECE["None"]] * 64

    file = 0
    rank = 7

    fen_board = fen.split(' ')[0]

    for symbol in fen_board:
        if symbol == "/":
            if file != 8:
                print("File mismatch")

            file = 0
            rank -= 1
        elif symbol.isdigit():  
            file += int(symbol)
        elif symbol.isalpha():
            piece_color = PIECE["White"] if symbol.islower() else PIECE["Black"]
            piece_type = reference[symbol.lower()]
            piece = piece_type | piece_color # Join piece color (C) and type (T): CCTTT

            board[rank*8 + file] = piece
            file += 1
        else:
            print("terrible code")

    return board

board = load_position_from_fen(START_FEN)

white_to_move = START_FEN.split(' ')[1] == "w"

gs = GameState(white_to_move)

GUI = True
PLAYER_COLOR = PIECE["White"]

# Initialize
if GUI:
    from BetterGui import Gui
    import user_input

    sq_selected = None
    gui = Gui()
    gui.update(board, ())

def click(square):
    global sq_selected

    if sq_selected == None: # select square
        sq_selected = square
    elif sq_selected == square: # deselect square
        sq_selected = None
    else: # make move
        print("move made", sq_selected, square)
        gs.make_move(Move(sq_selected, square, board), board)
        sq_selected = None

while GUI:
    if True: # gs.white_to_move == (PLAYER_COLOR == PIECE["White"]):
        input_hash = user_input.get_input()
        
        if input_hash["quit"]:
            break
        
        if input_hash["click"]:
            square = gui.get_square(input_hash["mpos"])
            click(square)

            gui.update(board, sq_selected)
        
        if input_hash["undo"]:
            gs.undo_move(board)
            gui.update(board, sq_selected)
    else:
        move = gs.generate_move(board)
        gs.make_move(move, board)

# while true:
    # visualise gui
    # turn = ai: 
        # convert board to hex(engine lang)
        # ask moto for best move for (board in hex)
        # moto returns best move with eval
        # board do move
    # turn player:
        # ask input script
        # board do move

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

gs = GameState()

GUI = True
PLAYER_COLOR = PIECE["White"]

# Initialize
if GUI:
    from BetterGui import Gui
    import user_input

    sq_selected = None
    last_move = None
    gui = Gui()
    gui.update(gs.board, None, gs.get_legal_moves())

def click(square):
    global sq_selected
    global last_move

    if sq_selected == None: # select square
        sq_selected = square

    elif sq_selected == square: # deselect square
        sq_selected = None
    else: # make move
        
        move = Move(sq_selected, square, gs.board)
        if move in gs.get_legal_moves():
            gs.make_move(move)
            last_move = move
            print("move made", sq_selected, square)
        sq_selected = None

while GUI:
    if True: # gs.white_to_move == (PLAYER_COLOR == PIECE["White"]):
        input_hash = user_input.get_input()
        
        if input_hash["quit"]:
            break
        
        if input_hash["click"]:
            square = gui.get_square(input_hash["mpos"])
            click(square)

            gui.update(gs.board, sq_selected, gs.get_legal_moves(), last_move)
        
        if input_hash["undo"]:
            gs.undo_move()
            last_move = gs.move_log[len(gs.move_log)-1] if len(gs.move_log) > 0 else None
            
            gui.update(gs.board, sq_selected, gs.get_legal_moves(), last_move)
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

import pygame

WIDTH = HEIGHT = 512 # screen resolution
DIMENSION = 8 # board dimension
SQ_SIZE = WIDTH // DIMENSION # square size
IMAGES = {}

SQ_COLORS = (pygame.Color("white"), pygame.Color("gray"), pygame.Color("green"))
COLORS = {
    "bright_sq": pygame.Color("#EBECD0"),
    "dark_sq": pygame.Color("#739552"),
    "last_move" : pygame.Color("#F5F682"),
    "legal_moves" : pygame.Color(0, 0, 0, 36),
    "selected" : pygame.Color(0,0,0,50)
}

PIECE = {
    "K" : 1,
    "P" : 2,
    "N" : 3,
    "B" : 4,
    "R" : 5,
    "Q" : 6,
}
PIECECOLOR = {
    "w" : 8,
    "b" : 16
}

def load_images():
    for c_str, c_value in PIECECOLOR.items():
        for p_type, p_value in PIECE.items():
            image = pygame.image.load("./images/" + c_str + p_type + ".png")
            IMAGES[c_value | p_value] = pygame.transform.scale(image, (SQ_SIZE,SQ_SIZE))
        
class Gui:
    def __init__(self):
        load_images()

        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()

        # Pre-cache 1-tile transparent surfaces once
        self.highlight_surface = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
        self.highlight_surface.fill(COLORS["selected"])  # e.g. (245, 246, 130, 128)

        self.dot_surf = pygame.Surface((SQ_SIZE, SQ_SIZE), pygame.SRCALPHA)
        pygame.draw.circle(
            self.dot_surf,
            COLORS["legal_moves"],         # e.g. (0, 0, 0, 45)
            (SQ_SIZE // 2, SQ_SIZE // 2),
            SQ_SIZE // 6,
        )

        self.screen.fill("white")

    def get_square(self, mouse_pos):
        file = mouse_pos[0] // SQ_SIZE
        rank = mouse_pos[1] // SQ_SIZE
        return rank * 8 + file

    def update(self, board, sq_selected, legal_moves, last_move=None):
        self.draw(board, sq_selected, legal_moves, last_move)
        self.clock.tick(60)

    def draw(self, board, sq_selected, legal_moves, last_move):
        self.draw_board(last_move)
        self.draw_highlights(sq_selected, legal_moves)
        self.draw_pieces(board)
        pygame.display.flip()

    def draw_board(self, last_move):
        for r in range(DIMENSION):
            for c in range(DIMENSION):
                sq = r*8 + c 

                if last_move and (last_move.start_square == sq or last_move.end_square == sq):
                    color = COLORS["last_move"]
                else:
                    color = COLORS["bright_sq"] if (r + c) % 2 == 0 else COLORS["dark_sq"]
                pygame.draw.rect(
                    self.screen,
                    color,
                    pygame.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE),
                )

    def draw_highlights(self, sq_selected, legal_moves):
        if sq_selected is None:
            return

        # Highlight the selected square
        sel_r, sel_c = divmod(sq_selected, 8)
        self.screen.blit(self.highlight_surface, (sel_c * SQ_SIZE, sel_r * SQ_SIZE))

        # Draw legal move dots for the selected piece
        for move in legal_moves:
            if move.start_square == sq_selected:
                end_r, end_c = divmod(move.end_square, 8)
                self.screen.blit(self.dot_surf, (end_c * SQ_SIZE, end_r * SQ_SIZE))

    def draw_pieces(self, board):
        for i, piece in enumerate(board):
            if piece != 0:
                row, col = divmod(i, 8)
                self.screen.blit(IMAGES[piece], (col * SQ_SIZE, row * SQ_SIZE))
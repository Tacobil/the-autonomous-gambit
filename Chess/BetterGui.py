import pygame

WIDTH = HEIGHT = 512 # screen resolution
DIMENSION = 8 # board dimension
SQ_SIZE = WIDTH // DIMENSION # square size
IMAGES = {}

SQ_COLORS = (pygame.Color("white"), pygame.Color("gray"), pygame.Color("green"))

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
        self.clock = pygame.Clock()
        self.screen.fill("white")

    def get_square(self, mouse_pos):
        file = mouse_pos[0] // SQ_SIZE
        rank = mouse_pos[1] // SQ_SIZE
        return rank * 8 + file

    def update(self, gs, sq_selected):
        self.draw(gs, sq_selected)
        self.clock.tick()
    
    def draw(self, gs, sq_selected):
        self.draw_board(sq_selected)
        self.draw_pieces(gs)
        pygame.display.flip()

    def draw_board(self, sq_selected):
        for r in range(DIMENSION): # rank
            for c in range(DIMENSION): # file
                if sq_selected == r*8 + c:
                    color = SQ_COLORS[2]
                else:
                    color = SQ_COLORS[((c+r)%2)]
                
                pygame.draw.rect(self.screen, color, pygame.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))

    def draw_pieces(self, gs):
        for i, piece in enumerate(gs):
            col = i % 8
            row = (i // 8)
            if piece != 0:
                self.screen.blit(IMAGES[piece], pygame.Rect(col*SQ_SIZE, row*SQ_SIZE, SQ_SIZE, SQ_SIZE))


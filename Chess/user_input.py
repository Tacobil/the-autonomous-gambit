import pygame
# read clicks, exit input

def get_input():
    result = {
        "quit": False,
        "click": False,
        "mpos": pygame.mouse.get_pos(),
        "undo": False,
        }
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            result["quit"] = True
        elif event.type == pygame.MOUSEBUTTONUP:
            result["click"] = True

        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_z:
                result["undo"] = True

    return result

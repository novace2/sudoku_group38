
import pygame

def main():
    pygame.init()
    screen = pygame.display.set_mode((810, 810))
    clock = pygame.time.Clock()
    pygame.display.set_caption("Sudoku")
    running = True
    mouse = pygame.mouse.get_pos()

    dark_background_color = (45, 45, 45)

    # title screen text
    title_font = pygame.font.Font(None, 72)
    title_text = title_font.render("Welcome to Sudoku!", True, (255, 255, 255))
    title_position = title_text.get_rect(centerx=screen.get_width() / 2, y=180)

    mode_selection_font = pygame.font.Font(None, 54)
    mode_selection_text = mode_selection_font.render("Select a mode:", True, (255, 255, 255))
    mode_selection_position = mode_selection_text.get_rect(centerx=screen.get_width() / 2, y = 450)

    # general characteristics of buttons
    button_font = pygame.font.Font(None, 48)
    button_color = (100, 100, 100)

    # difficulty buttons
    easy_button = pygame.Rect(180, 540, 100, 60)
    easy_button_text = button_font.render("Easy", True, (255, 255, 255))
    
    medium_button = pygame.Rect(335, 540, 150, 60)
    medium_button_text = button_font.render("Medium", True, (255, 255, 255))
    
    hard_button = pygame.Rect(540, 540, 100, 60)
    hard_button_text = button_font.render("Hard", True, (255, 255, 255))

    while running:
        # draw title screen text
        screen.fill(dark_background_color)
        screen.blit(title_text, title_position)
        screen.blit(mode_selection_text, mode_selection_position)

        # draw button text
        pygame.draw.rect(screen, button_color, easy_button)
        pygame.draw.rect(screen, button_color, medium_button)
        pygame.draw.rect(screen, button_color, hard_button)
        screen.blit(easy_button_text, (190, 555))
        screen.blit(medium_button_text, (345, 555))
        screen.blit(hard_button_text, (550, 555))


        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.MOUSEBUTTONDOWN: # here is where we pass to the game screen on mode select
                if easy_button.collidepoint(mouse):
                    pass
        clock.tick(60)
        pygame.display.flip()

main()
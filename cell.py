import pygame
from sudoku_generator import generate_sudoku

class Cell:

    CELL_SIZE = 60

    def __init__(self, value, row, col, screen):
        self.value = value
        self.sketched_value = 0
        self.row = row
        self.col = col
        self.screen = screen
        self.selected = False
        self.editable = (value == 0)
        ''' 
    	Constructor for the Cell class
        '''
	
    def set_cell_value(self, value):
        if self.editable:
            self.value = value
        '''
    	Setter for this cell’s value
        '''

    def set_sketched_value(self, value):
        if self.editable:
            self.sketched_value = value
        '''
    	Setter for this cell’s sketched value
        '''

    def draw(self):
        # cell draw
        x = self.col * self.CELL_SIZE
        y = self.row * self.CELL_SIZE
        rect = pygame.Rect(x, y, self.CELL_SIZE, self.CELL_SIZE)

        # draw cell background and +border
        pygame.draw.rect(self.screen, (255, 255, 255), rect)
        pygame.draw.rect(self.screen, (180, 180, 180), rect, 1)

        font = pygame.font.SysFont(None, 36)
        sketch_font = pygame.font.SysFont(None, 22)

        # display confirmed or sketched value
        if self.value != 0:
            text_color = (0, 0, 0) if self.editable else (40, 60, 140)
            text_surf = font.render(str(self.value), True, text_color)
            text_rect = text_surf.get_rect(center=rect.center)
            self.screen.blit(text_surf, text_rect)
        elif self.sketched_value != 0:
            sketch_surf = sketch_font.render(str(self.sketched_value), True, (130, 130, 130))
            sketch_rect = sketch_surf.get_rect(topleft=(x + 6, y + 4))
            self.screen.blit(sketch_surf, sketch_rect)

        # red selected outline
        if self.selected:
            pygame.draw.rect(self.screen, (220, 30, 30), rect, 2)
        '''
    	Draws this cell, along with the value inside it.
    	If this cell has a nonzero value, that value is displayed.
    	Otherwise, no value is displayed in the cell.
    	The cell is outlined red if it is currently selected.
        '''

'''
Small window displaying the number, a selected cell, and skecthed subnumber
Frontend should use this to test any changes, just run cell.py and use it to see what was changed
'''

class Board:
    def __init__(self, width, height, screen, difficulty):
        self.width=width
        self.height=height
        self.screen=screen
        self.cells=self.generate_board(difficulty)

    def generate_board(self,difficulty):
        if difficulty=="easy":
            removed=40
        elif difficulty=="medium":
            removed=50
        elif difficulty=="hard":
            removed=60
        else:
            raise ValueError
        board=generate_sudoku(9,removed)
        print(board)
        cells=[]
        for row in range(0,self.height-1):
            for col in range(0,self.width-1):
                cells.append(Cell(board[row][col],row,col,self.screen))
        return cells

    def draw(self):
        for cell in self.cells:
            cell.draw()





if __name__ == "__main__":
    pygame.init()
    test_screen = pygame.display.set_mode((300, 300))
    pygame.display.set_caption("Cell Test")
    clock = pygame.time.Clock()

    # a fixed clue (6), red outline (0), and another editable cell
    clue_cell = Cell(6, row=0, col=0, screen=test_screen)
    empty_cell = Cell(0, row=1, col=1, screen=test_screen)
    sketch_cell = Cell(0, row=2, col=2, screen=test_screen)
    sketch_cell.set_sketched_value(7)



    cells = [clue_cell, empty_cell, sketch_cell]
    selected_index = 1
    cells[selected_index].selected = True

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        test_screen.fill((230, 230, 230))
        for cell in cells:
            cell.draw()

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

import unittest
from sudoku_generator import *
from cell import *

#This is just a file to run random test code in. You can code proper unit tests if you want but I didn't feel like it.

# testBoard=generate_sudoku(9,40)
# print(testBoard)
if __name__ == "__main__":
    pygame.init()
    test_screen = pygame.display.set_mode((480, 480))
    pygame.display.set_caption("Cell Test")
    clock = pygame.time.Clock()
    board=Board(9,9,test_screen,"easy")
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        test_screen.fill((230, 230, 230))
        board.draw()
        pygame.display.flip()
        clock.tick(60)

    pygame.quit()


# class MyTestCase(unittest.TestCase):
#     def test_board(self):
#         testBoard=generate_sudoku()
#
#
# if __name__ == '__main__':
#     unittest.main()

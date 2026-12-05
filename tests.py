import unittest
from sudoku_generator import *

#This is just a file to run random test code in. You can code proper unit tests if you want but I didn't feel like it.

testBoard=generate_sudoku(9,40)
print(testBoard)


# class MyTestCase(unittest.TestCase):
#     def test_board(self):
#         testBoard=generate_sudoku()
#
#
# if __name__ == '__main__':
#     unittest.main()

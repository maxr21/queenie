from renderer import BoardRenderer
from puzzleGenerator import queen_setter
from solver import solve
import parser
import time


# demo_board = Board(8)
# demo_board.queens = queen_setter(demo_board)
# region_creator(demo_board, demo_board.queens)

# # Clear board so solution isn't posted
# demo_board.queens = []
# 
board, driver = parser.get_board()
board.queens = queen_setter(board)
# renderer = BoardRenderer(board)
solution = solve(board)

parser.write_to_board(driver, solution)
time.sleep(5)
# renderer.update(demo_board, solution, "DONE!")
# renderer.show()
from renderer import BoardRenderer
from puzzleGenerator import queen_setter, region_creator
from solver import solve
from base import Board
import parser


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

# renderer.update(demo_board, solution, "DONE!")
# renderer.show()
from pathlib import Path
from day3    import grid_functions

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()

class Three:
    def __init__(self):
        self.grid = grid_functions.Grid(read_input())

    def part_one(self):
        all_pos = self.grid.get_all_posistions()
        squares = 0
        for pos in all_pos:
            squares += grid_functions.count_squares_from_bottom_right(self.grid, pos)
        return squares

    def part_two(self):
        return grid_functions.count_rotatedsquares(self.grid)

if __name__ == "__main__":
    t = Three()
    print(t.part_one())
    print(t.part_two())
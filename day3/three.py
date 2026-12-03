from pathlib import Path
from grid_functions import Grid, count_squares_from_bottom_right

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()



class Three:
    def __init__(self):
        self.grid = [
            [0 if col == "." else 1 for col in row]
            for row in read_input().split("\n")
        ]

    def part_one(self):
        grid = Grid(self.grid)
        all_pos = grid.get_all_posistions()
        for pos in all_pos:
            squares = count_squares_from_bottom_right(grid, pos)
            pass

if __name__ == "__main__":
    t = Three()
    t.part_one()
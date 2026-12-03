

from collections import defaultdict

class Grid:
    def __init__(self, grid: str):
        """Create grid object from raw input str"""
        rows = grid.split("\n")
        self.__grid: dict[tuple[int, int], int] = defaultdict(int)

        for r, row in enumerate(rows):
            for c, col in enumerate(row):
                self.__grid[(r,c)] = 0 if col == "." else 1

    def get_value(self, pos: tuple[int, int]) -> int | None:
        return self.__grid.get(pos, 0)

    def get_all_posistions(self):
        return self.__grid.keys()

def count_rotatedsquares(grid: Grid) -> int:
    tree_positions = [pos for pos in grid.get_all_posistions() if grid.get_value(pos) == 1]
    tree_set = set(tree_positions)
    directed_matches = 0

    for x1, y1 in tree_positions:
        for x2, y2 in tree_positions:
            if (x1, y1) == (x2, y2):
                continue

            #: Delta vectors for rotating 90 degrees.
            dx = x2 - x1
            dy = y2 - y1

            #: find the two missing points in the square.
            p3 = (x2 - dy, y2 + dx)
            p4 = (x1 - dy, y1 + dx)

            if p3 in tree_set and p4 in tree_set:
                directed_matches += 1

    #: STD of matches as there is always 4 squares (all the way around) in the rotation.
    return directed_matches // 4

def count_squares_from_bottom_right(grid: Grid, bottom_right_point: tuple[int, int]) -> int:
    x, y = bottom_right_point

    #: Return early if either x or y is 0
    if x*y == 0:
        return 0

    #: Check all the squares possible for this possistion
    shortest_side = min([x,y])
    squares = 0
    for i in range(shortest_side):
        top_left    = (x - shortest_side + i, y - shortest_side + i)
        top_right   = (x, y - shortest_side + i)
        bottom_left = (x - shortest_side + i, y)

        points = [top_left, top_right, bottom_left, bottom_right_point]
        value_sum = sum([grid.get_value(point) for point in points])
        if value_sum == 4:
            squares += 1
    return squares




    
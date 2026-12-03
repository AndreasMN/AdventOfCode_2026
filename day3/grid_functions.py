

class Point:
    def __init__(self, x, y, value):
        self.x = x
        self.y = y
        self.value = value
        self.pos = (x,y)


class Grid:
    def __init__(self, grid: dict[tuple[int, int], Point]):
        self.__grid = grid

    def get_value(self, pos: tuple[int, int]) -> int | None:
        try:
            return self.__grid[pos[0]][pos[1]]
        except:
            return None

    def get_all_posistions(self):
        return [i for row in self.__grid for i in row]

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
        value_sum = sum([grid.get_value(point) for point in points if not point is None])
        if value_sum == 4:
            squares += 1
    return squares




    
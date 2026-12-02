

from pathlib import Path

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()


class Two:
    def __init__(self):
        self.program = read_input()

    def part_one(self):
        from objects import Robot

        robot = Robot()
        total_dist = 0
        for instruction in self.program:
            total_dist += robot.travel(instruction)
        return total_dist

if __name__ == "__main__":
    two = Two()
    
    print(two.part_one())
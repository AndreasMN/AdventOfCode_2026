
from day2.objects import Robot
from pathlib import Path

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()


class Two:
    def __init__(self):
        self.program = [i for i in read_input()]
        pass

    def part_one(self, program: list[str]):
        robot = Robot(program)
        total_dist = 0
        for instruction in program:
            total_dist += robot.travel(instruction)
        return total_dist

    def part_two(self):
        robot = Robot(self.program)
        counted_instructions = robot.count_instructions()
        new_program = robot.rearrange_program(counted_instructions)
        return self.part_one(new_program)




if __name__ == "__main__":
    two = Two()

    print(two.part_one(two.program))
    print(two.part_two())
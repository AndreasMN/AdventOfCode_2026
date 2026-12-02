from collections import Counter


class InstructionPattern:
    def __init__(self):
        self.pattern = {
            "r" : 0,
            "o" : 1,
            "y" : 2,
            "g" : 3,
            "b" : 4,
            "v" : 5,
        }

    def get_distance(self, instruction: str):
        return self.pattern[instruction]

    def update_pattern(self, new_waypoint: str):
        """Update the pattern so the new travel distance fit the new possition"""
        self.pattern = {
            "r" : (self.pattern["r"] - self.pattern[new_waypoint]) % 6,
            "o" : (self.pattern["o"] - self.pattern[new_waypoint]) % 6,
            "y" : (self.pattern["y"] - self.pattern[new_waypoint]) % 6,
            "g" : (self.pattern["g"] - self.pattern[new_waypoint]) % 6,
            "b" : (self.pattern["b"] - self.pattern[new_waypoint]) % 6,
            "v" : (self.pattern["v"] - self.pattern[new_waypoint]) % 6,
        }
        pass

class Robot:
    def __init__(self, program: list[str]):
        self.instruction_pattern = InstructionPattern()
        self.program = program

    def count_instructions(self) -> dict[str, int]:
        """Returns a list of pairs with (instruction, Count) where first object is the least used id and the last is the most used ID"""
        counts = Counter(self.program)
        return counts

    def rearrange_program(self, counted_instructions: dict[str, int]) -> list[str]:
        new_instructions  = "r" * counted_instructions.get("r", 0)
        new_instructions += "v" * counted_instructions.get("v", 0)
        new_instructions += "b" * counted_instructions.get("b", 0)
        new_instructions += "g" * counted_instructions.get("g", 0)
        new_instructions += "y" * counted_instructions.get("y", 0)
        new_instructions += "o" * counted_instructions.get("o", 0)
        return [i for i in new_instructions]

    def travel(self, instruction: str):
        distance = self.instruction_pattern.get_distance(instruction)
        self.instruction_pattern.update_pattern(instruction)
        return distance if not distance == 0 else 6
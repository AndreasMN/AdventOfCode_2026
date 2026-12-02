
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
    def __init__(self):
        self.instruction_pattern = InstructionPattern()
        self.pos = "r"

    def travel(self, instruction: str):
        distance = self.instruction_pattern.get_distance(instruction)
        self.instruction_pattern.update_pattern(instruction)
        return distance if not distance == 0 else 6
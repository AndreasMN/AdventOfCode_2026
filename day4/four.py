

from pathlib import Path
from objects import Barcode

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()

class Three:
    def __init__(self):
        self.input = read_input()
        self.raw_barcodes = self.input.split("\n")

    def part_one(self):
        total_instructions = 0

        for raw_barcode in self.raw_barcodes:
            raw_barcode_length = len(raw_barcode)

            for i in range(1, raw_barcode_length+1):
                barcode = Barcode(raw_barcode)
                barcode_chunks = barcode.split(i)
                instructions = barcode.calc_minimum_instructions(i, barcode_chunks)
                if instructions:
                    total_instructions += instructions
                    break
        return total_instructions
                

    def part_two(self):
        pass

if __name__ == "__main__":
    t = Three()
    print(t.part_one())
    print(t.part_two())
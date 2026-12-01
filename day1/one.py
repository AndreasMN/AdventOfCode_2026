from pathlib import Path
from collections import defaultdict
import math

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()

def part_one():
    ids = [int(i) for i in read_input().split("\n")]

    #: Dict of {id: Count}
    id_counter: defaultdict[int, int] = defaultdict(int)

    #: Count the IDs
    for id in ids:
        id_counter[id] += 1

    #: Sort by value
    pairs: list[tuple[int, int]] = sorted(id_counter.items(), key=lambda item: item[1])

    #: return final product of IDs
    id_product = math.prod([id for id, _ in pairs[-3:]])
    return id_product


    


if __name__ == "__main__":
    print(part_one())
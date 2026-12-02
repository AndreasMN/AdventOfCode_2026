from pathlib import Path
from collections import defaultdict
import math

def read_input() -> str:
    with open(Path(__file__).parent / "input.txt") as file:
        return file.read()

def sorted_list_of_pairs(ids: list[int]) -> list[tuple[int, int]]:
    """Returns a list of pairs with (ID, Count) where first object is the least used id and the last is the most used ID"""
     #: Dict of {id: Count}
    id_counter: defaultdict[int, int] = defaultdict(int)

    #: Count the IDs
    for id in ids:
        id_counter[id] += 1

    #: Sort by value
    return sorted(id_counter.items(), key=lambda item: item[1])

class One:
    def part_one(self):
        ids = [int(i) for i in read_input().split("\n")]
        pairs = sorted_list_of_pairs(ids)

        #: return final product of IDs
        id_product = math.prod([id for id, _ in pairs[-3:]])
        return id_product

    def part_two(self):
        ids = [int(i) for i in read_input().split("\n")]
        pairs = sorted_list_of_pairs(ids)

        #: return final product of IDs
        id_product = math.prod([id for id, _ in pairs[:3]])
        return id_product

if __name__ == "__main__":
    one = One()
    print(one.part_one())
    print(one.part_two())
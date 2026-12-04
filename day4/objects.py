from enum import Enum

from dataclasses import dataclass

class Color(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6


class Barcode:
    def __init__(self, input: str):
        self.__input = input

    def split(self, split_length: int):
        return [self.__input[i:i + split_length] for i in range(0, len(self.__input), split_length)]

    def compare_color(self, color_1: str, color_2: str) -> bool:
        if len(color_1) > 1 or len(color_2) > 1:
            return False
        elif color_1 == "?" or color_2 == "?":
            return True
        else:
            return color_1 == color_2

    def compare_barcode_chunks(self, chunk_1: str, chunk_2: str):
        color_comparbles = [self.compare_color(i, j) for i,j in zip(chunk_1, chunk_2)]
        return all(color_comparbles)

    def calc_minimum_instructions(self, chunk_size: int, barcode_chunks: list[str]) -> int | None:
        for barcode_chunk in barcode_chunks[1:]:
            
            if len(barcode_chunk) == chunk_size and self.compare_barcode_chunks(barcode_chunk, barcode_chunks[0]):
                pass
            elif barcode_chunk == barcode_chunks[-1]:
                exstra_len = len(barcode_chunk)
                if barcode_chunk == barcode_chunks[0][:exstra_len]:
                    pass
                else:
                    return None
            else:
                return None
        return chunk_size
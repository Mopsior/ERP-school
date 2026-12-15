import math


def text_center_position(content: str, max_width: int) -> int:
    return math.floor((max_width / 2) - (len(content) / 2))
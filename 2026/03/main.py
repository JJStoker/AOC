from functools import partial

from aoc import grid


def squares(forest: dict, max_x: int, max_y: int, coord: tuple) -> int:
    if forest[coord] != '#': return 0
    dx = []
    dy = []
    coord_x = coord[0]
    coord_y = coord[1]
    for x in range(coord_x + 1, max_x + 1):
        if forest[(x, coord_y)] == '#':
            dx.append(x - coord_x)

    for y in range(coord_y + 1, max_y + 1):
        if forest[(coord_x, y)] == '#':
            dy.append(y - coord_y)

    return sum(
        1
        for k in set(dx) & set(dy)
        if forest.get((coord_x + k, coord_y + k)) == '#'
    )

def part_01(text: str):
    forest_grid = grid(text)
    max_x = max(map(lambda k: k[0], forest_grid.keys()))
    max_y = max(map(lambda k: k[1], forest_grid.keys()))
    sqs = map(partial(squares, forest_grid, max_x, max_y), forest_grid.keys())
    return sum(sqs)

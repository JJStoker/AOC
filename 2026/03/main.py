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

def rotated_squares(forest: dict, trees: list, coord: tuple) -> int:
    count = 0
    coord_x = coord[0]
    coord_y = coord[1]
    for other in trees:
        if other == coord: continue
        dx = other[0] - coord_x
        dy = other[1] - coord_y
        corner_1 = (coord_x - dy, coord_y + dx)
        corner_2 = (other[0] - dy, other[1] + dx)
        if forest.get(corner_1) == '#' and forest.get(corner_2) == '#':
            count += 1
    return count

def part_01(text: str):
    forest_grid = grid(text)
    max_x = max(map(lambda k: k[0], forest_grid.keys()))
    max_y = max(map(lambda k: k[1], forest_grid.keys()))
    sqs = map(partial(squares, forest_grid, max_x, max_y), forest_grid.keys())
    return sum(sqs)

def part_02(text: str):
    forest_grid = grid(text)
    trees = [coord for coord in forest_grid.keys() if forest_grid[coord] == '#']
    sqs = map(partial(rotated_squares, forest_grid, trees), trees)
    return sum(sqs) // 4

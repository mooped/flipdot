def nop(x):
    return x

def pg(grid, transform=nop):
    for row in grid:
        print(''.join(map(transform, row)))

def mkgrid(x, y, v='.'):
    grid = []
    for _ in range(y):
        grid.append([v] * x)
    return grid

def cell(grid, x, y, default='_'):
    if y >= 0 and y < len(grid):
        if x >= 0 and x < len(grid[y]):
            return grid[y][x]
    return default

def setcell(grid, x, y, v):
    if y >= 0 and y < len(grid):
        if x >= 0 and x < len(grid[y]):
            grid[y][x] = v
            return True
    return False

def blit(dest, src, x, y, cval='.'):
    overlap = 0
    for sy in range(len(src)):
        for sx in range(len(src[0])):
            val = cell(src, sx, sy, cval)
            if val != cval:
                overlap += cell(dest, x + sx, y + sy, cval) != cval
                setcell(dest, x + sx, y + sy, val)
    return overlap

def ortho(x, y):
    yield (x + 1, y)
    yield (x, y + 1)
    yield (x, y - 1)
    yield (x - 1, y)

def neighbours(x, y):
    yield (x + 1, y + 1)
    yield (x + 1, y)
    yield (x + 1, y - 1)
    yield (x, y + 1)
    yield (x, y - 1)
    yield (x - 1, y + 1)
    yield (x - 1, y)
    yield (x - 1, y - 1)

def ig(grid):
    for y in range(0, len(grid)):
        for x in range(0, len(grid[y])):
            yield (x, y)


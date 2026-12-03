'''
can't think of anything for now but brute force? shall write up a function that given a point,
it shall check for squares diagonally? and then could call it all over the place
'''

with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]

'''
M = len(grid)
N = len(grid[0])

print(M, N)
M = N = 141 so it's a square
'''
n = len(grid)
count = [0]

def func(i, j):
    size = 1
    while i + size < n and j + size < n:
        if grid[i + size][j + size] == '#' and grid[i][j + size] == '#' and grid[i + size][j] == '#':
            count[0] += 1
        size += 1

for i in range(n):
    for j in range(n):
        if grid[i][j] == '#':
            func(i, j)


print(count[0])

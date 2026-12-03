'''

. # . . . 
. . . . #
. . . . . 
# . . . . 
. . . # .

my approach for the first solution was that i had one var size and iterated it, now i could do it w two vars?
ie could do here 3 right and 1 bottom/down

. # x x x 
. . . . #
. . . . . 
# . . . . 
. . . # .

'''

with open("input.txt", "r") as file:
    grid = [list(line.strip()) for line in file]

n = len(grid)
count = [0]

def func(i, j):
    for right in range(1, n):
        for down in range(n): # ** read below
            if (i + right) < n and (j + down + right) < n and (i - down) >= 0:
                if grid[i + right][j + down] == '#' and grid[i + right - down][j + down + right] == '#' and grid[i - down][j + right] == '#':
                    count[0] += 1


for i in range(n):
    for j in range(n):
        if grid[i][j] == '#':
            func(i, j)


print(count[0])

'''
**used claude for this**
** i had both the loops initially run (1, n) but then realised i would've missed squares where one of em (right or down) was zero,
ie, axis squares such as:
. . . .
. # # .
. # # .
. . . .
so i made em go from (0, n) and made sure to subtract the number of hashes since i assumed that'd be the only thing i overcounted,
i later realised that every axis square (right or down being zero) would also be recounted so i took the approach of having
one of em go from (0, n) and the other (1, n)
'''

'''
r o y g b v
1 2 3 4 5 6

'''

with open("input.txt", "r", encoding="utf-8") as file:
    input = file.read().strip()


keys = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}

count = 0
present = 1
for char in input:
    diff = keys[char] - present
    if diff == 0:
        diff = 6
    elif diff < 0:
        diff += 6
    count += diff
    present = keys[char]

print(count)
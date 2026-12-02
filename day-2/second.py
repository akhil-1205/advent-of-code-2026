'''
r o y g b v r o y g b v
1 2 3 4 5 6

'''
from collections import defaultdict

with open("input.txt", "r", encoding="utf-8") as file:
    input = file.read().strip()

length = len(input)

print(length*6 - 5) # subtract five to account for the switch from one color to another
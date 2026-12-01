from collections import defaultdict

freq = defaultdict(int)

with open("input.txt", "r", encoding="utf-8") as file:
    for line in file:
        freq[int(line.strip())] += 1

import heapq

top_three = heapq.nlargest(3, freq.items(), key=lambda x: x[1])

## print(top_three)

product_of_top_three = 1
for el in top_three:
    product_of_top_three *= el[0]

print(product_of_top_three)

# for bottom three:

bottom_three = heapq.nsmallest(3, freq.items(), key=lambda x: x[1])

product_of_bottom_three = 1
for el in bottom_three:
    product_of_bottom_three *= el[0]

print(product_of_bottom_three)
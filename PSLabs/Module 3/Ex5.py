table = [2, 6, 1, 8, 9, 4, 3, 5, 7]
length = len(table)

while length > 1:
    change = False
    for x in range(0, length-1):
        if table[x] > table[x+1]:
            table[x], table[x+1] = table[x+1], table[x]
            change = True
    length -= 1

    if not change:
        break

print(f"Sorted table: {table}")

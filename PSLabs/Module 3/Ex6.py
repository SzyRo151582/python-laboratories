number_of_elements = int(input("How many integers you want to insert? "))
table = []

for x in range(number_of_elements):
    print(f"Enter the {x+1} element: ")
    element = int(input(""))
    table.append(element)
quantity = len(table)
print(f"{quantity} items are listed.")

print(f"The list created by the user is: {table}")

length = len(table)

while length > 1:
    change = False
    for x in range(0,
                   length-1):
        if table[x] > table[x+1]:
            table[x], table[x+1] = table[x+1], table[x]
            change = True
    length -= 1

    if not change:
        break

print(f"Sorted table: {table}")

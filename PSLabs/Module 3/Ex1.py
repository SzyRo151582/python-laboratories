from random import randint

length = int(input("Enter the length of the list of random elements from 0 to 100: "))
list_of_elements = []
for x in range(0, length):
    list_of_elements.append(randint(0, 100))
print("New list: ", list_of_elements)

print("Adding new elements")
quantity = int(input("Enter the number of new elements: "))
for x in range(0,quantity ):
    number = int(input(f"Enter the {x+1} number: "))
    list_of_elements.append(number)
print(list_of_elements)

print("Placing a new element")
print("Enter the element, which you want to place. Separate it with a comma, then enter the index where it should be "
      "placed.")
a, b = eval(input("Remember! Index number begin at 0!"))
list_of_elements.insert(b, a)
print(list_of_elements)

print("Retrieving and removing the lest element.")
element1 = (list_of_elements.pop())
print(f"Retrieved element = {element1}")
print("This element will be remove now.")
print(f"The new list is: {list_of_elements}")

print("Removing the selected element")
number = int(input("Enter the index of element to retrieve: "))
element2 = list_of_elements.pop(number)
print(f"Element with value {element2} will be retrieved and removed.")
print(f"The new list is: {list_of_elements}")

print("Counting how many times a given element appears in the list.")
c = int(input("Enter the number you are looking for: "))
print(f"The frequency of the number {c} is: {list_of_elements.count(c)}")

print("Sorting the list")
print(f"Sorted list: {sorted(list_of_elements)}")

print("Displaying list items from a range")
m = int(input("Enter the start: "))
n = int(input("Enter the end: "))
for x in range(m, n):
    print(list_of_elements[x])

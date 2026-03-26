import random
import statistics

nr = 1
pip1 = 0
pip2 = 0
pip3 = 0
pip4 = 0
pip5 = 0
pip6 = 0
median = []
rolls = int(input("Enter the number of dice rolls: "))
for pips in range(0, rolls):
    x = random.randint(1,6)
    print("Roll nr: "+ str(nr) + " Score:" + str(x))
    nr = nr + 1
    if x == 1:
         pip1 = pip1 + 1
    if x == 2:
        pip2 = pip2 + 1
    if x == 3:
        pip3 = pip3 + 1
    if x == 4:
        pip4 = pip4 + 1
    if x == 5:
        pip5 = pip6 + 1
    if x == 6:
        pip6 = pip6 + 1
    median.append(x)

print("Rolls statistics:")
print("Score: 1 quantity: ", pip1)
print("Score: 2 quantity: ", pip2)
print("Score: 3 quantity: ", pip3)
print("Score: 4 quantity: ", pip4)
print("Score: 5 quantity: ", pip5)
print("Score: 6 quantity: ", pip6)
print("Rolls median is: ",statistics.median(median))

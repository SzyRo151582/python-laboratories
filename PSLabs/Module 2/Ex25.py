import turtle

quantity = int(input("How many sides should the polygon have: "))
length = int(input("Enter the side length: "))

polygon = turtle.Turtle()
polygon.shape('turtle')
polygon.pendown()
for x in range(0, quantity):
    polygon.forward(length)
    polygon.left(360 / quantity)
turtle.exitonclick()

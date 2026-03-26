import turtle

radius = int(input("Enter the radius of the circle: "))
quantity = int(input("Enter the number of the circles: "))
spacing = int(input("Enter the spacing of the circles: "))

rosette = turtle.Turtle()
rosette.shape('turtle')
rosette.pendown()
for x in range(0, quantity):
    rosette.circle(radius)
    rosette.right(360 / quantity)
    rosette.forward(spacing)
turtle.exitonclick()

import turtle

radius = 40
n = int(input("Enter the number of centric circles: "))
m = int(input("Enter the difference in size between each circle: "))

centric_circle = turtle.Turtle()
centric_circle.shape('turtle')
centric_circle.penup()
centric_circle.goto(-100,0)
centric_circle.pendown()
centric_circle.forward(200)
centric_circle.penup()
centric_circle.goto(0,100)
centric_circle.right(90)
centric_circle.pendown()
centric_circle.forward(200)
centric_circle.penup()
centric_circle.home()
for x in range(0,n):
    centric_circle.goto(0,-radius)
    centric_circle.pendown()
    centric_circle.circle(radius)
    radius = radius + m
    centric_circle.penup()
turtle.exitonclick()

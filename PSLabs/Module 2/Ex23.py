import turtle

radius = 40

n = int(input("Enter the number of circles with associated point: "))
m = int(input("Enter the difference iz size between each circle: "))

circles = turtle.Turtle()
circles.shape('turtle')
circles.penup()
circles.goto(-100,0)
circles.pendown()
circles.forward(200)
circles.penup()
circles.goto(0,100)
circles.right(90)
circles.pendown()
circles.forward(200)
circles.penup()
circles.home()
for x in range(0,n):
    circles.goto(0,0)
    circles.pendown()
    circles.circle(radius)
    radius = radius + m
    circles.penup()
turtle.exitonclick()

import turtle

n = int(input("Enter number of flags to draw: "))

flags = turtle.Turtle()
flags.shape('turtle')
for x in range(0,n):
    flags.pendown()
    flags.forward(100)
    flags.left(90)
    flags.forward(10)
    flags.left(90)
    flags.forward(10)
    flags.left(90)
    flags.forward(10)
    flags.penup()
    flags.right(90)
    flags.forward(90)
    flags.right(180)
    flags.left(360 / n)
turtle.exitonclick()

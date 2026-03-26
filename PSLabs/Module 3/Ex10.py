import turtle

orion = {
    0:(20, -55, 'Rigel'),
    1:(-20, -60, 'Saiph'),
    2:(-8, -45, 'Alnitak'),
    3:(0, -40, 'Alnilam'),
    4:(8, -35, 'Mintaka'),
    5:(15, -12, 'Bellatrix'),
    6:(0, 0, 'Heka'),
    7:(-20, -10, 'Betalgeza')
}

scale = int(input("Orion constellation. Enter the scale at which it is to be drawn: "))

constellation = turtle.Turtle()
constellation.shape('turtle')
constellation.penup()
constellation.goto(scale * orion[0][0], scale * orion[0][1])
for x in orion:
    constellation.goto(scale * orion[x][0], scale * orion[x][1])
    constellation.dot()
    constellation.penup()
    constellation.forward(5)
    constellation.pendown()
    constellation.write(orion[x][2], font=('Arial', 15, 'normal'), align='left')

constellation.hideturtle()
turtle.exitonclick()

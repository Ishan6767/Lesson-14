import turtle
turtle.Screen().bgcolor("Black")
turtle.Screen().setup(300,400)
mypen=turtle.Turtle()

num_sides=5
angle=144
side_Length=230
for i in range(num_sides):
    mypen.forward(side_Length)
    mypen.right(angle)

turtle.done()
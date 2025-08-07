import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(300,400)
mypen=turtle.Turtle()

num_sides=8
angle=360/num_sides
side_Length=52
for i in range(num_sides):
    mypen.forward(side_Length)
    mypen.right(angle)

turtle.done()
import turtle
my_wn=turtle.Screen()
my_wn.bgcolor("lightblue")
my_pen=turtle.Turtle()
size=0
while True:
    for i in range(4):
        my_pen.fd(size + 1)
        my_pen.left(74)
        size = size - 10
    size = size + 1
import turtle
tl = turtle.Screen()
tl.setup(600,500)
tl=turtle

for i in range(1,360+1):
    for i in range(1,360+1):
        tl.forward(2)
        tl.right(1)
    tl.right(2)
tl.exitonclick()

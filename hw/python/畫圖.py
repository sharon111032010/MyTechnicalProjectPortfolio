import turtle
tl = turtle.Screen()
tl.setup(500, 400)

tl= turtle
tl.forward(10)
for i in range(1,360+1):
  tl.forward(2)
  tl.right(1)
tl.right(-45)
for i in range(4):
  tl.right(90)
  tl.forward(162.23)
tl.right(90)
tl.forward(81.31)
for i in range(1,360+1):
  tl.forward(1.4)
  tl.right(1)
tl.right(-45)
for i in range(4):
  tl.right(90)
  tl.forward(114.99999)
tl.exitonclick()

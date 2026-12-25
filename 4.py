import turtle

screen = turtle.Screen()
screen.bgcolor("blue")
screen.setup(width=800, height=600)

t = turtle.Turtle()
t.speed()
t.pensize(15)

t.penup()
t.goto(-20,-200)
t.pendown()
t.color("dark green")
t.begin_fill()
for i in range(3):
    t.forward(180)
    t.left(120)
t.end_fill()

t.penup()
t.goto(0,-60)
t.pendown()
t.begin_fill()
for i in range(3):
    t.forward(140)
    t.left(120)
t.end_fill()

t.penup()
t.goto(50, 100)
t.pendown()
t.color("yellow")
t.begin_fill()
for _ in range(5):
    t.forward(40)
    t.right(144)
    t.end_fill()

t.penup()
t.goto(0, -250)
t.pendown()
t.color("white")
t.write("happy new year!", align="center", font=("Arial", 28, "bold"))


import turtle

t = turtle.Turtle()
s = turtle.Screen()
t.pencolor("white")
s.bgcolor("black")

a = 0
b = 0

t.speed(0)
t.penup()
t.goto(0, 200)
t.pendown()

while b < 720:
    t.forward(a)
    t.right(b)
    a += 3
    b += 1

t.hideturtle()
turtle.done()
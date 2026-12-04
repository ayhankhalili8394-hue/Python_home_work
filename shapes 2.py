import turtle

t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("black")
t.pencolor("white")
t.speed(0)
t.width(1)



for layer in range(12):
    t.penup()
    t.goto(0, 0)
    t.setheading(layer * 30)
    t.pendown()

    a = 0
    b = 0

    while b < 360:
        t.forward(a * 0.4)
        t.right(b)
        a += 3
        b += 1

t.hideturtle()
s.update()
turtle.done()
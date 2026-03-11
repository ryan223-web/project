import turtle

t = turtle.Turtle()
t.speed(5)
t.width(3)


t.penup()
t.goto(0, -100)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(100)
t.end_fill()

t.penup()
t.goto(0, -60)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(60)
t.end_fill()

t.penup()
t.goto(-30, 40)
t.pendown()
t.color("white")
t.begin_fill()
t.circle(15)
t.end_fill()


t.penup()
t.goto(30, 40)
t.pendown()
t.begin_fill()
t.circle(15)
t.end_fill()


t.penup()
t.goto(-25, 45)
t.pendown()
t.color("black")
t.begin_fill()
t.circle(5)
t.end_fill()

t.penup()
t.goto(35, 45)
t.pendown()
t.begin_fill()
t.circle(5)
t.end_fill()


t.penup()
t.goto(-10, 20)
t.pendown()
t.color("orange")
t.begin_fill()
for _ in range(3):
    t.forward(20)
    t.left(120)
t.end_fill()


t.penup()
t.goto(-40, -100)
t.pendown()
t.begin_fill()
t.circle(15)
t.end_fill()


t.penup()
t.goto(40, -100)
t.pendown()
t.begin_fill()
t.circle(15)
t.end_fill()

turtle.done()
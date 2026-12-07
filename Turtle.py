import math
import turtle

t = turtle.Turtle()
s = turtle.Screen()

s.bgcolor("black")
s.title("Dual Wing Vector Fan")

t.speed(0)
t.width(1.6)
t.hideturtle()


colors = ["white", "green", "orange", "blue"]


for i in range(60):

    t.color(colors[i % len(colors)])


    angle = math.radians(i * 3 - 90)

    
    wing_len = 150 * abs(math.cos(angle))

    
    x = wing_len * math.cos(angle)
    y = 140 * math.sin(angle)

    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.goto(x, y)

    
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.goto(-x, y)

t.penup()
t.goto(0, 0)
t.dot(8, "lime")

turtle.done()
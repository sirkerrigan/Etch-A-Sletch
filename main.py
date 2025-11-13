from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

tim.pensize(10)

def move_forwards():
    tim.forward(100)

def move_backwards():
    tim.backward(100)

def turn_right():
    tim.right(10)

def turn_left():
    tim.left(10)

def clear():
    tim.up()
    tim.setpos([0,0])
    tim.setheading(0)
    tim.clear()
    tim.down()
    

screen.listen()
screen.onkey(key ="w", fun=move_forwards)
screen.onkey(key ="s", fun=move_backwards)
screen.onkey(key ="d", fun=turn_right)
screen.onkey(key ="a", fun=turn_left)
screen.onkey(key ="c", fun=clear)
screen.exitonclick()

import turtle as t
import random

def random_color():
    r=random.randint(0,255)
    g=random.randint(0,255)
    b=random.randint(0,255)
    color=(r,g,b)
    return color

# def move_forward():
#     t.forward(10)
#
# def move_backward():
#     t.backward(10)
#
# def move_left():
#     t.left(10)
#
# def move_right():
#     t.right(10)
#
# def clear_screen():
#     t.clear()
#     t.penup()
#     t.home()
#     t.pendown()


screen = t.Screen()
screen.setup(width=500, height=400)
user_bet=screen.textinput("Turtle race","Who will win the race?")
is_race_on=False
y_cord=-90
colors=["red","green","blue","yellow","magenta"]
all_turtles=[]
for i in range(5):
    x=t.Turtle(shape="turtle")
    x.color(colors[i])
    x.penup()
    x.goto(-230,y_cord)
    y_cord+=40
    all_turtles.append(x)

if user_bet:
    is_race_on=True

while is_race_on:
    for t in all_turtles:
        if t.xcor()>230:
           is_race_on = False
           winner=t.pencolor()
           if user_bet==winner:
               print(f"You won! {winner} is the winner!")
           else:
               print(f"You lost! {winner} is the winner!")

        f = random.randint(0, 10)
        t.forward(f)

screen.listen()
# screen.onkey(move_forward,"w")
# screen.onkey(move_backward,"s")
# screen.onkey(move_left,"a")
# screen.onkey(move_right,"d")
# screen.onkey(clear_screen,"c")


screen.exitonclick()
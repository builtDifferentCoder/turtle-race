import random
from turtle import Turtle,Screen



screen = Screen()
screen.setup(width=500, height=400)
user_bet=screen.textinput(title="Make your bet", prompt="Which turtle will you choose?")
y_cord=-100
all_turtles=[]
colors=["red","blue","green","cyan","magenta","cyan"]
for i in range(6):
    t=Turtle(shape="turtle")
    t.penup()
    t.color(colors[i])
    t.goto(-230,y_cord)
    y_cord+=30
    all_turtles.append(t)

is_game_over=False

while not is_game_over:
    for turtle in all_turtles:
        if user_bet==turtle.color():
            is_game_over=True
            break
        else:
            turtle.forward(random.randint(1,10))
            if turtle.xcor()>230:
                is_game_over=True


screen.exitonclick()
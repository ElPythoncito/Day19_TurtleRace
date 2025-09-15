# ----------------------------------------------------------------- EL PYTHONCITO XD 🐍🐍🐍🐍
from turtle import Turtle, Screen
from art import logo
from flag import draw_flag, draw_mast, draw_finish
import random

colors = ["red", "green", "magenta", "orange", "blue", "black"]

my_screen = Screen()
pythoncito = Turtle()
pythoncito.hideturtle()

my_screen.setup(width=600, height=500)


def draw_logo():
    pythoncito.penup()
    pythoncito.teleport(-200, 150)
    pythoncito.pendown()
    pythoncito.write(f"{logo}", font=("Times new roman", 14, "normal"))


def start_position(turtle, x_turtle, y_turtle):
    """This function places the turtle in its starting position."""
    turtle.penup()
    turtle.goto(x_turtle, y_turtle)
    turtle.pendown()


def draw_if_you_win_lose(guess):
    pythoncito.penup()

    if guess == "win":
        pythoncito.color("green")
        pythoncito.teleport(-100, 0)
        pythoncito.write("You win", font=("Times new roman", 50, "normal"))
        pythoncito.teleport(-150,-70)
        pythoncito.write("✅🏆🎊", font=("Times new roman", 50, "normal"))
    else:
        pythoncito.color("red")
        pythoncito.teleport(-125, 0)
        pythoncito.write("You lose", font=("Times new roman", 50, "normal"))
        pythoncito.teleport(-150,-70)
        pythoncito.write("❌🤔😣", font=("Times new roman", 50, "normal"))


# ---------------------------------------------------------------------------------------------------
pythoncito.speed("fastest")
turtles = []

x = -280
y = -210

# --------------------------------------------------------------------------- Previous the race
draw_logo()
draw_flag()
draw_mast()
draw_finish()

for color in colors:
    new_turtle = Turtle(shape="turtle")
    turtle_color = new_turtle.color(color)

    start_position(new_turtle, x, y)
    y += 50

    turtles.append(new_turtle)

user_bid = my_screen.textinput(title="Turtle race 🏁🏁🏁!!!",
                               prompt="Whoever wins the race, (red, green, magenta, orange, blue, black)").lower()

# --------------------------------------------------------------------------------------Race
game_over = False

while not game_over:
    index = 0
    for turtle in turtles:
        turtle.penup()
        turtle.speed("fastest")
        random_distance = random.randint(0, 20)
        turtle.forward(random_distance)
        x = turtle.xcor()

        if x >= 225:
            game_over = True
            winner = colors[index]

            if winner == user_bid:
                print("You win!!!")
                result = "win"
            elif winner != user_bid:
                print("You lose!!!")
                result = "lose"

            print(f"The winner was {winner}")
            draw_if_you_win_lose(result)
            break
        index += 1

# -----------------------------------------------------EXIT
my_screen.exitonclick()

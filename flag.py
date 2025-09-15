from turtle import Turtle, Screen

my_screen = Screen()
turtle_flag = Turtle()
turtle_flag.hideturtle()

x_flag = 220
y_flag = 140

turtle_flag.speed("fastest")


def draw_square(color_t, x_, y_):
    """This function draws the race flag."""
    distance = 10
    turtle_flag.teleport(x_, y_)

    turtle_flag.begin_fill()
    turtle_flag.color(color_t)
    turtle_flag.forward(distance)
    turtle_flag.right(90)
    turtle_flag.forward(distance)
    turtle_flag.right(90)
    turtle_flag.forward(distance)
    turtle_flag.right(90)
    turtle_flag.forward(distance)
    turtle_flag.right(90)
    turtle_flag.end_fill()


def reset_x():
    global x_flag
    x_flag = 220


def draw_flag():
    global x_flag, y_flag
    counter = 1
    count_start = 1
    while counter < 4:
        if counter % 2 == 0:
            count_start = 2
        else:
            count_start = 1

        for i in range(count_start, 6):
            if i % 2 == 0:
                draw_square("white", x_flag, y_flag)
            else:
                draw_square("black", x_flag, y_flag)
            x_flag += 11

        reset_x()
        y_flag -= 11

        counter += 1
        count_start += 1


def draw_mast():
    turtle_flag.pensize(2)
    turtle_flag.teleport(x_flag, 140)
    turtle_flag.right(90)
    turtle_flag.forward(60)


def draw_finish():
    turtle_flag.penup()
    turtle_flag.forward(15)
    turtle_flag.pendown()

    for i in range(15):
        turtle_flag.forward(10)
        turtle_flag.penup()
        turtle_flag.forward(10)
        turtle_flag.pendown()

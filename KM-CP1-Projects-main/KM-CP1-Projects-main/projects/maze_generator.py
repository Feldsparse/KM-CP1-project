#charles M: MAZE GENERATOR
import random
global turtle
import turtle
turtle.exitonclick()
def mcGRIDdle(row_or_col):
    count = 0
    while count < 6:
        binary = random.randint(0,2)
        row_or_col.append(binary)
        count += 1


def ROWsmary(*distance):
    for rows in distance:
        if rows == 1:
            turtle.penup()
            turtle.forward(100)
        else:
            turtle.pendown()
            turtle.forward(100)


def COLUMNbia(*vertical):
    for rows in vertical:
        if rows == 1:
            turtle.pendown()
            turtle.forward(100)
        else:
            turtle.penup()
            turtle.forward(100)


def setup_screen():
    turtle.pensize(10)
    turtle.teleport(-300, 300)


def generate_maze():
    global row_1
    row_1 = []
    mcGRIDdle(row_1)
    global row_2
    row_2 = []
    mcGRIDdle(row_2)
    global row_3
    row_3 = []
    mcGRIDdle(row_3)
    global row_4
    row_4 = []
    mcGRIDdle(row_4)
    global row_5
    row_5 = []
    mcGRIDdle(row_5)
    global row_6
    row_6 = []
    mcGRIDdle(row_6)
    global column_1
    column_1 = []
    mcGRIDdle(column_1)
    global column_2
    column_2 = []
    mcGRIDdle(column_2)
    global column_3
    column_3 = []
    mcGRIDdle(column_3)
    global column_4
    column_4 = []
    mcGRIDdle(column_4)
    global column_5
    column_5 = []
    mcGRIDdle(column_5)
    global column_6
    column_6 = []
    mcGRIDdle(column_6)


def set_path():
    row_1.insert(3, 0)
    row_2.insert(4, 0)
    row_3.insert(5, 0)
    row_4.insert(6, 0)
    row_5.insert(7, 0)
    row_6.insert(4, 0)
    column_2.insert(2, 0)
    column_3.insert(2, 0)
    column_4.insert(3, 0)
    column_5.insert(4, 0)
    column_5.insert(7, 0)
    column_6.insert(5, 0)
    column_6.insert(6, 0)


def draw_square():
    import turtle
    turtle.pendown()
    turtle.forward(100)
    turtle.penup()
    turtle.forward(100)
    turtle.pendown()
    turtle.forward(400)
    turtle.right(90)
    turtle.forward(600)
    turtle.right(90)
    turtle.forward(100)
    turtle.penup()
    turtle.forward(100)
    turtle.pendown()
    turtle.forward(400)
    turtle.right(90)
    turtle.forward(600)
    turtle.right(90)


def draw_maze():
    turtle.teleport(-300, 250)
    ROWsmary(row_1[0], row_1[1], row_1[2], row_1[3], row_1[4], row_1[5])
    turtle.teleport(-300,200)
    ROWsmary(row_2[0], row_2[1], row_2[2], row_2[3], row_2[4], row_2[5])
    turtle.teleport(-300,100)
    ROWsmary(row_3[0], row_3[1], row_3[2], row_3[3], row_3[4], row_3[5])
    turtle.teleport(-300,0)
    ROWsmary(row_4[0], row_4[1], row_4[2], row_4[3], row_4[4], row_4[5])
    turtle.teleport(-300,-100)
    ROWsmary(row_5[0], row_5[1], row_5[2], row_5[3], row_5[4], row_5[5])
    turtle.teleport(-300, -250)
    ROWsmary(row_6[0], row_6[1], row_6[2], row_6[3], row_6[4], row_6[5])
    turtle.right(90)
    turtle.teleport(-250, 300)
    COLUMNbia(column_1[0],column_1[1],column_1[2],column_1[3],column_1[4],column_1[5])
    turtle.teleport(-200, 300)
    COLUMNbia(column_2[0],column_2[1],column_2[2],column_2[3],column_2[4],column_2[5])
    turtle.teleport(-100,300)
    COLUMNbia(column_3[0],column_3[1],column_3[2],column_3[3],column_3[4],column_3[5])
    turtle.teleport(0, 300)
    COLUMNbia(column_4[0],column_4[1],column_4[2],column_4[3],column_4[4],column_4[5])
    turtle.teleport(100, 300)
    COLUMNbia(column_5[0],column_5[1],column_5[2],column_5[3],column_5[4],column_5[5])
    turtle.teleport(250, 300)
    COLUMNbia(column_6[0],column_6[1],column_6[2],column_6[3],column_6[4],column_6[5])


def main():
    setup_screen()
    generate_maze()
    set_path()
    draw_square()
    draw_maze()


main()


from turtle import *
from random import randint

def start(x,y):
    penup()
    goto(x,y)
    pendown()

def square(size, col):
    color(col)
    width(3)
    for i in range(4):
        fd(size)
        lt(90)

def field():
    x_start, y_start = -150, 50
    size = 100
    x,y = x_start, y_start
    for row in range(3):
        for col in range(3):
            start(x,y)
            square(size, 'lightblue')
            x+= size
        x = x_start
        y-= size

def draw_cross(x,y,col):
    size = 100
    start(x,y)
    color(col)
    width(10)
    setheading(45)
    fd(size*1.4)
    start(x + size, y)
    setheading(135)
    fd(size*1.4)

def draw_dot(x,y,col):
    size = 100
    start(x + size / 2, y)
    setheading(0)
    color(col)
    width(10)
    circle(size//2)

def move_player(player):
    global playing_field, x_cor, y_cor
    cell = int(input('введіть номер клітинки від 1 до 9: '))
    while playing_field[cell-1] != -1:
        print('Упс. Вона зайнята.')
        cell = int(input('введіть номер клітинки від 1 до 9: '))
    print('Успіх')
    x = x_cor[cell - 1]
    y = y_cor[cell - 1]
    start(x,y)
    playing_field[cell - 1] = player
    if player == 1:
        draw_cross(x,y,'purple')
    else:
        draw_dot(x,y,'yellow')
    
def check_win():
    global playing_field
    if playing_field[0] == playing_field[1] == playing_field[2]: return playing_field[0]
    if playing_field[3] == playing_field[4] == playing_field[5]: return playing_field[3]
    if playing_field[6] == playing_field[7] == playing_field[8]: return playing_field[6]

    if playing_field[0] == playing_field[3] == playing_field[6]: return playing_field[0]
    if playing_field[1] == playing_field[4] == playing_field[7]: return playing_field[1]
    if playing_field[2] == playing_field[5] == playing_field[8]: return playing_field[8]

    if playing_field[0] == playing_field[4] == playing_field[8]: return playing_field[0]
    if playing_field[6] == playing_field[4] == playing_field[2]: return playing_field[6]

    return -1# ніхто не переміг

def check_no_one_won():
    global playing_field
    if -1 in playing_field:
        return False
    else:
        return True

playing_field = [
    -1,-1,-1,
    -1,-1,-1,
    -1,-1,-1
]

x_cor = [-150, -50, 50,
         -150, -50, 50,
         -150, -50, 50]
y_cor = [50,50,50,
         -50,-50,-50,
         -150,-150,-150]

speed(0)
field()
player = randint(0,1)
while True:
    if player == 1:
        move_player(player)
        player = 0
    else:
        move_player(player)
        player = 1
    if check_win() != -1:
        if check_win()==1: win = 'Хрестик'
        else:win = 'Нулик'
        print(f'{win} одержав перемогу в цій грі!')
        break
    if check_no_one_won():
        print('Нічия')
        break
    
done()

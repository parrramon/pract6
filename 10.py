from turtle import *

x11, y11 = map(int, input('Введите левый верхний х, у первого прямоугольника: ').split())
x12, y12 = map(int, input('Введите правый нижний х, у первого прямоугольника: ').split())
x21, y21 = map(int, input('Введите левый верхний х, у второго прямоугольника: ').split())
x22, y22 = map(int, input('Введите правый нижний х, у второго прямоугольника: ').split())

shape("turtle")
pensize(1)
penup()
goto(x11, y11)
pendown()
goto(x12, y11)
goto(x12, y12)
goto(x11, y12)
goto(x11, y11)

penup()
goto(x21, y21)
pendown()
goto(x22, y21)
goto(x22, y22)
goto(x21, y22)
goto(x21, y21)

lowest_y = min(y12, y22)
pu()
goto(x22, lowest_y - 50)
pd()

no_per = (x12 < x21 or x22 < x11 or y12 > y21 or y22 > y11)
touch = (x12 == x21 or x22 == x11 or y12 == y21 or y22 == y11)
first_inside_second = (x11 >= x21 and x12 <= x22 and y11 <= y21 and y12 >= y22)
second_inside_first = (x21 >= x11 and x22 <= x12 and y21 <= y11 and y22 >= y12)
inside = first_inside_second or second_inside_first
inside_no_touch = ((x11 > x21 and x12 < x22 and y11 < y21 and y12 > y22) or (x21 > x11 and x22 < x12 and y21 < y11 and y22 > y12))

if inside_no_touch:
    write('Один прямоугольник лежит внутри другого')
elif inside and not inside_no_touch:
    write('Один прямоугольник внутри другого с касанием')
elif touch and no_per:
    write('Прямоугольники касаются')
elif not no_per:
    write('Прямоугольники пересекаются')
else:
    write('Прямоугольники лежат вне друг друга не касаясь')

hideturtle()
done()
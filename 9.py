x1, y1, r1 = map(float, input('Введите x1 y1 r1: ').split())
x2, y2, r2 = map(float, input('Введите x2 y2 r2: ').split())

from turtle import *
shape("turtle")
pensize(1)
pu()
goto(x1, y1-r1)
pd()
circle(r1)

pu()
goto(x2, y2-r2)
pd()
circle(r2)

pu()
goto(x2-r2,y2-r2-25)
pd()


d = ((x2-x1)**2 + (y2-y1)**2)**0.5

if d > r1 + r2:
    write("Окружности лежат одна вне другой, не касаясь")
elif abs(d - (r1 + r2)) < 0.001:
    write("Окружности имеют внешнее касание")
elif d > abs(r1 - r2):
    write("Окружности пересекаются")
elif abs(d - abs(r1 - r2)) < 0.001:
    write("Окружности имеют внутреннее касание")
else:
    write("Одна окружность лежит внутри другой, не касаясь")

hideturtle()
done()


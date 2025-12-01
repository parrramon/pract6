r = 6.5
diam = 2 * r

a = int(input('Введите длину: '))
b = int(input('Введите ширину: '))

D = (a**2 + b**2)**0.5

if D <= diam:
    print('да')
else:
    print('нет')

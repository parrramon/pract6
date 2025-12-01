a,b = map(int,input('Введите размеры отверстия: ').split())

c,d,e = map(int,input('Введите размеры кирпича: ').split())

hole_sort = sorted([a,b])
brick_sort = sorted([c,d,e])

if brick_sort[0] <= hole_sort[0] and brick_sort[1] <= hole_sort[1]:
    print('да')
else:
    print('нет')
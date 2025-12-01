coordinate = input('Введите координаты клетки: ')
letter = coordinate[0]
num = int(coordinate[1])
l_num = ord(letter) - ord('a') + 1

if (l_num + num) % 2 == 0:
    print('чёрный')
else:
    print('белый')
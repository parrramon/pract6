start = input("Введите начальную позицию: ")
end = input("Введите конечную позицию: ")

start_l = ord(start[0]) - ord('a') + 1
start_num = int(start[1])

end_l = ord(end[0]) - ord('a') + 1
end_num = int(end[1])

dx = abs(start_l - end_l)
dy = abs(start_num - end_num)

if (dx == 1 and dy == 2) or (dx == 2 and dy == 1):
    print("Правильно")
else:
    print("Неправильно")
k = int(input())
for i in range(k//7 + 1):
    if (k - 7*i) % 5 == 0:
        print("Да")
        break
else:
    print("Нет")
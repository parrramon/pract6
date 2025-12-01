num = int(input('Введите номер позиции: '))
n = 0
numbers = []

while n <= 200:
    if n < 10:
        numbers.append(n)

    elif n < 100:
        n1 = n // 10
        n2 = n % 10
        numbers.append(n1)
        numbers.append(n2)

    else:
        n1 = n // 100
        n2 = (n // 10) % 10
        n3 = n % 10
        numbers.append(n1)
        numbers.append(n2)
        numbers.append(n3)

    n += 1

print(numbers[num - 1])
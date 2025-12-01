import math

N = int(input("Введите N: "))
K = int(input("Введите K: "))
M = int(input("Введите M: "))

sessions = math.ceil((2 * N) / K)
time = sessions * M

print(time)
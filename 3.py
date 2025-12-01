N, M = map(int, input().split())
K = int(input())

S = N * M

if K < S and ((K % M == 0 and K // M < N) or (K % N == 0 and K // N < M)):
    print("успешно")
else:
    print("неосуществимо")
N, K, R = map(int, input().split())

day = 1
current_lenght = N

while current_lenght < R:
    day += 1
    current_lenght = current_lenght * (1 + K / 100)

print(day)
N = int(input())

result = []
i = 1

while True:
    volume = i ** 3
    if volume > N:
        break
    result.append(str(volume))
    i += 1

print(' '.join(result))
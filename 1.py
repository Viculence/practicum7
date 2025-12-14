count = 0

for number in range(100, 1000):
    if number % 17 == 0:
        print(number, end=' ')
        count = count + 1

print()
print(count)
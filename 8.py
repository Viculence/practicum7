N = int(input())

questions = 0
range_size = 1

while range_size < N:
    questions += 1
    range_size = range_size * 2

print(questions)
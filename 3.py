while True:
    number = int(input('Введите число: '))

    square = False

    for i in range(1, number + 1):
        if i * i == number:
            square = True
            break

    if square:
        print(f'{number} - полный квадрат.')
        break
    else:
        print(f'{number} - не полный квадрат, введите число ещё раз.')
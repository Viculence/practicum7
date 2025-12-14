count = 0
prev_temperature = None

while True:
    temperature = float(input())
    if temperature == 0:
        break
    if prev_temperature is not None and temperature < prev_temperature:
        count += 1
    prev_temperature = temperature

print(count)
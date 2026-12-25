count_watermellons = 0
watermellons = []

count_watermellons = int(input("введите количество арбузов: "))

for _ in range(count_watermellons):
    current_watermellon = int(input("введите вес текущего арбуза: "))
    watermellons.append(current_watermellon)

print(watermellons)

min_value = watermellons[0]
max_value = watermellons[0]

for item in watermellons:
    if item < min_value:
        min_value = item

    if item > max_value:
        max_value = item

print(f"минимальное значение = {min_value}")
print(f"максимальное значение = {max_value}")
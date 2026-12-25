import random

array = []

for _ in range(20):
    current_number = 0
    is_find = True

    while is_find == True:
        current_number = random.randint(1, 30)

        is_find = False
        for item in array:
            if item == current_number:
                is_find = True
                break

    array.append(current_number)

print(array)
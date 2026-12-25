#Создай пустой массив. Заполни его с помощью цикла числами от 5 до 50 включительно с шагом 5. Выведи полученный массив.
array = []
number = 5
while number <= 50:
    array.append(number)
    number = number + 5
print(array)
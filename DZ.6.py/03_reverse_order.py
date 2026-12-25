#Пользователь вводит количество элементов N, а затем вводит N целых чисел по одному. Сохрани их в массиве. Выведи все числа в обратном порядке, не изменяя исходный массив и не используя reverse() или срезы.

n = int(input("Введите количество элементов: "))
array = []
for i in range(n):
    value = int(input())
    array.append(value)
result = []
i = len(array) - 1
while i >= 0:
    result.append(array[i])
    i = i - 1
output = ""
for i in range(len(result)):
    if i > 0:
        output = output + " "
    output = output + str(result[i])
print(output)
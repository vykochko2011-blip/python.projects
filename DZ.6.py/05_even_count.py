#Дан массив целых чисел. Найди, сколько в нём чётных элементов. Ноль тоже является чётным числом.
array = [7, 12, 3, 8, 0, 11, -4]
even_count = 0
for i in range(len(array)):
    if array[i] % 2 == 0:
        even_count = even_count + 1
print("Количество чётных:", even_count)
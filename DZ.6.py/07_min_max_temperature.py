#Дан непустой массив температур за несколько дней. Найди минимальную и максимальную температуру, а также номера дней, в которые они наблюдались. Нумерация дней начинается с 1. Если одинаковая минимальная или максимальная температура встретилась несколько раз, выведи номер первого такого дня.

temperatures = [-5, -12, -3, -8, -12, -3]
min_temp = temperatures[0]
min_day = 1
for i in range(1, len(temperatures)):
    if temperatures[i] < min_temp:
        min_temp = temperatures[i]
        min_day = i + 1
max_temp = temperatures[0]
max_day = 1
for i in range(1, len(temperatures)):
    if temperatures[i] > max_temp:
        max_temp = temperatures[i]
        max_day = i + 1
print("Минимум:", min_temp, ", день", min_day)
print("Максимум:", max_temp, ", день", max_day)

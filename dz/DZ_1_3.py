n = int(input("Введите четырехзначное число: "))
d1 = n // 1000       
d2 = (n // 100) % 10 
d3 = (n // 10) % 10    
d4 = n % 10             
summa = d1 + d2 + d3 + d4
product = d1 * d2 * d3 * d4
print("а) Сумма цифр:", summa)
print("б) Произведение цифр:", product)
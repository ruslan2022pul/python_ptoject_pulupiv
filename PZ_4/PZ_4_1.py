# Вариант 27
# Дано целое число N(>0). Найти сумму 1+1/2+1/3+...+1/N
while True:
    try:
        n = int(input("Введите целое число N: "))
        if n <= 0:
            print("Число должно быть больше 0.")
            continue
        break
    except ValueError:
        print("Это не целое число.")

s = 0.0
i = 1
while i <= n:
    s += 1 / i
    i += 1

print(f"Сумма ряда 1 + 1/2 + ... + 1/{n} равна: {s}")

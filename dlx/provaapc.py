#Q1
d = int(input())
m = int(input())
y = int(input())

print(f"{d}/{m}/{y}")
print(f"{m}/{d}/{y}")
print(f"{d}-{m}-{y}")
print(f"{m}-{d}-{y}")

#Q2
n = int(input())
print(n)
din = [100, 50, 20, 10, 5, 2, 1]
for y in din:
    x, n = divmod(n, y)
    print(f'{x} nota(s) de R$ {y},00')

#Q3
n1 = int(input())
n2 = int(input())
n3 = int(input())
media = (n1 + n2 + n3) / 3
mediap1 = ((n1 * 2) + (n2 * 2) + (n3 * 3)) / 7
mediap2 = ((n1 * 1) + (n2 * 2) + (n3 * 2)) / 5

print(f"{media:.3}")
print(f"{mediap1:.3}")
print(f"{mediap2:.3}")

#Q4
ang1 = int(input())
ang2 = int(input())
ang3 = 180 - (ang1 + ang2)
print("O terceiro ângulo é: ", ang3)
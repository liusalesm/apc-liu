n = int(input("Insira um valor inteiro: "))
print(n)
din = [100, 50, 20, 10, 5, 2, 1]
for y in din:
    x, n = divmod(n, y)
    print(f'{x} nota(s) de R$ {y},00')
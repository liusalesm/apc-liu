salario = float(input())
comprometido = float(input())

limite_total = salario * 0.3

limite_disponivel = limite_total - comprometido

if limite_disponivel < 0:
    limite_disponivel = 0

print(f"{limite_disponivel:.2f}")

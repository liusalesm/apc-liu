n1 = float(input("Insira a primeira nota: "))
n2 = float(input("Insira a segunda nota: "))
n3 = float(input("Insira a terceira nota: "))
media = (n1 + n2 + n3) / 3
mediap1 = ((n1 * 2) + (n2 * 2) + (n3 * 3)) / 7
mediap2 = ((n1 * 1) + (n2 * 2) + (n3 * 2)) / 5

print(f"{media:.4}")
print(f"{mediap1:.4}")
print(f"{mediap2:.4}")
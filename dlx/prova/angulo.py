ang1 = float(input("Insira o primeiro ângulo: "))
ang2 = float(input("Insira o segundo ângulo: "))
ang3 = 180 - (ang1 + ang2)

if 0 > ang3 or ang3 > 180: #Caso o ângulo seja impossível de obter em um triângulo
    print("Ângulo inválido.")
else:
    print(f"Terceiro ângulo = {ang3}")
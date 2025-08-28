#Q1
d = int(input())
m = int(input())
y = int(input())


print(f"{d:02d}/{m:02d}/{y}")
match m:
    case 1:
        print(f"{d:02d} de Janeiro de {y}")
        print(f"{d:02d}/Jan./{y}")
    case 2:
        print(f"{d:02d} de Fevereiro de {y}")
        print(f"{d:02d}/Fev./{y}")
    case 3:
        print(f"{d:02d} de Março de {y}")
        print(f"{d:02d}/Mar./{y}")
    case 4:
        print(f"{d:02d} de Abril de {y}")
        print(f"{d:02d}/Abr./{y}")
    case 5:
        print(f"{d:02d} de Maio de {y}")
        print(f"{d:02d}/Mai./{y}")
    case 6:
        print(f"{d:02d} de Junho de {y}")
        print(f"{d:02d}/Jun./{y}")
    case 7:
        print(f"{d:02d} de Julho de {y}")
        print(f"{d:02d}/Jul./{y}")
    case 8:
        print(f"{d:02d} de Agosto de {y}")
        print(f"{d:02d}/Ago./{y}")
    case 9:
        print(f"{d:02d} de Setembro de {y}")
        print(f"{d:02d}/Set./{y}")
    case 10:
        print(f"{d:02d} de Outubro de {y}")
        print(f"{d:02d}/Out./{y}")
    case 11:
        print(f"{d:02d} de Novembro de {y}")
        print(f"{d:02d}/Nov./{y}")
    case 12:
        print(f"{d:02d} de Dezembro de {y}")
        print(f"{d:02d}/Dez./{y}")


#Q2
n = int(input())
print(n)
din = [100, 50, 20, 10, 5, 2, 1]
for y in din:
    x, n = divmod(n, y)
    print(f'{x} nota(s) de R$ {y},00')

#Q3
n1 = float(input())
n2 = float(input())
n3 = float(input())
media = (n1 + n2 + n3) / 3
mediap1 = ((n1 * 2) + (n2 * 2) + (n3 * 3)) / 7
mediap2 = ((n1 * 1) + (n2 * 2) + (n3 * 2)) / 5

print(f"{media:.4}")
print(f"{mediap1:.4}")
print(f"{mediap2:.4}")

#Q4
ang1 = float(input())
ang2 = float(input())
ang3 = 180 - (ang1 + ang2)
if 0 > ang3 or ang3 > 180:
    print("Ângulo inválido.")
else:
    print(f"3º ângulo = {ang3}")

#Q5 1- pedra 2- papel 3- tesoura 4- lagarto 5- spock
p1 = int(input())
p2 = int(input())

if p1 == p2:
    print("Empate")
else:
    if p1 == 1 and p2 == 2: #Caso P1 seja Pedra.
        print("Pedra perde para Papel\nJogador 2 vence.")
    elif p1 == 1 and p2 == 3:
        print("Pedra quebra Tesoura\nJogador 1 vence.")
    elif p1 == 1 and p2 == 4:
        print("Pedra esmaga Lagarto\nJogador 1 vence.")
    elif p1 == 1 and p2 == 5:
        print("Pedra é vaporizada por Spock\nJogador 2 vence.")

    elif p1 == 2 and p2 == 1: #Caso P1 seja Papel.
        print("Papel cobre Pedra\nJogador 1 vence.")
    elif p1 == 2 and p2 == 3:
        print("Papel é cortado por Tesoura\nJogador 2 vence.")
    elif p1 == 2 and p2 == 4:
        print("Papel é comido por Lagarto\nJogador 2 vence.")
    elif p1 == 2 and p2 == 5:
        print("Papel refuta Spock\nJogador 1 vence.")

    elif p1 == 3 and p2 == 1: #Caso P1 seja Tesoura.
        print("Tesoura é quebrada por Pedra\nJogador 2 vence.")
    elif p1 == 3 and p2 == 2:
        print("Tesoura corta Papel\nJogador 1 vence.")
    elif p1 == 3 and p2 == 4:
        print("Tesoura decapita Lagarto\nJogador 1 vence.")
    elif p1 == 3 and p2 == 5:
        print("Tesoura é derretida por Spock\nJogador 2 vence.")

    elif p1 == 4 and p2 == 1: #Caso P1 seja Lagarto.
        print("Lagarto é esmagado por Pedra\nJogador 2 vence.")
    elif p1 == 4 and p2 == 2:
        print("Lagarto come Papel\nJogador 1 vence.")
    elif p1 == 4 and p2 == 3:
        print("Lagarto é decapitado por Tesoura\nJogador 2 vence.")
    elif p1 == 4 and p2 == 5:
        print("Lagarto envenena Spock\nJogador 1 vence.")

    elif p1 == 5 and p2 == 1: #Caso P1 seja Spock.
        print("Spock vaporiza Pedra\nJogador 1 vence.")
    elif p1 == 5 and p2 == 2:
        print("Spock é refutado por Papel\nJogador 2 vence.")
    elif p1 == 5 and p2 == 3:
        print("Spock derrete Tesoura\nJogador 1 vence.")
    elif p1 == 5 and p2 == 4:
        print("Spock é envenvenado por Lagarto\nJogador 2 vence.")




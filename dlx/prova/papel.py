p1 = int(input("Digite um número correspondente (1-5): "))
p2 = int(input("Digite outro número correspondente (1-5): "))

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
    else:
        print("Número(s) inválido(s).")

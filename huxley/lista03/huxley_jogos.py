idade = int(input())
jogo = input()

if idade < 0 or idade > 130:
    print("Idade invalida.")
else:
    if jogo == "azar":
        if idade >= 21:
            print("Pode entrar!")
        else:
            print("Volte daqui há alguns anos.")
    elif jogo == "mmorpg":
        if idade >= 14:
            print("Pode entrar!")
        else:
            print("Volte daqui há alguns anos.")
    elif jogo == "moba":
        if idade >= 10:
            print("Pode entrar!")
        else:
            print("Volte daqui há alguns anos.")
    elif jogo == "casual":
        print("Pode entrar!")
    else:
        print("Jogo invalido.")

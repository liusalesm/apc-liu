d = int(input("Informe o dia (entre 1 e 7): "))

match d:
    case 1:
        print("Domingo")
    case 2:
        print("Segunda")
    case 3:
        print("Terça")
    case 4:
        print("Quarta")
    case 5:
        print("Quinta")
    case 6:
        print("Sexta")
    case 7:
        print("Sábado")
    case _:
        print("Dia inválido!")

d = int(input("Informe o dia (entre 1 e 7): "))

match d:
    case 2 | 3 | 4 | 5 | 6:
        print("Dia útil!")
    case 1 | 7:
        print("Fim de semana!")
    case _:
        print("Dia inválido!")
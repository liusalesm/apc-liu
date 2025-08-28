d = int(input("Insira um dia: "))
m = int(input("Insira um mês: "))
y = int(input("Insira um ano: "))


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
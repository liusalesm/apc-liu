# Lê e valida dia
try:
    dia = int(input())
except:
    print("Dia inexistente")
    exit()
if dia < 1 or dia > 31:
    print("Dia inexistente")
    exit()

# Lê e valida mês
try:
    mes = int(input())
except:
    print("Mês inexistente")
    exit()
if mes < 1 or mes > 12:
    print("Mês inexistente")
    exit()

# Verifica se dia/mês é impossível independentemente do ano
if mes in [4, 6, 9, 11] and dia > 30:
    print("Esse dia não existe nesse mês")
    exit()
if mes == 2 and dia > 29:
    print("Esse dia não existe nesse mês")
    exit()

# Lê e valida ano
try:
    ano = int(input())
except:
    print("Ano inexistente")
    exit()
if ano < 1900 or ano > 2020:
    print("Ano inexistente")
    exit()

# Verifica bissexto e casos de fevereiro
bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
if mes == 2 and dia == 29 and not bissexto:
    print("Esse ano não é bissexto")
    exit()

print("Data Validada")


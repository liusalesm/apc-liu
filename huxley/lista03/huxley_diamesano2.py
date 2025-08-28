# Função para ler um inteiro e tratar caso a entrada seja inválida
# Recebe uma mensagem para mostrar em caso de erro
def le_int(msg):
    try:
        return int(input())  # tenta converter a entrada para inteiro
    except:
        print(msg)  # se der erro (entrada vazia ou não numérica), mostra a mensagem
        exit()      # encerra o programa imediatamente

# -------------------
# Leitura e validação do dia
# -------------------
dia = le_int("Dia inexistente")  # lê o dia
if not 1 <= dia <= 31:           # verifica intervalo permitido
    print("Dia inexistente")
    exit()                        # encerra se inválido

# -------------------
# Leitura e validação do mês
# -------------------
mes = le_int("Mês inexistente")  # lê o mês
if not 1 <= mes <= 12:           # verifica intervalo permitido
    print("Mês inexistente")
    exit()                        # encerra se inválido

# -------------------
# Verificação de dia/mês impossível independentemente do ano
# Ex: 31/04 ou 31/02
# -------------------
if (mes in [4, 6, 9, 11] and dia > 30) or (mes == 2 and dia > 29):
    print("Esse dia não existe nesse mês")
    exit()                        # encerra imediatamente

# -------------------
# Leitura e validação do ano
# -------------------
ano = le_int("Ano inexistente")  # lê o ano
if not 1900 <= ano <= 2020:      # verifica intervalo permitido
    print("Ano inexistente")
    exit()                        # encerra se inválido

# -------------------
# Verificação especial para fevereiro em anos não bissextos
# Só necessário se dia == 29 e mês == 2
# -------------------
bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)  # regra de ano bissexto
if mes == 2 and dia == 29 and not bissexto:
    print("Esse ano não é bissexto")
    exit()                        # encerra se não for bissexto

# -------------------
# Se passou por todas as verificações, a data é válida
# -------------------
print("Data Validada")

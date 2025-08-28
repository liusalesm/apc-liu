cand = int(input("Insira um número de candidato (1-5): "))
match cand:
    case 1:
        print("Candidato à Prefeito - Messi")
    case 2:
        print("Candidato à Prefeito - CR7")
    case 3:
        print("Candidato à Prefeito - Neymar")
    case 4:
        print("Candidata à Presidente - Marta")
    case 5:
        print("Candidata à Presidente - Aysha Leman1")
    case _:
        print("Número de candidato inválido.")

erro = int(input("Insira um código de erro: "))
match erro:
    case 400:
        print("Erro nº400: Servidor não compreendeu a requisição")
    case 401:
        print("Erro nº401: Servidor se recusou a responder")
    case 404:
        print("Erro nº404: Servidor não encontrou o recurso solicitado")
    case _:
        print("Código de erro inválido.")

cod = input("Insira o código de curso: ")
match cod:
    case "CPTD":
        print("Ciência da Computação - Diurno")
    case "CPTN":
        print("Ciência da Computação - Noturno")
    case "SIP":
        print("Sistemas da Informação - Penedo")
    case "SIEAD":
        print("Sistemas da Informação - EAD")
    case _:
        print("Código não encontrado :(")
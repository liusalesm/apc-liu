horas = int(input("boRA quantas horas vc trabalhou? "))

if horas > 40 :
    horasextras= horas - 40
    horas = horas - horasextras
    dinheiro = horas + (horasextras*0.5)
    print(f"Você recebeu sem {horas} e ganhou extras {horasextras*0.5} e no total {dinheiro}")
else:
    print(f"Você recebeu sem {horas}")
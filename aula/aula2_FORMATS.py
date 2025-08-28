#Código 1

print("Nome {pnome}, idade {idade}". format(pnome = "João", idade = 20))
print("Nome {0}, idade {1}" .format("João", 20))
print("Nome {}, idade {}". format("João", 20))

#Código 2
print(f"Nome %s, idade %d" % ("João", 20))

#Código 3
nome = "João"
idade = 20
altura = 1.7575

print(f"Nome {nome}, idade {idade}, altura {altura:.2f}")

# %s = string
# %d = decimal
# %f = float
# %.2f = float + 2 (2.50) -> Formatado pra só aparecer duas casas decimais

'''
Comentário de várias linhas,
bom pra documentação. '''

#Código 4

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
altura = float(input("Digite sua altura: "))

print(f"Nome {nome}, idade {idade}, altura {altura:.2f}")

#Código 5

nome = input()
print(f"Bem vindo(a) {nome}")


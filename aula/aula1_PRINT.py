#Código 1
print("Meu primeiro programa em Python")

#Código 2
a = 5
b = 3
print("A soma resultante é igual a: ", (a + b))

#Código 3
a = 5 #Inteiro
print (a) #5
print(type(a)) #Tipo da variável a

a = "Um texto" #String
print (a) #Um texto
print(type(a)) #Tipo da variável a

a = 5.67 #Float
print (a) #5.67
print(type(a)) #Tipo da variável a

a = True #Bool
print (a) #True
print(type(a)) #Tipo da variável a

#Código 4
a = int((input("Digite um número: "))) #Define o input necessário como um tipo de dado 'int'
print(a) #Imprime o dado
print(type(a)) #Imprime tanto o dado quanto seu tipo

#Código 5
a = int((input("Digite um número: ")))
b = int((input("Digite um número: ")))

print (a + b)
print (a - b)
print (a * b)
print (a / b)
print (a // b)
print (a % b)
print (a ** b)

#Código 6
a = int((input("Digite um número: ")))
b = int((input("Digite um número: ")))
c = int((input("Digite um número: ")))

d = a + b * c
print(d)

d = (a + b) * c
print(d)

#Código 7
print(f"Nome %s, idade %d" % ("João", 20)) #Substitui o "%s" e "%d" pelo dado inserido após o símbolo de porcentagem

#Código 8
a = int((input("Digite um número: "))) # 5
b = int((input("Digite um número: "))) # 2

print(f"%d + %d = %d" % (a, b, a + b)) # 5 + 2 = 7
print(f"%d - %d = %d" % (a, b, a - b)) # 5 - 2 = 3
print(f"%d * %d = %d" % (a, b, a * b)) # 5 * 2 = 10
print(f"%d : %d = %.1f" % (a, b, a / b)) # 5 : 2 = 2.5
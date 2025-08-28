#Código 1
a = True
print(a)
b = False
print(b)

#Código 2
a = not(a) #not Inverte valor verdade
True = not(True)
False = not(False)

'''
#Código 3
True True = True and True #and Só é verdadeira quando ambos operadores são verdadeiros
True False = True and False #falso
False True = False and True #falso
False False = False and False #falso

#Código 4
True or True #verdadeiro
True or False #verdadeiro
False or True #verdadeiro
False or False #or Só é falso quando ambos são falsos
'''

#Código 5 NOT
a = True
b = False
print(not(a)) #False
print(not(b)) #True

#Código 6 AND
a = True
b = True
print(a and b) #True

a = True
b = False
print(a and b) #False

a = False
b = True
print(a and b) #False

a = False
b = False
print(a and b) #False

#Código 7 OR
a = True
b = True
print(a or b) #True

a = True
b = False
print(a or b) #True

a = False
b = True
print(a or b) #True

a = False
b = False
print(a or b) #False

#Código 8

idade = int(input("Digite sua idade: "))
if (idade < 18) :
    print("Menor de idade!")
    print("Ação 1")
else :
    print("Maior de idade :)")
    print("Ação 2")
print("Fim do programa")

#Código 9

a = int(input())
b = int(input())

if (a > b) :
    print(f"{a} > {b}")
elif (a == b) :
        print(f"{a} = {b}")
else :
    print(f"{a} < {b}")
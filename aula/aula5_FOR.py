#for [variavel] in range ([limite])
#    [sequencia de comandos]

#for x in range(11):
#   print(x)
#   input()

#for x in range(0, 101):
#   print(x)
#   input()

#for x in range (50, 151):
#    print(x)

#for x in range(5, 100, 2): #Vai aumentando o valor de x de 2 em 2, de 5 até 9 (100 é limite)
#    print(x)

#for i in range(150, 10, -1):
#    print (i)

#for i in range(1, 11):
#    for x in range (1, 11):
#        print(f"{i} * {x} = {x*i}") #Tabuada inteira de 1 a 10

pares = 0 
for i in range(10):
    if (i % 2 == 0): #detector de número par
        pares = pares + 1 #acumulador
print(pares)

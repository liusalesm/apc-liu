#contador = 0
#while contador < 9:
#    contador = contador + 1
#    print(contador)

#nmr = 1
#while nmr != 0:
#    print("Não")
#    nmr = int(input())

#n = 0
#while n < 10:
#    n = n+1
#    print(n)
#    if (n == 9):
#        break #quebra o loop, próxima instrução após todo o loop do while

#nmr = int(input("Insira o número: "))
#while True: #Enquanto a condição for verdadeira
#    print("Não")
#    nmr = int(input())
#    if (nmr == 0):
#        break

#n = 0
#while n < 10:
#    n = n + 1
#    if (n == 5):
#        continue #quebra o loop, volta a primeira instrução e não faz as próximas #(3, 4, NÃO VAI SER IMPRESSO, 6, 7)
#    print(n)

#n = 0
#while n < 10:
#    n + n + 1
#    if (n % 3 == 0 or n % 3 != 0): #Se o número for divisível por 3, pula a linha #Ambas formas funcionam (== 0, != 0)
#        continue
#    print(n)

#n = 0
#while n < 10:
#    n + n + 1
#    if (n % 2 == 0 or n % 2 != 0):
#        pass #Se não houver instrução, o "pass" vai fazer o interpretador não dar erro, só ignorar e continuar #É utilizado temporariamente para substituir algo que você vá realmente codificar
#    else:
#        print(n)

#Não consegui pensar no if, só no else
#if (True):
#   pass
#else:
#   print(algo)

#n = 1 #INFINITE LOOP!!! :DDDDDDD
#while (n > 0):
#    n = n + 1
#    print(n)
#    print("denovo...")

#print("Execução do for...")
#for i in range(1, 10, 2):
#    print(i)

#print("Execução do while!!!") #prefiro mt mais while...
#x = 1
#while (x < 10):
#    print(x)
#    x = x+2

#n = int(input("Digite o valor de N:"))
#s = 0
#i = 1
#while i <= n:
#    s = s + i
#    i = i + 1
#print(s)
#Entrada 5 #Saída 15 #Acontece 1 + 2 + 3 + 4 + 5 = 15 # Somatório de tudo


while True:
    op = int(input("Insira a operação desejada:\n1)Soma\n2)Subtração\n3)Divisão\n4)Multiplicação\n0)Sair\nDigite sua opção: "))
    if (op == 1):
        v1 = int(input("Insira o primeiro valor: "))
        v2 = int(input("Insira o segundo valor: "))
        resultado = v1 + v2
        print(resultado)
    elif (op == 2):
        v1 = int(input("Insira o primeiro valor: "))
        v2 = int(input("Insira o segundo valor: "))
        resultado = v1 - v2
        print(resultado)
    elif (op == 3):
        v1 = int(input("Insira o primeiro valor: "))
        v2 = int(input("Insira o segundo valor: "))
        resultado = v1 / v2
        print(resultado)
    elif (op == 4):
        v1 = int(input("Insira o primeiro valor: "))
        v2 = int(input("Insira o segundo valor: "))
        resultado = v1 * v2
        print(resultado)
    elif (op == 0):
        break
    else:
        print("Opção inválida!")


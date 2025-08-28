'''
Até 20 kg
Nenhuma taxa é cobrada
Entre 21 kg e 25 kg
Cobrança de taxa de R$ 12,50 por kg adicional
Entre 26 kg e 30 kg
Cobrança de taxa de R$ 32,75 por kg adicional
Acima de 30 kg
Peso não permitido pela empresa
'''

peso = float(input())

if peso <= 20:
    print("0.00")
elif 21 <= peso <= 25:
    taxa = (peso - 20) * 12.50
    print(f"{taxa:.2f}")
elif 26 <= peso <= 30:
    taxa = (peso - 20) * 32.75
    print(f"{taxa:.2f}")
else:
    print("PESO LIMITE EXCEDIDO")
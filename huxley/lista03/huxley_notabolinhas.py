"""notas maiores que 7, "bolinha verde";
notas entre 5 e 7 (inclusive), "bolinha amarela";
notas menores que 5, "bolinha vermelha"."""

nota = float(input())

if nota > 7:
    print("bolinha verde")
elif nota >= 5:
    print("bolinha amarela")
else:
    print("bolinha vermelha")
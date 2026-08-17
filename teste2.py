



idade = int(input("Digite sua idade: "))

if idade < 16:
    print(f"A sua idade é {idade} anos, você não pode votar")
    print("Você só pode começar a votar com 16 anos através do voto facultativo.")
elif idade >=16 and idade <=18:
    print(f"A sua idade é {idade} anos, você está apto a votar facultativamente.")
elif idade > 18 and idade < 70:
    print(f"A sua idade é {idade} anos, você é obrigado a votar.")
else:
    print("Voce é veio pa caraio")
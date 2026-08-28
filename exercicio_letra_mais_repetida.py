
contagem = {}

palavra = input('Digite uma palavra: ').upper().strip()

for l in palavra:
    if l in contagem:
        contagem[l] += 1
    else:
        contagem[l] = 1


maior = max(contagem.values())

mais_repetidas = []
for letra, qtd in contagem.items():
    if qtd == maior:
        mais_repetidas.append(letra)

for l in mais_repetidas:
    print(f"A letra mais repetida foi: {l} ")
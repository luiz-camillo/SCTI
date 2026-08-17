


print("Bem vindo ao programa, para sair digite a palavra \"FIM\"")


while True:
    time = input("Digite o nome do seu time (PARA SAIR DIGITE \"FIM\"): ").upper().strip()
    if time == "FIM":
        print("\nVocê digitou \"FIM\" e optou por finalizar o programa!")
        break
    else:
         vitoria = int(input(f"Digite o número de vitórias do {time}: "))
         empate = int(input(f"Digite o número de empates do {time}: "))
         derrota = int(input(f"Digite o número de derrotas do {time}: "))

         total_pontos = vitoria * 3 + empate

         print(f"O time {time} teve {vitoria} vitória(S) no campeonato, {empate} empate(S) e {derrota} derrota(S), totalizando a somatória de {total_pontos} pontos")

         print("\n")
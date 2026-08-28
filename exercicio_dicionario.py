





dados_aluno = {
    'nome': '',
    'idade': 0,
    'sexo': '',
    'serie': '',
    'notas': [],

}


dados_aluno['nome'] = input('Digite seu nome: ')
dados_aluno['idade'] = int(input('Digite sua idade: '))
dados_aluno['sexo'] = input('Digite seu sexo: ')
dados_aluno['serie'] = input('Digite sua série: ')

nota = 0

while nota > -1:
    nota = int(input('Digite sua nota de 0 a 10 (digite -1 para sair): '))
    if nota >-1 and nota <= 10:
        dados_aluno['notas'].append(nota)

notas_somadas = sum(dados_aluno['notas'])
media = notas_somadas / len(dados_aluno['notas'])
situacao = 'aprovado' if media >= 7 else 'reprovado'

print(f"O aluno {dados_aluno['nome']}, que tem {dados_aluno['idade']} anos, "
      f"matriculado na {dados_aluno['serie']} série, tirou nota média igual a "
      f"{media:.2f} e ficou na situação {situacao}!")



#criação do dicionário
aluno = {}
#entrada de dados
aluno["nome"] = input('digite o nome do aluno: ')
aluno["curso"] = input('digite o curso do aluno: ')
aluno["nota"] = float(input('digite a nota do aluno: '))
#saída de dados
print(f'o nome do aluno é: {aluno['nome']}')
print(f'o curso do aluno é: {aluno['curso']}')

print('aprovado' if aluno['nota'] >=  18 else 'reprovado')


import pandas as pd
import matplotlib.pyplot as plt

# Carregar o CSV existente
df = pd.read_csv("dados_aula_escola.csv")

# Garantir que os dados numéricos estejam no tipo correto
df['Idade'] = pd.to_numeric(df['Idade'], errors='coerce')
df['Nota'] = pd.to_numeric(df['Nota'], errors='coerce')

# Adicionar coluna "situacao" (caso ainda não exista ou precise ser atualizada)
df['situacao'] = df['Nota'].apply(lambda x: 'Aprovado' if x >= 7 else 'Reprovado')

# Carregar e visualizar dados
print("\n5 primeiras linhas:")
print(df.head())

print("\nInformações gerais:")
print(df.info())

print("\nResumo estatístico:")
print(df.describe())

# Filtros e consultas
print("\nAlunos com nota acima de 7:")
print(df[df['Nota'] > 7])

print("\nNome e nota dos alunos do 9º ano:")
print(df[df['ano_Serie'] == '9º'][['Nome', 'Nota']])

print("\nQuantidade de alunos com idade ≥ 14:")
print(df[df['Idade'] >= 14].shape[0])

print("\nAlunos com idade < 10 e nota < 5:")
print(df[(df['Idade'] < 10) & (df['Nota'] < 5)])

# Agrupamentos e estatísticas
media_por_serie = df.groupby('ano_Serie')['Nota'].mean()
print("\nMédia das notas por série:")
print(media_por_serie)

print("\nSérie com maior média de notas:")
print(media_por_serie.idxmax())

print("\nIdade média de alunos com nota > 8:")
print(df[df['Nota'] > 8]['Idade'].mean())

# Ordenação
print("\nAlunos em ordem decrescente de nota:")
print(df.sort_values(by='Nota', ascending=False))

print("\nAlunos mais novos primeiro e, em caso de empate, por nota:")
print(df.sort_values(by=['Idade', 'Nota']))

# Alunos aprovados no 7º ano
print("\nAlunos aprovados no 7º ano:")
print(df[(df['ano_Serie'] == '7º') & (df['situacao'] == 'Aprovado')])

# Maior nota e quem tirou
maior_nota = df['Nota'].max()
print("\nMaior nota e quem tirou:")
print(df[df['Nota'] == maior_nota])

# Quantidade de alunos por série
print("\nQuantidade de alunos por série:")
print(df['ano_Serie'].value_counts())

# Gráfico de barras da média de notas por série
media_por_serie.plot(kind='bar', title='Média de Notas por Série')
plt.xlabel('Série')
plt.ylabel('Nota Média')
plt.tight_layout()
plt.show()

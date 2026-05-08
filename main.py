import pandas as pd
import matplotlib.pyplot as plt

# Leitura do Arquivo
df = pd.read_csv('gastos.csv')

# Mostrar arquivo
print(df)

# Total gasto
total = df['valor'].sum()

print(f'Total Gasto: R$ {total}')

# Agrupando Categorias

categorias = df.groupby('categoria')['valor'].sum()

print ('\nGastos por categoria:')
print(categorias)

# Dia do gasto + Categoria

print(df[['data','valor']])

# Criação do gráfico
categorias.plot(kind='bar')

# Titulo
plt.title('Gastos por categoria')

# Nome eixo X
plt.xlabel('Categoria')

# Nome eixo Y
plt.ylabel('Valor')

# Salvar gráfico

plt.savefig('grafico.png')

# Mostrar gráfico

plt.show()

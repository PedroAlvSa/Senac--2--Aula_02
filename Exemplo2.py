import pandas as pd

df = pd.read_excel('./Aula02/vendas_eletronicos.xlsx')
print(df.head(10))

# Maior valor
print(df['Faturamento Total (R$)'].max())

# Menor Valor
print(df['Faturamento Total (R$)'].min())

# Totaliza a série
print(df['Faturamento Total (R$)'].sum())

# Média dos valores
print(df['Faturamento Total (R$)'].sum())

# Filtrando os valores acima da média
media = df['Faturamento Total (R$)'].mean()
print(df[df['Faturamento Total (R$)'] > media])
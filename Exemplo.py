import pandas as pd 

data = {
    'Nome': ['Maria', 'João', 'Isabela'],
    'Idade': [20, 42, 39],
    'Gênero': ['F', 'M', 'F'],
    'Altura': [1.65, 1.74, 1.8]
}

# print(data)

df = pd.DataFrame(data)

# print(df)
# print(df['Nome'])
# print(df['Altura'])

print(f'A Variável: \n{df["Nome"]} \né Qualitativa Nominal')
print()
print(f'A Variável: \n{df["Idade"]} \né Quantitativa Discreta')
print()
print(f'A Variável: \n{df["Gênero"]} \né Qualitativa Nominal')
print()
print(f'A Variável: \n{df["Altura"]} \né Quantitativa Contínua')

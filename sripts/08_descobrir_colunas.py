import pandas as pd

print("Lendo o arquivo...")

# Lendo as 5 primeiras linhas
df = pd.read_csv('../Base_DP_senasp.csv', sep=';', encoding='latin1', nrows=5)

print("\n--- LISTA DE COLUNAS ---")
# Transformando as colunas numa lista simples e imprimindo de uma vez só
lista_de_colunas = df.columns.tolist()
print(lista_de_colunas)
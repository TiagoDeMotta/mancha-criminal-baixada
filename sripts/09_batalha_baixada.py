import pandas as pd
import matplotlib.pyplot as plt
import os

print("1. Lendo a base de dados do SINESP...")
df = pd.read_csv('../Base_DP_senasp.csv', sep=';', encoding='latin1')

print("2. Mapeando as Delegacias por Municipio...")
def mapear_municipio(cisp):
    if cisp in [59, 60, 61, 62]:
        return 'Duque de Caxias'
    elif cisp in [52, 53, 56, 58]:
        return 'Nova Iguaçu'
    elif cisp == 54:
        return 'Belford Roxo'
    elif cisp == 64:
        return 'São João de Meriti'
    else:
        return 'Outro'

df['Municipio'] = df['cisp'].apply(mapear_municipio)

print("3. Filtrando a Baixada Fluminense...")
df_baixada = df[df['Municipio'] != 'Outro']

# Somando os Homicidios Dolosos por Municipio
df_comparativo = df_baixada.groupby('Municipio')['hom_doloso'].sum().reset_index()
df_comparativo = df_comparativo.sort_values(by='hom_doloso', ascending=False)
df_comparativo.set_index('Municipio', inplace=True)

print("\n🚨 RANKING DE HOMICIDIOS DA BAIXADA 🚨")
print(df_comparativo)
print("-" * 50)

print("4. Desenhando o Grafico Comparativo...")
if not os.path.exists('../img'):
    os.makedirs('../img')

cores = ['#8b0000', '#555555', '#777777', '#999999']
ax = df_comparativo.plot(kind='bar', figsize=(10, 6), color=cores, legend=False)

plt.title('Batalha da Baixada: Homicídios Dolosos Absolutos', fontsize=14, fontweight='bold', pad=20)
plt.ylabel('Total de Homicidios', fontsize=12, fontweight='bold')
plt.xlabel('Municipio', fontsize=12, fontweight='bold')
plt.xticks(rotation=0, fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('img/batalha_baixada.png', dpi=300)

print("SUCESSO! Grafico salvo na pasta 'img' e abrindo na tela!")
plt.show()
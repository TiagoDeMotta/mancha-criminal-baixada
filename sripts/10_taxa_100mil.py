import pandas as pd
import matplotlib.pyplot as plt
import os

print("1. Lendo os dados absolutos...")
df = pd.read_csv('../Base_DP_senasp.csv', sep=';', encoding='latin1')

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
df_baixada = df[df['Municipio'] != 'Outro']

# Agrupando os homicídios absolutos
df_comparativo = df_baixada.groupby('Municipio')['hom_doloso'].sum().reset_index()

print("2. Aplicando a População (Censo IBGE 2022)...")
populacao = {
    'Duque de Caxias': 808161,
    'Nova Iguaçu': 705149,
    'Belford Roxo': 483087,
    'São João de Meriti': 440962
}
df_comparativo['Populacao'] = df_comparativo['Municipio'].map(populacao)

print("3. Calculando a Taxa por 100 mil habitantes...")
df_comparativo['Taxa_100mil'] = (df_comparativo['hom_doloso'] / df_comparativo['Populacao']) * 100000

# Ordenando pela verdadeira taxa de perigo
df_comparativo = df_comparativo.sort_values(by='Taxa_100mil', ascending=False)
df_comparativo.set_index('Municipio', inplace=True)

print("\n🚨 A VERDADEIRA MANCHA: TAXA POR 100 MIL HABITANTES 🚨")
print(df_comparativo[['hom_doloso', 'Populacao', 'Taxa_100mil']])
print("-" * 50)

print("4. Gerando o Gráfico Definitivo...")
if not os.path.exists('../img'):
    os.makedirs('../img')

cores = ['#8b0000', '#cc0000', '#ff4d4d', '#ff9999']
ax = df_comparativo['Taxa_100mil'].plot(kind='bar', figsize=(10, 6), color=cores)

plt.title('Risco Real: Homicídios por 100 mil Habitantes na Baixada', fontsize=14, fontweight='bold', pad=20)
plt.ylabel('Taxa por 100k habitantes', fontsize=12, fontweight='bold')
plt.xlabel('Município', fontsize=12, fontweight='bold')
plt.xticks(rotation=0, fontsize=11)
plt.grid(axis='y', linestyle='--', alpha=0.5)

plt.tight_layout()
plt.savefig('img/taxa_baixada.png', dpi=300)

print("SUCESSO! Gráfico da Taxa salvo na pasta 'img'!")
plt.show()
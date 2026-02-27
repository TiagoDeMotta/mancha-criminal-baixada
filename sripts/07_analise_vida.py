import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

print("1. Extraindo dados de Crimes contra a Vida...")
conexao = sqlite3.connect('../dados_seguranca_caxias.db')
query_sql = "SELECT cisp AS Delegacia, SUM(hom_doloso) AS Homicidios, SUM(latrocinio) AS Latrocinios FROM crimes_caxias_oficial GROUP BY cisp ORDER BY Homicidios DESC"

df_vida = pd.read_sql_query(query_sql, conexao)
conexao.close()

print("2. Tratando os dados...")
legendas_dp = {
59: '59 DP (Centro/S. Luiz)',
60: '60 DP (C. Eliseos)',
62: '62 DP (Imbarie)',
61: '61 DP (Xerem)'
}
df_vida['Delegacia'] = df_vida['Delegacia'].map(legendas_dp)
df_vida.set_index('Delegacia', inplace=True)

print("\n🚨 MORTES VIOLENTAS POR REGIÃO (Histórico Total) 🚨")
print("-" * 55)
print(df_vida)
print("-" * 55)

print("3. Gerando o Gráfico...")

cores = ['#2f4f4f', '#800080']
ax = df_vida.plot(kind='bar', figsize=(12, 6), color=cores, width=0.7)

plt.title('Crimes contra a Vida: Homicídios e Latrocínios em Caxias', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Área de Policiamento (CISP)', fontsize=12, fontweight='bold')
plt.ylabel('Total de Ocorrências Históricas', fontsize=12, fontweight='bold')
plt.xticks(rotation=0, fontsize=10)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend(['Homicídio Doloso', 'Latrocínio (Roubo c/ Morte)'], fontsize=11)

plt.tight_layout()
plt.savefig('img/mancha_vida_barras.png', dpi=300)

print("SUCESSO! Gráfico salvo na pasta 'img' e abrindo na tela!")
plt.show()


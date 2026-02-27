import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import os

print("1. Preparando o ambiente...")
if not os.path.exists('../img'):
    os.makedirs('../img')

print("2. Extraindo os dados do SQL...")
conexao = sqlite3.connect('../dados_seguranca_caxias.db')
query_sql = """
SELECT
cisp AS Delegacia,
SUM(roubo_veiculo) AS Roubo_Veiculos,
SUM(roubo_transeunte) AS Roubo_Pedestres
FROM crimes_caxias_oficial
GROUP BY cisp
ORDER BY Roubo_Veiculos DESC
"""
df = pd.read_sql_query(query_sql, conexao)
conexao.close()

print("3. Tratando os dados para o grafico...")
legendas_dp = {
59: '59 DP (Centro/S. Luiz)',
60: '60 DP (C. Elíseos)',
62: '62 DP (Imbariê)',
61: '61 DP (Xerém)'
}
df['Delegacia'] = df['Delegacia'].map(legendas_dp)
df.set_index('Delegacia', inplace=True)

print("4. Desenhando a Mancha Criminal...")

cores = ['#8b0000', '#1f77b4']
ax = df.plot(kind='bar', figsize=(12, 6), color=cores, width=0.7)
plt.title('Mancha Criminal: Roubo de Veículos vs Pedestres em Duque de Caxias', fontsize=16, fontweight='bold', pad=20)
plt.xlabel('Área de Policiamento (CISP)', fontsize=12, fontweight='bold')
plt.ylabel('Total de Ocorrências Históricas', fontsize=12, fontweight='bold')
plt.xticks(rotation=0, fontsize=10)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend(['Roubo de Veículos', 'Roubo a Pedestres'], fontsize=11)
plt.tight_layout()
plt.savefig('img/mancha_criminal_barras.png', dpi=300)

print("SUCESSO! Gráfico salvo na pasta 'img' e abrindo na tela!")
plt.show()

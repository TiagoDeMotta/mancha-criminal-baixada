import sqlite3
import pandas as pd

print("Iniciando a investigação no Banco de Dados...\n")

conexao = sqlite3.connect('../dados_seguranca_caxias.db')
query_sql = """
SELECT
cisp AS Delegacia,
SUM(roubo_veiculo) AS Total_Roubo_Veiculos,
SUM(roubo_transeunte) AS Total_Roubo_Pedestres
FROM crimes_caxias_oficial
GROUP BY cisp
ORDER BY Total_Roubo_Veiculos DESC
"""
df_resultado = pd.read_sql_query(query_sql, conexao)
conexao.close()

print("🚨 RANKING DE CRIMINALIDADE POR DELEGACIA (CAXIAS) 🚨")
print("-" * 55)
print(df_resultado)
print("-" * 55)
print("\nLegenda de Áreas:")
print("59 DP - Centro / Vila São Luiz")
print("60 DP - Campos Elíseos / Saracuruna")
print("61 DP - Xerém")
print("62 DP - Imbariê")

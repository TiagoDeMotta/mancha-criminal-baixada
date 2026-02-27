import pandas as pd
import sqlite3

print("1. Lendo o arquivo gigante do ISP...")

df_isp = pd.read_csv('../BaseDPEvolucaoMensalCisp.csv', sep=';', encoding='latin1')

print("2. Filtrando APENAS as delegacias de Duque de Caxias...")

df_caxias = df_isp[df_isp['cisp'].isin([59, 60, 61, 62])]

print("3. Conectando ao Banco de Dados...")
conexao = sqlite3.connect('../dados_seguranca_caxias.db')

print("4. Injetando os dados no SQL...")
df_caxias.to_sql('crimes_caxias_oficial', conexao, if_exists='replace', index=False)

conexao.close()
qtd_linhas = len(df_caxias)
print(f"SUCESSO ABSOLUTO! {qtd_linhas} registros oficiais de Caxias foram salvos no seu Banco de Dados!")
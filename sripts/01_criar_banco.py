import sqlite3

conexao = sqlite3.connect('../dados_seguranca_caxias.db')
cursor = conexao.cursor()

comando_sql = "CREATE TABLE IF NOT EXISTS ocorrencias (id INTEGER PRIMARY KEY AUTOINCREMENT, delegacia_cisp TEXT, bairro TEXT, tipo_crime TEXT, data_ocorrencia DATE, quantidade INTEGER)"

cursor.execute(comando_sql)
conexao.commit()
conexao.close()

print("Banco criado com sucesso!")
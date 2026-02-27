import sqlite3
conexao = sqlite3.connect('../dados_seguranca_caxias.db')
cursor = conexao.cursor()
dados_caxias = [
('59 DP', 'Centro', 'Roubo de Veiculo', '2026-01-10', 5),
('59 DP', 'Vila Sao Luiz', 'Furto a Transeunte', '2026-01-12', 12),
('60 DP', 'Campos Eliseos', 'Roubo de Carga', '2026-01-15', 3),
('62 DP', 'Imbariê', 'Letalidade Violenta', '2026-01-20', 1)
]
comando_sql = "INSERT INTO ocorrencias (delegacia_cisp, bairro, tipo_crime, data_ocorrencia, quantidade) VALUES (?, ?, ?, ?, ?)"
cursor.executemany(comando_sql, dados_caxias)
conexao.commit()
conexao.close()

print("Dados criminais inseridos com sucesso na base!")

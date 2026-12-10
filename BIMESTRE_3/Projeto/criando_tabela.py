import os
import sqlite3

# Pega o caminho exato da pasta onde este script está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))

# Substitua "agenda.db" pelo nome real do seu arquivo de banco
caminho_banco = os.path.join(pasta_atual, "agenda.db")

conn = sqlite3.connect(caminho_banco)
cursor = conn.cursor()

# Remove a tabela antiga (caso exista sem autoincrement ou com colunas erradas)
cursor.execute("DROP TABLE IF EXISTS avaliacao")

# Cria a tabela novamente com a estrutura correta
cursor.execute("""
    CREATE TABLE avaliacao (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nota REAL NOT NULL,
        id_profissional INTEGER NOT NULL,
        id_cliente INTEGER NOT NULL
    )
""")

conn.commit()
conn.close()
print(f"Tabela 'avaliacao' criada com sucesso em: {caminho_banco}")
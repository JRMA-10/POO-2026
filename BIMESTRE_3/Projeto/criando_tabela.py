import os
import sqlite3

# Pega o caminho exato da pasta onde este script está salvo
pasta_atual = os.path.dirname(os.path.abspath(__file__))

# Substitua "agenda.db" pelo nome real do seu arquivo de banco
caminho_banco = os.path.join(pasta_atual, "agenda.db")

conn = sqlite3.connect(caminho_banco)
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS avaliacao (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nota REAL NOT NULL,
        id_profissional INTEGER NOT NULL,
        id_cliente INTEGER NOT NULL,
        id_horario INTEGER NOT NULL UNIQUE,
        FOREIGN KEY (id_profissional) REFERENCES profissional(id),
        FOREIGN KEY (id_cliente) REFERENCES cliente(id),
        FOREIGN KEY (id_horario) REFERENCES horario(id)
    )
""")

conn.commit()
conn.close()
print(f"Tabela 'avaliacao' criada com sucesso em: {caminho_banco}")
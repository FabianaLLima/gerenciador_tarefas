import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Criar tabela tarefas
cursor.execute('''
CREATE TABLE IF NOT EXISTS tarefas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    titulo TEXT NOT NULL,
    descricao TEXT,
    data TEXT
)
''')

conn.commit()
conn.close()
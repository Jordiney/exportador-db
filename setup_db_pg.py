import psycopg2
from config import DB_CONFIG

# 1) Conectar ao PostgreSQL
conn = psycopg2.connect(**DB_CONFIG)
cur = conn.cursor()

# 2) Criar tabela (se não existir)
cur.execute("""
CREATE TABLE IF NOT EXISTS minha_tabela (
    id SERIAL PRIMARY KEY,
    data_referencia DATE NOT NULL,
    nome TEXT,
    valor NUMERIC
);
""")

# 3) Inserir dados de exemplo
rows = [
    ("2025-08-20", "Alpha", 10.5),
    ("2025-08-22", "Beta",  21.0),
    ("2025-08-25", "Gamma", 15.7),
]

cur.executemany(
    "INSERT INTO minha_tabela (data_referencia, nome, valor) VALUES (%s, %s, %s)",
    rows
)

conn.commit()
cur.close()
conn.close()
print("Banco PostgreSQL pronto com dados de exemplo!")

import psycopg2
import pandas as pd
from pathlib import Path
from config import DB_CONFIG

ARQUIVO_SAIDA = Path("dados_exportados.xlsx")

# 1) Conectar
conn = psycopg2.connect(**DB_CONFIG)

# 2) Ler tudo da tabela
df = pd.read_sql_query("SELECT * FROM minha_tabela", conn)

conn.close()

# 3) Garantir formato de data
if "data_referencia" in df.columns:
    df["data_referencia"] = pd.to_datetime(df["data_referencia"], errors="coerce")
    df = df.sort_values("data_referencia")

# 4) Exportar
df.to_excel(ARQUIVO_SAIDA, index=False)

print(f"Exportação concluída! Salvo em {ARQUIVO_SAIDA.resolve()}")

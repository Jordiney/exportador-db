import psycopg2
import pandas as pd
from pathlib import Path
from config import DB_CONFIG

ARQUIVO_SAIDA = Path("dados_exportados.xlsx")

# 1) Conectar e puxar dados do banco
with psycopg2.connect(**DB_CONFIG) as conn:
    df_novos = pd.read_sql_query("SELECT * FROM minha_tabela", conn)

df_novos["data_referencia"] = pd.to_datetime(df_novos["data_referencia"], errors="coerce")

# 2) Ler Excel existente
if ARQUIVO_SAIDA.exists():
    df_existente = pd.read_excel(ARQUIVO_SAIDA)
    df_existente["data_referencia"] = pd.to_datetime(df_existente["data_referencia"], errors="coerce")
else:
    df_existente = pd.DataFrame(columns=df_novos.columns)

# 3) Concatenar
df_final = pd.concat([df_existente, df_novos], ignore_index=True)

# 4) Remover duplicados
df_final = df_final.drop_duplicates(subset=["data_referencia"], keep="first")

# 5) Ordenar
df_final = df_final.sort_values("data_referencia")

# 6) Salvar Excel
df_final.to_excel(ARQUIVO_SAIDA, index=False)

print(f"Planilha atualizada! Total de linhas: {len(df_final)}")

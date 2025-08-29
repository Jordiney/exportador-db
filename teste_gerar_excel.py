import pandas as pd
from pathlib import Path
import numpy as np
from datetime import datetime, timedelta

# Gerar dados de exemplo
np.random.seed(42)  # Para reprodutibilidade

# Criar datas de exemplo (últimos 30 dias)
datas = [datetime.now() - timedelta(days=i) for i in range(30, 0, -1)]

# Gerar dados de exemplo
dados = {
    'id': range(1, 31),
    'data_referencia': datas,
    'nome': [f'Produto_{i:02d}' for i in range(1, 31)],
    'valor': np.random.uniform(10, 100, 30).round(2),
    'categoria': np.random.choice(['A', 'B', 'C'], 30),
    'ativo': np.random.choice([True, False], 30)
}

# Criar DataFrame
df = pd.DataFrame(dados)

# Converter data para datetime
df['data_referencia'] = pd.to_datetime(df['data_referencia'])

# Ordenar por data
df = df.sort_values('data_referencia')

# Salvar em Excel
arquivo_saida = Path("dados_exportados.xlsx")
df.to_excel(arquivo_saida, index=False, sheet_name='Dados_Exportados')

print(f"✅ Planilha de teste gerada com sucesso!")
print(f"📁 Arquivo: {arquivo_saida.resolve()}")
print(f"📊 Total de registros: {len(df)}")
print(f"📅 Período: {df['data_referencia'].min().strftime('%d/%m/%Y')} a {df['data_referencia'].max().strftime('%d/%m/%Y')}")
print(f"💰 Valor médio: R$ {df['valor'].mean():.2f}")
print(f"📈 Valor máximo: R$ {df['valor'].max():.2f}")
print(f"📉 Valor mínimo: R$ {df['valor'].min():.2f}")

# Mostrar primeiras linhas
print("\n📋 Primeiras 5 linhas:")
print(df.head().to_string(index=False))

print("\n🎯 Categorias:")
print(df['categoria'].value_counts()) 
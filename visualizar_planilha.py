import pandas as pd
from pathlib import Path

# Ler a planilha
arquivo = Path("dados_exportados.xlsx")

if not arquivo.exists():
    print("❌ Planilha não encontrada!")
    exit(1)

print("📊 VISUALIZANDO PLANILHA GERADA")
print("=" * 50)

# Ler dados
df = pd.read_excel(arquivo)
df['data_referencia'] = pd.to_datetime(df['data_referencia'])

print(f"📁 Arquivo: {arquivo.resolve()}")
print(f"📊 Total de registros: {len(df)}")
print(f"📅 Período: {df['data_referencia'].min().strftime('%d/%m/%Y')} a {df['data_referencia'].max().strftime('%d/%m/%Y')}")
print(f"💰 Valor médio: R$ {df['valor'].mean():.2f}")
print(f"📈 Valor máximo: R$ {df['valor'].max():.2f}")
print(f"📉 Valor mínimo: R$ {df['valor'].min():.2f}")

print("\n📋 ESTRUTURA DOS DADOS:")
print(f"Colunas: {list(df.columns)}")
print(f"Tipos de dados:")
for col in df.columns:
    print(f"  - {col}: {df[col].dtype}")

print("\n🎯 DISTRIBUIÇÃO POR CATEGORIA:")
print(df['categoria'].value_counts())

print("\n✅ STATUS ATIVO/INATIVO:")
print(df['ativo'].value_counts())

print("\n📋 PRIMEIRAS 10 LINHAS:")
print(df.head(10).to_string(index=False))

print("\n📋 ÚLTIMAS 5 LINHAS:")
print(df.tail(5).to_string(index=False))

print("\n📈 RESUMO ESTATÍSTICO DOS VALORES:")
print(df['valor'].describe())

print("\n✅ PLANILHA PRONTA PARA USO!")
print("💡 Você pode abrir o arquivo 'dados_exportados.xlsx' no Excel ou Google Sheets") 
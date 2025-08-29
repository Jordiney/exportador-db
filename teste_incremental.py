import pandas as pd
from pathlib import Path
import numpy as np
from datetime import datetime, timedelta

# Ler planilha existente
arquivo_existente = Path("dados_exportados.xlsx")

if arquivo_existente.exists():
    print("📖 Lendo planilha existente...")
    df_existente = pd.read_excel(arquivo_existente)
    df_existente['data_referencia'] = pd.to_datetime(df_existente['data_referencia'])
    print(f"📊 Registros existentes: {len(df_existente)}")
else:
    print("❌ Planilha não encontrada. Execute primeiro o teste_gerar_excel.py")
    exit(1)

# Gerar novos dados (próximos 5 dias)
ultima_data = df_existente['data_referencia'].max()
novas_datas = [ultima_data + timedelta(days=i) for i in range(1, 6)]

# Gerar novos dados
novos_dados = {
    'id': range(len(df_existente) + 1, len(df_existente) + 6),
    'data_referencia': novas_datas,
    'nome': [f'Novo_Produto_{i:02d}' for i in range(1, 6)],
    'valor': np.random.uniform(50, 150, 5).round(2),
    'categoria': np.random.choice(['A', 'B', 'C'], 5),
    'ativo': np.random.choice([True, False], 5)
}

df_novos = pd.DataFrame(novos_dados)
df_novos['data_referencia'] = pd.to_datetime(df_novos['data_referencia'])

print(f"🆕 Novos registros a adicionar: {len(df_novos)}")

# Concatenar dados existentes + novos
df_final = pd.concat([df_existente, df_novos], ignore_index=True)

# Remover duplicatas por data_referencia (se houver)
df_final = df_final.drop_duplicates(subset=['data_referencia'], keep='first')

# Ordenar por data
df_final = df_final.sort_values('data_referencia')

# Salvar planilha atualizada
arquivo_saida = Path("dados_exportados.xlsx")
df_final.to_excel(arquivo_saida, index=False, sheet_name='Dados_Exportados')

print(f"✅ Planilha atualizada com sucesso!")
print(f"📁 Arquivo: {arquivo_saida.resolve()}")
print(f"📊 Total de registros: {len(df_final)}")
print(f"📅 Período: {df_final['data_referencia'].min().strftime('%d/%m/%Y')} a {df_final['data_referencia'].max().strftime('%d/%m/%Y')}")

# Mostrar novos registros adicionados
print("\n🆕 Novos registros adicionados:")
print(df_novos.to_string(index=False))

print("\n📈 Estatísticas atualizadas:")
print(f"💰 Valor médio: R$ {df_final['valor'].mean():.2f}")
print(f"📈 Valor máximo: R$ {df_final['valor'].max():.2f}")
print(f"📉 Valor mínimo: R$ {df_final['valor'].min():.2f}")

print("\n🎯 Distribuição por categoria:")
print(df_final['categoria'].value_counts()) 
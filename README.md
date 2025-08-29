# Exportador de Banco de Dados PostgreSQL para Excel

Este projeto permite exportar dados de um banco PostgreSQL para arquivos Excel (.xlsx) de forma simples e eficiente.

## Funcionalidades

- **Exportação Completa**: Exporta todos os dados de uma tabela para Excel
- **Exportação Incremental**: Adiciona novos dados a um arquivo Excel existente
- **Configuração Flexível**: Configuração de conexão com banco de dados via arquivo config.py
- **Tratamento de Datas**: Conversão automática e ordenação por data de referência
- **Remoção de Duplicatas**: Evita registros duplicados na exportação incremental

## Pré-requisitos

- Python 3.8+
- PostgreSQL instalado e rodando
- Acesso ao banco de dados com permissões de leitura

## Instalação

1. Clone o repositório:
```bash
git clone https://github.com/Jordiney/exportador-db.git
cd exportador-db
```

2. Instale as dependências:
```bash
pip install -r requirements.txt
```

## Configuração

Edite o arquivo `config.py` com as informações do seu banco de dados:

```python
DB_CONFIG = {
    "host": "localhost",      # IP do servidor PostgreSQL
    "port": 5432,            # Porta do PostgreSQL
    "dbname": "meu_banco",   # Nome do banco de dados
    "user": "admin",         # Usuário do banco
    "password": "admin"      # Senha do usuário
}
```

## Uso

### 1. Configurar o Banco de Dados (Opcional)

Se você quiser usar os dados de exemplo:

```bash
python setup_db_pg.py
```

Este script criará uma tabela `minha_tabela` com dados de exemplo.

### 2. Exportação Completa

Para exportar todos os dados de uma tabela:

```bash
python exportar_tudo_pg.py
```

### 3. Exportação Incremental

Para adicionar novos dados a um arquivo Excel existente:

```bash
python exportar_incremental_pg.py
```

## Arquivos Gerados

- `dados_exportados.xlsx`: Arquivo Excel com os dados exportados

## Estrutura do Projeto

```
exportador-db/
├── config.py                    # Configuração do banco de dados
├── setup_db_pg.py              # Script para configurar banco de exemplo
├── exportar_tudo_pg.py         # Exportação completa
├── exportar_incremental_pg.py  # Exportação incremental
├── requirements.txt            # Dependências Python
├── README.md                   # Este arquivo
└── dados_exportados.xlsx       # Arquivo de saída (gerado automaticamente)
```

## Dependências

- `pandas`: Manipulação de dados
- `psycopg2-binary`: Conexão com PostgreSQL
- `openpyxl`: Geração de arquivos Excel
- `numpy`: Operações numéricas
- `python-dateutil`: Tratamento de datas

## Personalização

Para usar com suas próprias tabelas, modifique as queries SQL nos arquivos:
- `exportar_tudo_pg.py` (linha 11)
- `exportar_incremental_pg.py` (linha 8)

## Suporte

Para dúvidas ou problemas, abra uma issue no repositório.

## Licença

Este projeto está sob licença MIT.
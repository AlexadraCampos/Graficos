import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

NOME_ARQUIVO_SQLITE = 'dados_vendas.db'

# Apaga o arquivo sqlite caso já existir, para não fazer o INSERT novamente
if os.path.exists(NOME_ARQUIVO_SQLITE):
  print(f'Arquivo "{NOME_ARQUIVO_SQLITE}" já existia. Apagando.')
  os.remove(NOME_ARQUIVO_SQLITE)

# Conexão com o banco de dados SQLite
conexao = sqlite3.connect("dados_vendas.db")
cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE vendas1 (
 id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
 data_venda DATE,
 produto TEXT,
 categoria TEXT,
 valor_venda REAL
)
''')

# Inserção de dados na tabela (caso já não existam)
cursor.execute('''
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
('2024-01-05', 'Celular', 'Eletrônicos', 1500.00),
('2024-02-10', 'Camisa', 'Roupas', 350.00),
('2024-03-20', 'Caixinha de Música JBL', 'Eletrônicos', 800.00),
('2024-04-02', 'Conjunto saia e blusa', 'Roupas', 400.00),
('2024-05-05', 'Fallen Lauren Kate', 'Livros', 150.00),
('2024-06-10', 'Tablet fire HD 8', 'Eletrônicos', 739.00),
('2024-07-20', 'Paletó', 'Roupas', 600.00),
('2024-08-25', 'Mesa Digitalizadora', 'Eletrônicos', 700.00),
('2024-09-30', '25 GIBIS TURMA da MÔNICA NOVOS e SEM REPETIÇÃO', 'Livros', 300.00),
('2024-10-05', 'Casaco Loviton', 'Roupas', 450.00),
('2024-11-15', 'Teclado Mecânico', 'Eletrônicos', 900.00),
('2024-12-20', 'Clean code', 'Livros', 250.00);
''')

conexao.commit()

# DataFrame com os dados das vendas
df_vendas = pd.read_sql_query("SELECT * FROM vendas1", conexao)

# Converter a coluna de data para o tipo datetime, e depois formatá-la
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
df_vendas['data_venda'] = df_vendas['data_venda'].dt.strftime('%Y-%m')

# Gráfico: Vendas Mensais por categoria
plt.figure(figsize=(10, 6))
sns.lineplot(data=df_vendas, x='data_venda', y='valor_venda', marker='o', color='b')

# Adiciona texto aos pontos do gráfico
for i in range(len(df_vendas)):
  plt.text(
    df_vendas['data_venda'][i],
    df_vendas['valor_venda'][i],
    df_vendas['categoria'][i],
    fontsize=9,
    ha='left',
    va='bottom',
    rotation=45
  )

# Exibe o gráfico
plt.title('Vendas mensais por categoria ao longo do ano')
plt.xlabel('Mês')
plt.ylabel('Valor da Venda')
plt.xticks(rotation=70)
plt.grid(True)
plt.tight_layout()
plt.show()

# Fechando a conexão com o banco de dados
conexao.close()
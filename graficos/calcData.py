import pandas as pd

# Caminho do arquivo CSV
arquivo = "../results/limit_100/ConcurrentFutures1_limit_100_execucoes_10_TP_8.csv"

# Lê o CSV
df = pd.read_csv(arquivo)

# Escolha a coluna numérica
coluna = "Tempo (s)"

# Remove valores nulos
dados = df[coluna].dropna()

# Cálculos
media = dados.mean()
mediana = dados.median()
desvio_padrao = dados.std()

# Resultados
print(f"Média: {media}")
print(f"Mediana: {mediana}")
print(f"Desvio padrão: {desvio_padrao}")
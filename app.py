import pandas as pd

# Lê o arquivo diretamente da mesma pasta onde está o app.py
# Se o arquivo estiver em outra pasta, ajuste o caminho (ex: "dados_ficticios.csv/dados_ficticios.csv")
df = pd.read_csv(r"dados.csv\dados_ficticios.csv", index_col=0)

# DataFrames filtrados
df_maior_40 = df[df["idade"] > 40]
df_renda_5k = df[df["renda"] > 5000]
df_renda_15k = df[df["renda"] > 15000]
df_todos_criterios = df[(df["idade"] > 40) & (df["renda"] > 15000)]

print("=== DATAFRAME: IDADE > 40 ===")
print(df_maior_40)

print("\n=== DATAFRAME: RENDA > 5.000 ===")
print(df_renda_5k)

print("\n=== DATAFRAME: RENDA > 15.000 ===")
print(df_renda_15k)

print("\n=== DATAFRAME: TODOS OS CRITÉRIOS (IDADE > 40 E RENDA > 15.000) ===")
print(df_todos_criterios)

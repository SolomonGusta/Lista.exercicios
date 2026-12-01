import pandas as pd

# Lê o arquivo CSV
df = pd.read_csv(r"dados.csv\dados_ficticios.csv", index_col=0)


# Função para identificar gênero pelo nome
def identificar_genero(nome):
    nome = nome.strip().split()[0].lower()

    nomes_femininos = [
        "ana",
        "maria",
        "beatriz",
        "julia",
        "juliana",
        "fernanda",
        "carolina",
        "patricia",
        "camila",
        "amanda",
        "mariana",
        "gabriela",
        "leticia",
    ]

    nomes_masculinos = [
        "joao",
        "pedro",
        "carlos",
        "gustavo",
        "lucas",
        "gabriel",
        "rafael",
        "marcos",
        "paulo",
        "felipe",
        "bruno",
        "andre",
        "ricardo",
    ]

    if nome in nomes_femininos:
        return "👩"
    elif nome in nomes_masculinos:
        return "👨"
    else:
        return "👤"


# Criando os DataFrames filtrados
df_maior_40 = df[df["idade"] > 40]
df_renda_5k = df[df["renda"] > 5000]
df_renda_15k = df[df["renda"] > 15000]

df_todos_criterios = df[(df["idade"] > 40) & (df["renda"] > 15000)]


# Função para exibir os dados conforme o formato escolhido
def exibir_dados(tabela, formato):
    if formato == "tabela":
        print()
        print(tabela.to_string())
    else:
        for _, pessoa in tabela.iterrows():
            genero = identificar_genero(pessoa["nome"])

            print("\n" + "=" * 45)
            print(f"{genero} Nome: {pessoa['nome']}")
            print(f"🎂 Idade: {pessoa['idade']} anos")
            print(f"📍 Endereço: {pessoa['endereco']}")
            print(f"📧 E-mail: {pessoa['email']}")
            print(f"💰 Renda: R$ {pessoa['renda']:,.2f}")

    print("\nQuantidade de pessoas:", len(tabela))


# Pergunta ao usuário como deseja visualizar
while True:
    escolha = input("Deseja mostrar como 'fixa' ou 'tabela'? ").strip().lower()
    if escolha in ["fixa", "tabela"]:
        break
    print("❌ Opção inválida! Digite apenas 'fixa' ou 'tabela'.\n")

# Exibindo os resultados
print("\n👥 === DATAFRAME: IDADE MAIOR QUE 40 ===")
exibir_dados(df_maior_40, escolha)

print("\n💰 === DATAFRAME: RENDA MAIOR QUE R$ 5.000 ===")
exibir_dados(df_renda_5k, escolha)

print("\n💰 === DATAFRAME: RENDA MAIOR QUE R$ 15.000 ===")
exibir_dados(df_renda_15k, escolha)

print("\n🔎 === IDADE MAIOR QUE 40 E RENDA MAIOR QUE R$ 15.000 ===")
exibir_dados(df_todos_criterios, escolha)

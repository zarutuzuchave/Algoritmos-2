# Questão 2: Cadastro em Dicionário e Gravação em Arquivo

# Crie um programa em Python que permita ao usuário cadastrar produtos em um
# dicionário e, ao final, salve os dados em um arquivo de texto.

# Pergunte ao usuário quantos produtos (X) ele deseja cadastrar.

# Utilize um laço for para solicitar, para cada produto, o nome, o preço (float)
# e a quantidade (int), armazenando-os em um dicionário aninhado no formato:

# produtos = {
#     "Teclado": {"preco": 150.0, "quantidade": 5},
#     "Mouse": {"preco": 80.0, "quantidade": 10}
# }
# Após encerrar o cadastro, percorra o dicionário em ordem alfabética pelo nome (sorted()) e 
# grave os dados em um arquivo chamado produtos.txt (utilizando encoding='utf-8'), um produto por linha, 
# no formato: 
# Mouse;80.00;10
# Teclado;150.00;5

def cadastrar():
    produtos = {}
    qtd = int(input("Quantas produtos deseja cadastrar: "))
    for _ in range(qtd):
        nome = input("Digite o nome do produto: ")
        Preco = float(input("Digite o preço do produto: "))
        qtds = int(input("Digite a quantidade do produto: "))

        produtos[nome] = {
            "Preço": Preco,
            "Quantidade": qtds
        }
    produtos_cad = sorted(produtos.items())

    with open("produtos.txt","w",encoding="utf-8") as arquivo:
        for produto, ordem in  produtos_cad:
            arquivo.write(f"{produto};{ordem['Preço']};{ordem['Quantidade']}\n")

cadastrar()
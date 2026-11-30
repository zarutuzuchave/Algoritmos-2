import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTE = os.path.join(PASTA, "cliente.txt")

def cadastrar():
    if not os.path.exists(ARQUIVO_CLIENTE):
        print("Arquivo não encontrado.")
    else:
        with open(ARQUIVO_CLIENTE, "a", encoding="utf-8") as arquivo:
            cod_cli = int(input("Digite o código do cliente: "))
            nome = input("Digite o nome do cliente: ")
            endereco = input("Digite o endereço do cliente: ")
            fone = input("Digite o telefone do cliente: ")

            arquivo.write(f"{cod_cli},{nome},{endereco},{fone}\n")
            print("Cliente cadastrado com sucesso.")

cadastrar() 
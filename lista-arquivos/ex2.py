# 2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.
import os 

def cadastrar():
    if not os.path.exists("clientes.csv"):
        print("Arquivo não encontrado.")
    else:
        with open("clientes.csv", "a") as arquivo:
            cod_cli = input("Digite o código do cliente: ")
            nome = input("Digite o nome do cliente: ")
            endereco = input("Digite o endereço do cliente: ")
            fone = input("Digite o telefone do cliente: ")

            arquivo.write(f"{cod_cli},{nome},{endereco},{fone}\n")
            print("Cliente cadastrado com sucesso.")
cadastrar()
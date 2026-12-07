# 2 - Faça um programa para cadastrar clientes no arquivo criado no Exercício 1.
import os
def cadastrar():
    if not os.path.exists("clientes.txt"):
        print("Arquivo não existe")
    else:    
        with open("clientes.txt","a",encoding="utf-8")as arquivo:
            Cod_Cli = int(input("Digite o Código do cliente: "))
            Nome = input("Digite o Nome do cliente: ")
            Endereco = input("Digite o Endereço do cliente: ")
            Fone= int(input("Digite o Fone do cliente: "))

            arquivo.write(f"{Cod_Cli},{Nome},{Endereco},{Fone}\n")
        print("Cadastrado com Sucesso")
cadastrar() 
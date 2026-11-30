# 1 - Faça um programa para criar os arquivos a seguir:
# Clientes: Cod_Cli, Nome, Endereco, Fone
# Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli
import os

def criar_arquivos():
    if not os.path.exists("cliente.txt"):
        with open("cliente.txt","w") as arquivos:
            arquivos.write("cod_cli,Nome,Endereco,Fone\n")
    else:
        print("Arquivo já existe.")

    if not os.path.exists("recebimento.txt"):
        with open("recebimento.txt","w") as arquivos:
            arquivos.write("Num_doc,Valor_doc,Data_Emissao,Data_Vencimento,cod_cli\n")
    else:
        print("Arquivo já existe.")

criar_arquivos()
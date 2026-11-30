# 1 - Faça um programa para criar os arquivos a seguir:
# Clientes: Cod_Cli, Nome, Endereco, Fone
# Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli
import os

def criar_arquivos():
    if not os.path.exists("cliente.csv"):
        with open("cliente.csv","w") as arquivos:
            arquivos.write("Cod_Cli,Nome,Endereco,Fone\n")
    else:
        print("Arquivo cliente.csv já existe.")

    if not os.path.exists("recebimento.csv"):
        with open("recebimento.csv","w") as arquivos:
            arquivos.write("Num_doc,Valor_doc,Data_Emissao,Data_Vencimento,Cod_Cli\n")
    else:
        print("Arquivo recebimento.csv já existe.")

criar_arquivos()
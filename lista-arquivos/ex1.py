# 1 - Faça um programa para criar os arquivos a seguir:
# Clientes: Cod_Cli, Nome, Endereco, Fone
# Recebimentos: Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli


def criar_arquivos():
    with open("clientes.txt","w", encoding="utf-8") as arquivo:
        arquivo.write("Cod_Cli,Nome,Endereco,Fone\n")
    with open("recebimentos.txt","w",encoding="utf-8") as arqu:
        arqu.write("Num_doc, Valor_doc, Data_Emissao, Data_Vencimento, Cod_Cli\n")
    
criar_arquivos()
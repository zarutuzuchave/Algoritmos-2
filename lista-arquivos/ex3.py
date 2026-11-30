# 3 - Faça um programa que inclua recebimentos no arquivo criado no Exercício 1,
# devendo verificar se o cliente já se encontra cadastrado.
import os 

def buscar_cliente(codigo):
    if not os.path.exists("clientes.csv"):
        print("Arquivo não encontrado")
        return False

    with open("clientes.csv", "r", encoding="utf-8") as arquivos:
        next(arquivos, None)
        for linha in arquivos:
            dados = linha.strip().split(";")
            if dados and dados[0] == codigo:
                return True
    return False

def incluir():
    if not os.path.exists("recebimentos.csv"):
            print("Arquivo não encontrado")
            return False


    cod_cli = input("Código Cliente").strip() #strip remove o \n

    if not buscar_cliente(cod_cli):
        print(f"Cliente com código '{cod_cli}' não está cadastrado")
        return
    num_doc = input("Número do Documento: ").strip()
    valor_doc = input("Valor do Documento: ").strip()
    data_emissao = input("Data de Emissão: ").strip()
    data_vencimento = input("Data de Vencimento: ").strip()

    with open("recebimentos.csv", "a", encoding="utf-8") as arquivos_recebimento:
        arquivos_recebimento.write(f"{num_doc};{valor_doc};{data_emissao};{data_vencimento};{cod_cli}\n")

    print("Arquivo gravado com sucesso")

incluir()


    

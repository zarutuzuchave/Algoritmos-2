import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTE = os.path.join(PASTA, "cliente.txt")
ARQUIVO_RECEBIMENTO = os.path.join(PASTA, "recebimento.txt")

def buscar_cliente(codigo):
    if not os.path.exists(ARQUIVO_CLIENTE):
        print("Arquivo de clientes não encontrado.")
        return False

    with open(ARQUIVO_CLIENTE, "r", encoding="utf-8") as arquivo:
        next(arquivo, None)
        for linha in arquivo:
            dados = linha.strip().split(",")
            if dados and dados[0].strip() == codigo:
                return True

    return False

def incluir():
    if not os.path.exists(ARQUIVO_RECEBIMENTO):
        print("Arquivo de recebimentos não encontrado.")
        return False

    cod_cli = input("Código Cliente: ").strip()
    if not buscar_cliente(cod_cli):
        print("Cliente não está cadastrado.")
        return

    num_doc = input("Número do Documento: ").strip()
    valor_doc = input("Valor do Documento: ").strip()
    data_emissao = input("Data de Emissão: ").strip()
    data_vencimento = input("Data de Vencimento: ").strip()

    with open(ARQUIVO_RECEBIMENTO, "a", encoding="utf-8") as arquivo_recebimento:
        arquivo_recebimento.write(
            f"{num_doc},{valor_doc},{data_emissao},{data_vencimento},{cod_cli}\n"
        )

    print("Recebimento gravado com sucesso!")

incluir()
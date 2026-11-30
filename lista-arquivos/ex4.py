import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTE = os.path.join(PASTA, "cliente.txt")
ARQUIVO_RECEBIMENTO = os.path.join(PASTA, "recebimento.txt")

def excluir():
    if not os.path.exists(ARQUIVO_CLIENTE) or not os.path.exists(ARQUIVO_RECEBIMENTO):
        print("Arquivos não encontrados.")
        return

    cod_cli = input("Digite o Código do Cliente que deseja excluir: ").strip()
    clientes = []
    cliente_encontrado = False

    with open(ARQUIVO_CLIENTE, "r", encoding="utf-8") as arquivo_d:
        cabecalho = arquivo_d.readline()
        clientes.append(cabecalho)

        for linha in arquivo_d:
            dados = linha.strip().split(",")
            if dados and dados[0].strip() == cod_cli:
                cliente_encontrado = True
            else:
                clientes.append(linha)

    if not cliente_encontrado:
        print(f"Cliente com código '{cod_cli}' não encontrado.")
        return

    with open(ARQUIVO_CLIENTE, "w", encoding="utf-8") as arq_cliente:
        arq_cliente.writelines(clientes)

    linhas_mantidas = []
    with open(ARQUIVO_RECEBIMENTO, "r", encoding="utf-8") as arq_recebimento:
        cabecalho_rec = arq_recebimento.readline()
        linhas_mantidas.append(cabecalho_rec)

        for linha in arq_recebimento:
            dados = linha.strip().split(",")
            if not (len(dados) >= 5 and dados[4].strip() == cod_cli):
                linhas_mantidas.append(linha)

    with open(ARQUIVO_RECEBIMENTO, "w", encoding="utf-8") as arq_recebimento:
        arq_recebimento.writelines(linhas_mantidas)

    print("Cliente e recebimentos excluídos com sucesso.")

excluir()
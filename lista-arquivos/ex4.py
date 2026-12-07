import os

def excluir():
    if not os.path.exists("clientes.txt") or not os.path.exists("recebimentos.txt"):
        print("Arquivos não encontrados.")
        return

    cod_cli = int(input("Digite o Código do Cliente que deseja excluir: ")).strip()
    clientes = []
    cliente_encontrado = False

    with open("clientes.txt", "r", encoding="utf-8") as arquivo_d:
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

    with open("clientes.txt", "w", encoding="utf-8") as arq_cliente:
        arq_cliente.writelines(clientes)

    linhas_mantidas = []
    with open("recebimentos.txt", "r", encoding="utf-8") as arq_recebimento:
        cabecalho_rec = arq_recebimento.readline()
        linhas_mantidas.append(cabecalho_rec)

        for linha in arq_recebimento:
            dados = linha.strip().split(",")
            if not (len(dados) >= 5 and dados[4].strip() == cod_cli):
                linhas_mantidas.append(linha)

    with open("recebimentos.txt", "w", encoding="utf-8") as arq_recebimento:
        arq_recebimento.writelines(linhas_mantidas)

    print("Cliente e recebimentos excluídos com sucesso.")

excluir()
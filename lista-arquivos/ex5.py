import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_CLIENTE = os.path.join(PASTA, "cliente.txt")

def alterar():
    if not os.path.exists(ARQUIVO_CLIENTE):
        print("Arquivo não encontrado.")
        return

    cod_cli = input("Digite o Código do Cliente que deseja alterar: ").strip()
    novas_linhas = []
    cliente_enc = False

    with open(ARQUIVO_CLIENTE, "r", encoding="utf-8") as arq:
        cabecalho = arq.readline()
        novas_linhas.append(cabecalho)

        for linha in arq:
            dados = linha.strip().split(",")

            if dados and dados[0].strip() == cod_cli:
                cliente_enc = True
                print(f"\nDados atuais -> Nome: {dados[1]} | Endereço: {dados[2]} | Fone: {dados[3]}")
                novo_nome = input(f"Novo Nome [{dados[1]}]: ").strip() or dados[1]
                novo_endereco = input(f"Novo Endereço [{dados[2]}]: ").strip() or dados[2]
                novo_fone = input(f"Novo Telefone [{dados[3]}]: ").strip() or dados[3]

                novas_linhas.append(f"{dados[0]},{novo_nome},{novo_endereco},{novo_fone}\n")
            else:
                novas_linhas.append(linha)

    if not cliente_enc:
        print("Cliente não encontrado.")
        return

    with open(ARQUIVO_CLIENTE, "w", encoding="utf-8") as arq_cli:
        arq_cli.writelines(novas_linhas)

    print("Cadastro alterado com sucesso.")

alterar()
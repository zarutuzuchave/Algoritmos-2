# 5 - Faça um programa que altere o cadastro de clientes do Exercício 1. O usuário deve
# informar o código do cliente que será alterado.
import os 

def alterar():
    if not os.path.exists("clientes.csv"):
        print("Arquivo não encontrado")
        return

    cod_cli = input("Digite o Código do Cliente que deseja alterar: ").strip()

    novas_linhas = []
    cliente_enc = False

    with open("clientes.csv", "r", encoding="utf-8") as arq:
        cabecalho = arq.readline()  # Mantém o cabeçalho
        novas_linhas.append(cabecalho)

        for linha in arq:
            dados = linha.strip().split(";")

            if dados and dados[0] == cod_cli:
                cliente_enc = True
                print(
                    f"\nDados atuais Nome: {dados[1]} | "
                    f"Endereço: {dados[2]} | Fone: {dados[3]}"
                )
                print("Digite os novos dados:")

                novo_nome = input(f"Novo Nome [{dados[1]}]: ").strip() or dados[1]
                novo_endereco = (
                    input(f"Novo Endereço [{dados[2]}]: ").strip() or dados[2]
                )
                novo_fone = input(f"Novo Telefone [{dados[3]}]: ").strip() or dados[3]

                novas_linhas.append(
                    f"{dados[0]};{novo_nome};{novo_endereco};{novo_fone}\n"
                )
            else:
                novas_linhas.append(linha)

    with open("clientes.csv", "w", encoding="utf-8") as arq_cli:
        arq_cli.writelines(novas_linhas)

    if not cliente_enc:
        print("Cliente não encontrado")

    print("Sucesso")


alterar()

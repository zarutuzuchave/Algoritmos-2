# 7 - Gerenciador CRUD de Produtos
# Desenvolva um sistema de controle de estoque em Python nativo que armazene
# registros de produtos em um arquivo estruturado ‘produtos.csv’, contendo os campos:
# • codigo,
# • descricao
# • preco.
# a) O programa deve apresentar um menu interativo permitindo realizar todas as
# operações do ciclo de vida dos dados no arquivo.
# b) Antes de inserir um novo produto, abra o arquivo em modo leitura e percorra os
# registros para buscar se o ‘codigo’ informado já existe. Se não existir, 
# abra o arquivo no modo anexo e adicione o novo registro ao final sem apagar os
# dados anteriores.
# c) O programa também deve permitir a procura, atualização e remoção de um
# registro.
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_PRODUTOS = os.path.join(PASTA, "produtos.csv")

def main():
    if not os.path.exists(ARQUIVO_PRODUTOS):
        with open(ARQUIVO_PRODUTOS, "w", encoding="utf-8") as arq:
            arq.write("codigo;descricao;preco\n")

    while True:
        print("\n1. Incluir")
        print("2. Procurar / Listar")
        print("3. Atualizar")
        print("4. Remover")
        print("0. Sair")
        op = input("Opção: ").strip()

        match op:
            case "1":
                codigo = input("Código: ").strip()
                existe = False

                with open(ARQUIVO_PRODUTOS, "r", encoding="utf-8") as arq:
                    linhas = arq.readlines()

                for linha in linhas[1:]:
                    if linha.strip().split(";")[0] == codigo:
                        existe = True
                        break

                if existe:
                    print("Código já existe.")
                else:
                    desc = input("Descrição: ").strip()
                    preco = input("Preço: ").strip()
                    with open(ARQUIVO_PRODUTOS, "a", encoding="utf-8") as arq:
                        arq.write(f"{codigo};{desc};{preco}\n")
                    print("Salvo!")

            case "2":
                busca = input("Código (ou ENTER para listar todos): ").strip()
                encontrado = False

                with open(ARQUIVO_PRODUTOS, "r", encoding="utf-8") as arq:
                    linhas = arq.readlines()

                for linha in linhas[1:]:
                    dados = linha.strip().split(";")
                    if busca == "" or dados[0] == busca:
                        print(f"{dados[0]} - {dados[1]} - R$ {dados[2]}")
                        encontrado = True

                if not encontrado:
                    print("Nenhum produto encontrado.")

            case "3":
                cod = input("Código para atualizar: ").strip()
                encontrado = False

                with open(ARQUIVO_PRODUTOS, "r", encoding="utf-8") as arq:
                    linhas = arq.readlines()

                with open(ARQUIVO_PRODUTOS, "w", encoding="utf-8") as arq:
                    arq.write(linhas[0])
                    for linha in linhas[1:]:
                        if linha.strip().split(";")[0] == cod:
                            encontrado = True
                            desc = input("Nova descrição: ").strip()
                            preco = input("Novo preço: ").strip()
                            arq.write(f"{cod};{desc};{preco}\n")
                        else:
                            arq.write(linha)

                print("Atualizado com sucesso!" if encontrado else "Código não encontrado.")

            case "4":
                cod = input("Código para remover: ").strip()
                encontrado = False

                with open(ARQUIVO_PRODUTOS, "r", encoding="utf-8") as arq:
                    linhas = arq.readlines()

                with open(ARQUIVO_PRODUTOS, "w", encoding="utf-8") as arq:
                    arq.write(linhas[0])
                    for linha in linhas[1:]:
                        if linha.strip().split(";")[0] == cod:
                            encontrado = True
                        else:
                            arq.write(linha)

                print("Removido com sucesso!" if encontrado else "Código não encontrado.")

            case "0":
                break

            case _:
                print("Opção inválida!")

main()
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


def main():
  if not os.path.exists("produtos.csv"):
    with open("produtos.csv", "w") as arq:
      arq.write("codigo;descricao;preco\n")

  while True:
    print("\n1. Incluir")
    print("2. Procurar / Listar")
    print("3. Atualizar")
    print("4. Remover")
    print("0. Sair")
    op = input("Opção: ")

    match op:
      case "1":
        codigo = input("Código: ")
        existe = False

        with open("produtos.csv", "r") as arq:
          linhas = arq.readlines()

        for linha in linhas[1:]:
          if linha.split(";")[0] == codigo:
            existe = True

        if existe:
          print("Código já existe")
        else:
          desc = input("Descrição: ")
          preco = input("Preço: ")
          with open("produtos.csv", "a") as arq:
            arq.write(f"{codigo};{desc};{preco}\n")
          print("Salvo!")

      case "2":
        busca = input("Código: ")
        with open("produtos.csv", "r") as arq:
          linhas = arq.readlines()

        for linha in linhas[1:]:
          dados = linha.strip().split(";")
          if busca == "" or dados[0] == busca:
            print(f"{dados[0]} - {dados[1]} - R$ {dados[2]}")

      case "3":
        cod = input("Código para atualizar: ")
        with open("produtos.csv", "r") as arq:
          linhas = arq.readlines()

        with open("produtos.csv", "w") as arq:
          arq.write(linhas[0])
          for linha in linhas[1:]:
            if linha.split(";")[0] == cod:
              desc = input("Nova descrição: ")
              preco = input("Novo preço: ")
              arq.write(f"{cod};{desc};{preco}\n")
            else:
              arq.write(linha)
        print("Concluído!")

      case "4":
        cod = input("Código para remover: ")
        with open("produtos.csv", "r") as arq:
          linhas = arq.readlines()

        with open("produtos.csv", "w") as arq:
          arq.write(linhas[0])
          for linha in linhas[1:]:
            if linha.split(";")[0] != cod:
              arq.write(linha)
        print("Concluído!")

      case "0":
        break


main()
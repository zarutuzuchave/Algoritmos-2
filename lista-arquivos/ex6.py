# 6 - Faça um programa que apresente o seguinte menu de opções:
# 1. Criar
# 2. Incluir
# 3. Sair
# Digite a opção desejada
# Na opcão 1: criar um arquivo com os campos: numero, nome, nota1 e nota2.
# Na opção 2: incluir todos os dados digitados, podendo haver repetição. No final
# da inclusão após pressionar ENTER o programa deve mostrar todos os registros
# cadastrados, calcular e mostrar a média das notas de cada registro (Lendo do
# arquivo).


import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_ALUNOS = os.path.join(PASTA, "alunos.txt")

while True:
    print("\n1. Criar")
    print("2. Incluir")
    print("3. Sair")
    op = input("Digite a opção desejada: ").strip()

    match op:
        case "1":
            with open(ARQUIVO_ALUNOS, "w", encoding="utf-8") as arq:
                arq.write("numero;nome;nota1;nota2\n")
            print("Arquivo criado.")

        case "2":
            if not os.path.exists(ARQUIVO_ALUNOS):
                print("Crie o arquivo primeiro (Opção 1).")
                continue

            numero = input("Número: ").strip()
            nome = input("Nome: ").strip()
            nota1 = float(input("Nota 1: "))
            nota2 = float(input("Nota 2: "))

            with open(ARQUIVO_ALUNOS, "a", encoding="utf-8") as arq:
                arq.write(f"{numero};{nome};{nota1};{nota2}\n")

            input("\nPressione ENTER para listar...")

            with open(ARQUIVO_ALUNOS, "r", encoding="utf-8") as arq:
                linhas = arq.readlines()

            for linha in linhas[1:]:
                dados = linha.strip().split(";")
                media = (float(dados[2]) + float(dados[3])) / 2
                print(f"{dados[0]} - {dados[1]} | N1: {dados[2]} | N2: {dados[3]} | Média: {media:.1f}")

        case "3":
            print("Saindo...")
            break

        case _:
            print("Opção inválida!")
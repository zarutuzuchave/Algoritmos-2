# 4 - Faça um programa que exclua clientes e, consequentemente, todos os seus
# recebimentos, do arquivo criado no Exercício 1.
import os
def excluir():
    if not os.path.exists("clientes.csv") or not os.path.exists("recebimentos.csv"):
        print("Arquivos não encontrados")
        return
    cod_cli = input("Digite o Código do Cliente que deseja excluir").strip()
    clientes = []
    cliente_encontrado = False

    with open("clientes.csv", "r", encoding="utf-8") as arquivo_d:
        cabecalho = arquivo_d.readline # le e guarda o cabecalho
        clientes.append(cabecalho)

        for linha in arquivo_d:
            dados = linha.strip().split(";")
            if dados and dados[0] == cod_cli:
                cliente_encontrado = True
            else: 
                clientes.append(linha)
    if not cliente_encontrado:
        print(f" Cliente com código '{cod_cli}' não encontrado.")
        return
    # reescreve sem o cliente
    with open("clientes.csv", "w", encoding="utf-8") as arq_cliente:
        arq_cliente.writelines(clientes) # Pega a lista de strings que sobraram e grava tudo de uma vez no arquivo aberto em modo "w" (write), substituindo o conteúdo antigo pelo novo sem o cliente e sem os seus recebimentos (dados[4]).

    linhas_mantidas = []
    recebimento_excluido = 0

    with open("recebimentos.csv", "r", encoding="utf-8") as arq_recebimento:
        cabecalho_rec = arq_recebimento.readline()  # Lê e guarda o cabeçalho
        linhas_mantidas.append(cabecalho_rec)


        for linha in arq_recebimento:
            dados = linha.strip().split(";")
            if len(dados) >= 5 and dados[4] == cod_cli:
                recebimento_excluido += 1
            else:
                linhas_mantidas.append(linha)

    with open("recebimentos.csv", "w", encoding="utf-8") as arq_recebimento:
        arq_recebimento.writelines(linhas_mantidas)

    print("Sucesso") 

excluir()
   
















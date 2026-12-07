# Questão 1: Média e Contagem de Números em Arquivo
#
# Crie um programa em Python que leia números inteiros de um arquivo,
# calcule a média e a contagem desses números e escreva os resultados em
# outro arquivo.
#
# O programa deve abrir o arquivo de entrada numeros.txt para leitura
# (encoding='utf-8') e ler todos os números inteiros, considerando que cada
# número estará em uma linha separada.
#
# Calcule a média dos números lidos e a quantidade total de números.
#
# Abra (ou crie) o arquivo de saída resultados.txt para escrita
# (encoding='utf-8'). Escreva os resultados em resultados.txt exatamente no
# formato solicitado, com a média formatada para duas casas decimais:
# Garanta que ambos os arquivos sejam fechados corretamente ao final da
# operação.
# Considere que o arquivo numeros.txt sempre existirá e conterá pelo menos
# um número.
# Utilize blocos try...except para tratar possíveis erros de execução
# durante a manipulação dos arquivos (como FileNotFoundError caso o arquivo
# não seja encontrado ou ValueError caso alguma linha não contenha um número
# inteiro válido), exibindo uma mensagem amigável no console.
import os
try:
    with open("numeros.txt","r",encoding="utf-8") as aqr:
        lista = []
        for linha in aqr:
            lista.append(int(linha))
            
    soma = sum(lista)
    qtd  = len(lista)
    media = soma / len(lista)
    print(lista)
    print(f"Tem {qtd} números")
    print(f"A média dos números são {media:.2f}")

    with open("resultados.txt","w",encoding="utf-8") as result:
        result.write(f"Média: {media:.2f},Quantidade: {qtd}\n")


except FileNotFoundError:
    if not os.path.exists("numeros.txt") and ("resultados.txt"):
        print("Arquivo não encontrado crie os arquivos but")
except ValueError:
    if not linha in aqr >= 1:
        print("Digite um número válido")

finally:
    print("FIM")

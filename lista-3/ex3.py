# 3 - Crie uma lista com 10 números de 1 a 10. Use fatiamento (slicing) do Python:
# (a) Pegue os elementos que estão nos índices pares;
# (b) Pegue os números ímpares (pelo valor);
# (c) Faça uma cópia da lista ao contrário, sem usar .reverse().

def cortar():
    lista = [0,1,2,3,4,5,6,7,8,9,10]

    pares = lista[0:10:2]

    impares = lista[1:10:2]

    invertida = lista[::-1]

    print(lista)
    print(f"Índices pares: {pares}")
    print(f"Números ímpares: {impares}")
    print(f"Invertida: {invertida}")

cortar()

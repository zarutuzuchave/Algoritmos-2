# Questão 3: Soma Recursiva de 1 até N

# Escreva um programa em Python que contenha uma função recursiva chamada
# `soma_ate(n)` que receba um número inteiro positivo $n$ e retorne a soma de
# todos os números inteiros de 1 até $n$ (ex: `soma_ate(4)` retorna 10, pois
# $4 + 3 + 2 + 1 = 10$)[cite: 1, 2].

# **Requisitos:**
# 1. Não utilize laços de repetição (`for` ou `while`) nem a função `sum()`.
# 2. Solicite ao usuário, via teclado (`input`), que informe o valor de $n$.
# 3. Chame a função `soma_ate(n)` passando o valor informado e exiba o resultado no console.
# 4. Indique com comentários no código qual parte representa o **Caso Base** e
#  qual parte representa o **Passo Recursivo**.

def soma_ate(n):
    if n <= 1:
        return n
    return n + soma_ate(n-1)
n = 4

print(soma_ate(n))

# def soma_ate(n):
#     if n <= 1:  # Caso Base
#         return n
#     return n + soma_ate(n - 1)  # Passo Recursivo


# n = int(input("Informe o valor de n: "))
# print(soma_ate(n))
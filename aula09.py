
# ------- desafio 22 do curso em video PYTHON -------

# - Exercício Python 022: Crie um programa que leia o nome completo de uma pessoa e mostre:
#
# --- O nome com todas as letras maiúsculas e minúsculas.
# --- Quantas letras ao todo (sem considerar espaços).
# --- Quantas letras tem o primeiro nome."""

# receba o nome em string e fazendo .strip para retirar espaços antes e depois

nome = str(input('Informe seu nome : \n')).strip(" ")

# escreva as mensagens

print()
print(f'seu nome em maisculo é : {nome.upper()}')    # passa para maiusculo
print(f'seu nome em maisculo é : {nome.lower()}')    # passa para minusculo
print(f'seu nome tem ao todo {len(nome) - nome.count(' ')} letras.')   # conta os caracteres e substrai os espaços encontrados
print(f'seu primeiro nome tem {nome.find(' ')} letras')   # encontre o preimeiro espaço e conte a partir do inicio até o espaço

dividido = nome.split() # divide o nome nos espaços e gera uma lista de palavras a partir do zero
print(dividido[0])  # imprime o indice zero da lista - a primeira palavra do nome completo
print(dividido[1])
print(f' O primeiro nome é {dividido[0]}')
print(f' O ultimo sobrenome é {dividido[len(dividido)-1]}') # mostra o ultimo sobrenome


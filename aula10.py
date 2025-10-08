
# -------------------- comando de condiçoes ---------------
# ----if , else

# nome = str(input(' Qual é o seu nome ? \n')).strip().upper()
#
# if nome == 'OSMAR':
#     print(' Ok ! Nome certo !!')
# else:
#     print('Oh não! Nome Errado')
#
# print(f'Bom dia, {nome}')

# ------------------------------------------------------------
# -------- exercicio 28 - curso em video Python ------------
# ----- adivinhar o número sorteado pelo computador --------

# from random import randint  # importa a função 'randint' da biblioteca 'random'
# from time import sleep      # importa a função 'sleep' da biblioteca 'time'
#
# computador = randint(0,5)    # sorteio do numero pelo random
# print('- * -' * 25)    # constroi uma linha para divisão estética da tela
# print('O computador sorteou um número de 0 a 5. Tente adivinhar.')
# print('- * -' * 25)
# print()
# jogador = int(input(' Qual foi o número sorteado ?'))
#
# print('PROCESSANDO ...')     # exibe a mensagem por 2 segundos
# sleep(2)
#
# if jogador == computador:
#      print(f'ACERTOU... O nº {jogador} foi o sorteado. !')
# else:
#      print(f'ERROU... O nº{jogador} não foi o sorteado. O correto seria o n° {computador}!')
#
# print(' - - - Até a próxima !!!! - - - ')

# -----------------------------------------------------------------------------------------
# ----- exercicio 30 - curso em video python ----------------------
# ----- par ou impar -------------

# numero = int(input(' Digite um número qualquer :'))
#
# resultado = numero % 2   # divide por 2, se for resto '1' é impar. se for resto '0' é par
#
# if resultado == 0:
#      print(f' O número {numero} é PAR. ')
# else:
#      print(f' O número {numero} é ÍMPAR. ')
#
# # ------------------------------------------------------------------------------------------
# ------- exercicio 31 - curso em video Python -------------------------------------
# -----  distância da viagem e preços de pedágio ---------

# distancia = float(input(f' Qual é a distancia à percorrer nessa viagem ?\n -->'))
# print(f'A sua viagem é de {distancia} KM, portanto:')
#
# if distancia <=200:
#      preco = distancia * 0.50   # R$ 0.50 por KM rodado
# else:
#      preco = distancia * 0.45   # R$ 0.45 por KM rodado
#
# print(f'Sua viagem vai custar R$ \033[4;33m{preco:.2f}\033[m de pedágio.') # preço com cor amarela e sublinhada


## -------------------------------------------------------------------------------------------------
# --------- exercicio 32 - Curso em video Python ---------------------------------
# ------ anos Bissextos e ano atual -----

# # - Ocorrendo a cada quatro anos = > ano % 4 == 0
# # - Exceto anos múltiplos de 100 que não são múltiplos de 400) = > ano % 100 != 0 ou ano % 400 == 0

# ----------------------------------------------------------------------------------------------
# --------- exercicio 33 - curso em video Python --------------------
# ---- maior e menor valor entre 3 numeros -------

# a = int(input('Digite o primeiro n°:-> '))
# b = int(input('Digite o segundo n°:-> '))
# c = int(input('Digite o terceiro n°:-> '))
#
# # # verificando o menor
# menor = a
# if b<a and b<c:
#      menor = b
# if c<a and c<b:
#      menor = c
#
# # # verificando o maior
# maior = a
# if b>a and b>c:
#      maior = b
# if c>a and c>b:
#      maior = c
#
# print(f' O menor é {menor} e o maior é {maior}.')

# --------------------------------------------------------------------------------
# --------- exercicio 34 - curso em video Python ------------------------
# ----- Aumentos multiplos - porcentagens ------------------------

# salario = float(input('Qual é o salário ? \n ==> R$ '))
#
# if salario <=1250:
#      novo = salario + (salario * 15 / 100)  # ou salario + salario * 0.15
#      aumento = '15%'
# else:
#      novo = salario + (salario * 10 / 100)  # ou salario + salario * 0.10
#      aumento = '10%'
#
# print(f'O salario foi de R$ \033[33m{salario:.2f}\033[m para R$ \033[33m{novo:.2f}\033[m')
# print(f'Um aumento de {aumento}.')

# ---------------------------------------------------------------------------------------------------
# ------------ exercicio 35 - Curso em vídeo Python --------------------------------------------
# -------- Analisador de triângulos ---------------------------------

# r1 = float(input('Primeiro segmento de reta :==> '))
# r2 = float(input('Segundo seguimento de reta :==> '))
# r3 = float(input('Terceiro seguimento de reta  :==> '))
#
# if (r1 < r2+r3) and (r2 < r1+r3) and (r3 < r1+r2):
#      print('- * - * - * ' * 5)
#      print('Os seguimentos PODEM formar um triângulo.')
#      print('- * - * - * ' * 5)
# else:
#      print('- * - * - * ' * 5)
#      print('Os seguimentos NÂO PODEM formar um triângulo.')
#      print('- * - * - * ' * 5)


# -------------------------------------------------------------------------------------






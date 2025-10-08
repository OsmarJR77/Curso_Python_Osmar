#
# ----------- Curso em video -------------------------------------
# ------ Mundo 2 - Aula 12 ---------------------------------------

nome = str(input(' Qual é o seu nome ? => ')).strip().upper()

if nome == 'OSMAR':
    print(f' Belo nome {nome}.')

elif nome in 'MANUEL JOAQUIM JOSE MARIO MARIA':
    print(f' O seu nome parece de português {nome}.')

else:
    print(f' {nome} é um nome comum.')

print(f' E tenha um bom dia, {nome} !')
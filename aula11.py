 # --------- aula 11 curso em video python ------------------
 # ------ CODIGO DE CORES NO TEMINAL --------------------


#  ------------ESTILO ------ TEXTO ---------- FUNDO -------------
#  -            -               -
#  - \033[  0 (normal)  ; 30 (branco)   ; 40 (branco)  m    ---> .
#  - \033[  1 (negrito) ; 31 (vermelho) ; 41 (vermel)  m
#  - \033[  4 (underli) ; 32 (verde)    ; 42 (verde)   m
#  - \033[  7 (inverte) ; 33 (amarelo)  ; 43 (amarel)  m
#  - \033[              ; 34 (azul)     ; 44 (azul)    m
#  - \033[              ; 35 (roxo)     ; 45 (roxo)    m
#  - \033[              ; 36 (azul-cla) ; 46 (az-cla)  m
#  - \033[              ; 37 (cinza)    ; 47 (cinza)   m

print('\033[4;30;42m Osmar Lima de Oliveira Junior \033[m')
print('\033[0;31;40m Osmar Lima de Oliveira Junior \033[m')
print('\033[1;33;45m Osmar Lima de Oliveira Junior \033[m')
print('\033[4;35;43m Osmar Lima de Oliveira Junior \033[m')
print('\033[7;34;41m Osmar Lima de Oliveira Junior \033[m')
print('\033[4;33;40m Osmar Lima de Oliveira Junior \033[m')

amarelo = '\033[33m'        # configuração do amarelo
azul = '\033[34m'           # configuração do azul
vermelho = '\033[31m'       # configuração do vermelho
fim = '\033[m'              # configuração para finalizar a cor

print(f' As cores são {amarelo}AMARELO{fim}, {azul}AZUL{fim} e {vermelho}VERMELHO{fim}')
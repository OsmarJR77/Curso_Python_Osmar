def calculadora():
    print("Bem-vindo à Calculadora Simples!")
    print("Operações disponíveis:")
    print("+: Adição")
    print("-: Subtração")
    print("*: Multiplicação")
    print("/: Divisão")

    operacao = input("Escolha a operação (+, -, *, /): ")

    if operacao in ['+', '-', '*', '/']:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if operacao == '+':
            print(f"{num1} + {num2} = {num1 + num2}")
        elif operacao == '-':
            print(f"{num1} - {num2} = {num1 - num2}")
        elif operacao == '*':
            print(f"{num1} * {num2} = {num1 * num2}")
        elif operacao == '/':
            if num2 != 0:
                print(f"{num1} / {num2} = {num1 / num2}")
            else:
                print("Erro: Divisão por zero!")
    else:
        print("Operação inválida!")

    repetir = input("Deseja realizar outra operação? (s/n): ")
    if repetir.lower() == 's':
        calculadora()
    else:
        print("Obrigado por usar a calculadora!")

# Iniciar a calculadora
calculadora()
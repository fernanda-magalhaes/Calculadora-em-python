# Calculadora simples em Python
# Este programa realiza soma, subtracao, divisao e multiplicacao.

# Exibe as operacoes disponiveis
print("Escolha a equacao desejada:")
print("1 - Soma")
print("2 - Subtracao")
print("3 - Divisao")
print("4 - Multiplicacao")

# Recebe a opcao escolhida pelo usuario
opcao = int(input("Digite o numero da opcao: "))

# Recebe os dois numeros que serao utilizados no calculo
x = int(input("Digite um numero: "))
y = int(input("Digite outro numero: "))

# Executa a operacao escolhida
if opcao == 1:
    print("Soma:", x + y)

elif opcao == 2:
    print("Subtracao:", x - y)

elif opcao == 3:
    # Verifica se o segundo numero e diferente de zero
    if y != 0:
        print("Divisao:", x / y)
    else:
        print("Erro: divisao por zero nao e permitida.")

elif opcao == 4:
    print("Multiplicacao:", x * y)

else:
    print("Opcao invalida!")

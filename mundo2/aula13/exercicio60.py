from time import sleep
numero1 = int(input("Digite o primeiro número: "))
numero2 = int(input("Digite o segundo número: "))
opcao = 0
while opcao != 5:
    print("""Escolha uma opção
    [1] - Somar
    [2] - Multiplicar
    [3] - maior
    [4] - Novos números
    [5] - Sair do programa: """)
    opcao = int(input("Digite a opção desejada: "))
    if opcao == 1:
        soma = numero1 + numero2
        print("A soma entre {} + {} é igual a {}".format(numero1, numero2, soma))
    elif opcao == 2:
        multiplicacao = numero1 * numero2
        print("A multiplicação entre {} x {} é igual a {}".format(numero1, numero2, multiplicacao))
    elif opcao == 3:
        maior = max(numero1, numero2)
        print("O maior número entre {} e {} é: {}".format(numero1, numero2, maior))
    elif opcao == 4:
        numero1 = int(input("Digite o primeiro número: "))
        numero2 = int(input("Digite o segundo número: "))
    elif opcao == 5:
        print("Saindo do programa...")
    else:
        print("Opção inválida! Tente novamente.")
    print("=-=" * 10)
    sleep(1)
print("Fim do programa! Volte sempre!")

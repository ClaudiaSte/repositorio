num = cont = soma = 0
num = int(input("Digite um número (999 para sair): "))
while num != 999:
    soma += num
    cont += 1
    num = int(input("Digite um número (999 para sair): "))
print("Programa encerrado. Você digitou 999 para sair.")
print("Você digitou {} números e a soma deles é {}.".format(cont, soma))
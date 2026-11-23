from random import randint
computador = randint(0, 10) #faz o computador "pensar"
print('Sou seu computador e vou pensar em um número entre 0 e 10. Tente adivinhar...')
print('Será que você consegue adivinhar qual é?')
print('-=-' * 20)
acertou = False
palpite = 0
while not acertou:
    jogador = int(input('Qual é o seu palpite? ')) #jogador tenta adivinhar
    palpite += 1
    if jogador == computador:
        acertou = True
    else:
        if jogador < computador:
            print('Mais... Tente mais uma vez.')
        elif jogador > computador:
            print('Menos... Tente mais uma vez.')
print('Acertou! Você precisou de {} tentativas para acertar.'.format(palpite))

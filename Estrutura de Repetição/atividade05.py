import random

secreto = random.randint(1, 10)
tentativa = 0

while tentativa != secreto:
    tentativa = int(input("Tente adivinhar o número de 1 a 10: "))

    if tentativa < secreto:
        print("Tente um número maior!")
    elif tentativa > secreto:
        print("Tente um número menor!")
    else:
        print("Parabéns! Você acertou!")

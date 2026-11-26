def calcular_media(nota1, nota2):
    media = (nota1 + nota2) / 2
    return media

n1 = float(input("Primeira nota: "))
n2 = float(input("Segunda nota: "))

resultado = calcular_media(n1, n2)

print("Média final:", resultado)

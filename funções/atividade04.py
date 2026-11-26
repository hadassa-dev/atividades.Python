def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Não é possível dividir por zero!"
    return a / b

n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))

print("Soma:", somar(n1, n2))
print("Subtração:", subtrair(n1, n2))
print("Multiplicação:", multiplicar(n1, n2))
print("Divisão:", dividir(n1, n2))

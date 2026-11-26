n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))
n3 = float(input("Terceiro número: "))

if n1 >= n2 and n1 >= n3:
    print("Maior número:", n1)
elif n2 >= n1 and n2 >= n3:
    print("Maior número:", n2)
else:
    print("Maior número:", n3)

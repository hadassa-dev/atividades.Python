numero1 = float(input("Primeiro número: "))
numero2 = float(input("Segundo número: "))

print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = int(input("Escolha uma operação: "))

if opcao == 1:
    print("Resultado:", numero1 + numero2)
elif opcao == 2:
    print("Resultado:", numero1 - numero2)
elif opcao == 3:
    print("Resultado:", numero1 * numero2)
elif opcao == 4:
    if numero2 != 0:
        print("Resultado:", numero1 / numero2)
    else:
        print("Não é possível dividir por zero!")
else:
    print("Opção inválida!")

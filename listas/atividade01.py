compras = []

for i in range(5):
    produto = input("Digite um produto: ")
    compras.append(produto)

print("\nLista de compras:")

for produto in compras:
    print("-", produto)

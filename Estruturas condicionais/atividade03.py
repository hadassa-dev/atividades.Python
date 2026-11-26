nota1 = float(input("Primeira nota: "))
nota2 = float(input("Segunda nota: "))

media = (nota1 + nota2) / 2

print("Média:", media)

if media >= 7:
    print("Aluno aprovado!")
elif media >= 5:
    print("Aluno em recuperação!")
else:
    print("Aluno reprovado!")
  

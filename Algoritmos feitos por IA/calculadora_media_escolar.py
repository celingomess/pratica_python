"""
Peça três notas de um aluno. Calcule a média aritmética e exiba o resultado.
Use estruturas condicionais para classificar:
- Média maior ou igual a 7: Aprovado
- Média entre 5 e 6.9: Recuperação
- Média abaixo de 5: Reprovado
"""

print("Digite as Notas da sua Avaliação")

nota1 = float(input("Nota da Avaliação 1: "))
nota2 = float(input("Nota da Avaliação 2: "))
nota3 = float(input("Nota da Avaliação 3: "))

media = (nota1 + nota2 + nota3) / 3

if media >= 7:
    print("Parabéns você está Aprovado!")
elif media >= 5 and media <= 6.9:
    print("Você está de recuperação")
else:
    print("Você está reprovado")        

if media >= 7:
    print("Parabéns você está Aprovado!")
elif media >= 5 and media <= 6.9:
    print("Você está de recuperação")
else:
    print("Você está reprovado")        

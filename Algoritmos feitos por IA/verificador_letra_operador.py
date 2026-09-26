"""
Peça para o usuário digitar uma frase e depois peça para ele digitar uma letra
específica. Use o operador 'in' para verificar se essa letra está presente na frase e mostre
uma resposta personalizada (ex: "A letra X foi encontrada na frase")
"""

frase = input("Digite uma frase: ")
letra = input("Agora digite uma letra: ")

if letra in frase:
    print(f"A letra {letra} foi encontrada na frase!")
else:
    print(f"A letra {letra} não foi encontrada na frase!")
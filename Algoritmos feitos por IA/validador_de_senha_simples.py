"""
Peça para o usuário criar uma senha. Verificar se a senha tem pelo menos 6 caracteres (usando len()).
Se tiver, exiba "Senha cadastrada com sucesso!", caso contrário, exiba "A senha deve ter pelo menos 6 caracteres".

"""

senha = input("Digite uma senha: ")

if len(senha) == 6: #correção sugerida, trocar "==" por ">="
    print("Senha cadastrada com sucesso!")
else:
    print("A senha deve ter pelo menos 6 caracteres.")    